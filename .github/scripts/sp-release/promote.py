"""Publish the candidate selected in Actions, preserving the OCI manifest digest."""

import hashlib
import html
import json
import os
import re
import subprocess
import sys
from pathlib import Path
from urllib.parse import quote

AIS = "registry.depot.dev/9q8jcs5cd0"
GHCR = "ghcr.io/bradoctech/metabase"
# Advance AIS last so QA stays on its previous image if the GHCR copy fails.
CANDIDATE_REPOSITORIES = (GHCR, AIS)
STABLE_REPOSITORIES = ("registry.depot.dev/v66jhnplxn", GHCR)
CANDIDATE = "metabase-sp-candidate"
STABLE = "metabase-sp-stable"
CANDIDATE_WORKFLOW = ".github/workflows/promote-sp-candidate.yml"
WORKFLOW_BRANCH = "saopaulo-workflow"
# The only candidate published before the release workflows moved to their own branch.
LEGACY_V64_RUN_ID = "47938834868"
LEGACY_V64_DIGEST = "sha256:f67f05b2fc774554f48d7c25dcb213af999dce336e4d396ccb1f8319a4ced80a"
DIGEST_PATTERN = r"sha256:[0-9a-f]{64}"


def summary(message):
    print(message, flush=True)
    with open(os.environ["GITHUB_STEP_SUMMARY"], "a") as output:
        print(message, file=output)


def manifest_digest(image):
    result = subprocess.run(
        ["skopeo", "inspect", "--raw", image], capture_output=True, check=False
    )
    if result.returncode:
        error = result.stderr.decode().strip()
        # Accept an explicit registry not-found response when resolving a tag.
        if image.startswith("docker://") and re.search(
            r": (?:manifest[ _]unknown|name[ _]unknown)(?:[:\"\s]|$)", error, re.I
        ):
            return None
        raise RuntimeError(error)
    return "sha256:" + hashlib.sha256(result.stdout).hexdigest()


def verify_digest(image, expected):
    actual = manifest_digest(image)
    if actual != expected:
        raise ValueError(f"{image}: expected {expected}, found {actual}")


def image_labels(image):
    config = json.loads(subprocess.check_output(["skopeo", "inspect", "--config", image]))
    return config.get("config", {}).get("Labels") or {}


def image_version(image):
    label = image_labels(image).get("org.opencontainers.image.version")
    match = re.fullmatch(r"v(0(?:\.[0-9]+)+)-SAOPAULO", label or "")
    if not match:
        raise ValueError(f"Missing or invalid SP version on {image}: {label!r}")
    return match[1]


def version_key(version):
    parts = [int(part) for part in version.split(".")]
    while parts and parts[-1] == 0:
        parts.pop()
    return tuple(parts)


def check_fixed(destination, digest):
    existing = manifest_digest("docker://" + destination)
    if existing is not None and existing != digest:
        raise ValueError(f"Fixed tag {destination} already references {existing}")
    return existing


def check_channel(repository, tag, version, digest, rollback=False):
    existing = manifest_digest(f"docker://{repository}:{tag}")
    if existing is not None and existing != digest:
        current = image_version(f"docker://{repository}@{existing}")
        if version_key(version) < version_key(current) and not rollback:
            raise ValueError(f"Downgrade blocked on {repository}:{tag}: {current} → {version}")
    return existing


def publish(source, destination, digest, previous):
    target = "docker://" + destination
    existing = manifest_digest(target)
    if existing == digest:
        return
    if existing != previous:
        raise ValueError(f"{destination} changed during promotion. Inspect the channel and retry.")
    subprocess.run(["skopeo", "copy", "--all", "--preserve-digests", source, target], check=True)
    verify_digest(target, digest)


def publish_channel(source, digest, version, repositories, fixed_tag, channel, *, rollback=False):
    try:
        previous = {repo: check_channel(repo, channel, version, digest, rollback) for repo in repositories}
        fixed = {repo: check_fixed(f"{repo}:{fixed_tag}", digest) for repo in repositories}
        for repo in repositories:
            publish(source, f"{repo}:{fixed_tag}", digest, fixed[repo])
        for repo in repositories:
            publish(f"docker://{repo}@{digest}", f"{repo}:{channel}", digest, previous[repo])
    finally:
        report_registries(repositories, [fixed_tag, channel])


def publish_candidate():
    digest = os.environ["DIGEST"]
    if not re.fullmatch(DIGEST_PATTERN, digest):
        raise ValueError(f"Invalid Buildx digest: {digest}")
    archive = "oci-archive:" + str(Path(os.environ["RUNNER_TEMP"]) / "metabase.tar")
    verify_digest(archive, digest)
    version = image_version(archive)
    if f"v{version}-SAOPAULO" != os.environ["VERSION"]:
        raise ValueError("Built image label does not match the requested version.")
    run_id = os.environ["GITHUB_RUN_ID"]
    publish_channel(archive, digest, version, CANDIDATE_REPOSITORIES, f"metabase-sp-build-{run_id}", CANDIDATE)

    url = f'{os.environ["GITHUB_SERVER_URL"]}/{os.environ["GITHUB_REPOSITORY"]}/actions/runs/{run_id}'
    summary(f"""## Candidate ready for QA

**Candidate build URL**: {url}

| Branch | Version | Source commit | AIS and GHCR manifest digest |
| --- | --- | --- | --- |
| {os.environ["SOURCE_BRANCH"]} | {os.environ["VERSION"]} | `{os.environ["REVISION"]}` | `{digest}` |

Confirm the ready saturno-dev Metabase pod is running this digest.
Include the candidate build URL in the QA sign-off.""")
    with open(os.environ["GITHUB_OUTPUT"], "a") as output:
        print(f"digest={digest}", file=output)


def github_api(endpoint):
    return json.loads(subprocess.check_output(["gh", "api", endpoint]))


def authorize():
    if os.environ["GITHUB_REF"] != f"refs/heads/{WORKFLOW_BRANCH}":
        raise ValueError(f"Run this workflow on {WORKFLOW_BRANCH}.")
    operation = os.environ["OPERATION"]
    if operation == "promote-stable":
        allowed = {"write", "admin"}
        required = "write"
    elif operation in ("rollback-stable", "rollback-candidate"):
        allowed = {"admin"}
        required = "admin"
    else:
        raise ValueError("Unknown promotion operation.")
    for actor in dict.fromkeys((os.environ["GITHUB_ACTOR"], os.environ["GITHUB_TRIGGERING_ACTOR"])):
        endpoint = f"repos/{os.environ['GITHUB_REPOSITORY']}/collaborators/{quote(actor, safe='')}/permission"
        if github_api(endpoint)["permission"] not in allowed:
            raise PermissionError(f"{actor} needs repository {required} access to request or rerun {operation}.")
    if operation.startswith("rollback-") and (
        not os.environ.get("ROLLBACK_REASON", "").strip() or os.environ.get("DB_COMPATIBLE") != "true"
    ):
        raise ValueError("Rollback requires a reason and confirmation of application-database compatibility.")


def candidate_record(url):
    repo = os.environ["GITHUB_REPOSITORY"]
    prefix = f'{os.environ["GITHUB_SERVER_URL"]}/{repo}/actions/runs/'
    build_url = url.strip().partition("?")[0]
    match = re.fullmatch(re.escape(prefix) + r"([1-9][0-9]*)(?:/attempts/1)?/?", build_url)
    if not match:
        raise ValueError("Enter the candidate publishing run URL from this repository.")
    run_id = match[1]
    endpoint = f"repos/{repo}/actions/runs/{run_id}/attempts/1"
    run = github_api(endpoint)
    if (run["path"] != CANDIDATE_WORKFLOW or run["event"] != "workflow_dispatch"
            or run["conclusion"] != "success"):
        raise ValueError("This URL must identify a successful manual candidate run.")
    if run["head_branch"] != WORKFLOW_BRANCH and run_id != LEGACY_V64_RUN_ID:
        raise ValueError(f"Expected a candidate from {WORKFLOW_BRANCH}.")
    jobs = github_api(endpoint + "/jobs?per_page=100")["jobs"]
    digests = [
        job["name"].removeprefix("Candidate manifest ")
        for job in jobs
        if job["conclusion"] == "success" and job["name"].startswith("Candidate manifest ")
    ]
    if len(digests) != 1 or not re.fullmatch(DIGEST_PATTERN, digests[0]):
        raise ValueError("Could not verify the candidate digest recorded by Actions.")
    if run_id == LEGACY_V64_RUN_ID and digests[0] != LEGACY_V64_DIGEST:
        raise ValueError("The historical v64 candidate digest does not match its original receipt.")
    return run_id, run, digests[0]


def report_registries(repositories, tags):
    for repository in repositories:
        for tag in tags:
            image = f"{repository}:{tag}"
            try:
                state = manifest_digest("docker://" + image) or "absent"
            except RuntimeError as error:
                state = f"inspection failed: {error}"
            summary(f"- `{image}` → `{state}`")


def promote_stable():
    authorize()
    operation = os.environ["OPERATION"]
    run_id, build, digest = candidate_record(os.environ["CANDIDATE_URL"])
    number = build["run_number"]
    verify_digest(f"docker://{AIS}:metabase-sp-build-{run_id}", digest)
    source = f"docker://{AIS}@{digest}"
    version = image_version(source)
    candidate_only = operation == "rollback-candidate"
    repositories = CANDIDATE_REPOSITORIES if candidate_only else STABLE_REPOSITORIES
    fixed_tag = f"metabase-sp-build-{run_id}" if candidate_only else f"metabase-{version}-saopaulo-r{number}"
    channel = CANDIDATE if candidate_only else STABLE
    rollback = operation.startswith("rollback-")
    build_url = f'{os.environ["GITHUB_SERVER_URL"]}/{os.environ["GITHUB_REPOSITORY"]}/actions/runs/{run_id}'
    summary(f"## {operation} · {version}\n\nCandidate: {build_url}\n\nDigest: `{digest}`\n")
    if rollback:
        reason = html.escape(os.environ["ROLLBACK_REASON"].strip())
        summary(f"Application-database compatibility confirmed by {os.environ['GITHUB_ACTOR']}.\n\n"
                f"<pre>{reason}</pre>")
    publish_channel(source, digest, version, repositories, fixed_tag, channel, rollback=rollback)


if __name__ == "__main__":
    {"candidate": publish_candidate, "authorize": authorize, "stable": promote_stable}[sys.argv[1]]()
