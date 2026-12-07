"""Publish the candidate selected in Actions, preserving the OCI manifest digest."""

import hashlib
import json
import os
import re
import subprocess
import sys
from pathlib import Path

AIS = "registry.depot.dev/9q8jcs5cd0"
STABLE_REPOSITORIES = ("registry.depot.dev/v66jhnplxn", "ghcr.io/bradoctech/metabase")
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
        if re.search(r"manifest unknown|name unknown|manifest_unknown", error, re.I):
            return None
        raise RuntimeError(error)
    return "sha256:" + hashlib.sha256(result.stdout).hexdigest()


def verify_digest(image, expected):
    actual = manifest_digest(image)
    if actual != expected:
        raise ValueError(f"{image}: expected {expected}, found {actual}")


def publish(source, destination, digest, *, fixed):
    target = "docker://" + destination
    existing = manifest_digest(target)
    if existing == digest:
        return
    if fixed and existing is not None:
        raise ValueError(f"Fixed tag {destination} already references {existing}")
    subprocess.run(["skopeo", "copy", "--all", "--preserve-digests", source, target], check=True)
    verify_digest(target, digest)


def publish_candidate():
    digest = os.environ["DIGEST"]
    if not re.fullmatch(DIGEST_PATTERN, digest):
        raise ValueError(f"Invalid Buildx digest: {digest}")
    archive = "oci-archive:" + str(Path(os.environ["RUNNER_TEMP"]) / "metabase.tar")
    verify_digest(archive, digest)
    run_id = os.environ["GITHUB_RUN_ID"]
    publish(archive, f"{AIS}:metabase-sp-build-{run_id}", digest, fixed=True)
    publish(f"docker://{AIS}@{digest}", f"{AIS}:metabase-sp-candidate", digest, fixed=False)

    url = f'{os.environ["GITHUB_SERVER_URL"]}/{os.environ["GITHUB_REPOSITORY"]}/actions/runs/{run_id}'
    summary(f"""## Candidate ready for QA

**Candidate build URL**: {url}

| Branch | Version | Source commit | AIS manifest digest |
| --- | --- | --- | --- |
| {os.environ["SOURCE_BRANCH"]} | {os.environ["VERSION"]} | `{os.environ["REVISION"]}` | `{digest}` |

Confirm the ready saturno-dev Metabase pod is running this digest.
Include the candidate build URL in the QA sign-off.""")
    with open(os.environ["GITHUB_OUTPUT"], "a") as output:
        print(f"digest={digest}", file=output)


def github_api(endpoint):
    return json.loads(subprocess.check_output(["gh", "api", endpoint]))


def candidate_record(url):
    repo = os.environ["GITHUB_REPOSITORY"]
    prefix = f'{os.environ["GITHUB_SERVER_URL"]}/{repo}/actions/runs/'
    match = re.fullmatch(re.escape(prefix) + r"([1-9][0-9]*)(?:/attempts/1)?/?", url.strip())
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
    return run_id, run["run_number"], digests[0]


def report_registries(tags):
    for repository in STABLE_REPOSITORIES:
        for tag in tags:
            image = f"{repository}:{tag}"
            try:
                state = manifest_digest("docker://" + image) or "absent"
            except RuntimeError as error:
                state = f"inspection failed: {error}"
            summary(f"- `{image}` → `{state}`")


def promote_stable():
    run_id, number, digest = candidate_record(os.environ["CANDIDATE_URL"])
    verify_digest(f"docker://{AIS}:metabase-sp-build-{run_id}", digest)
    source = f"docker://{AIS}@{digest}"
    config = json.loads(subprocess.check_output(["skopeo", "inspect", "--config", source]))
    version = config["config"]["Labels"]["org.opencontainers.image.version"]
    match = re.fullmatch(r"v(0(?:\.[0-9]+)+)-SAOPAULO", version)
    if not match:
        raise ValueError(f"Unexpected SP version: {version}")
    release_tag = f"metabase-{match[1]}-saopaulo-r{number}"
    channel = "metabase-sp-stable"
    summary(f"## Stable promotion of {version}\n\nCandidate: {os.environ['CANDIDATE_URL']}\n\nDigest: `{digest}`\n")
    try:
        for repository in STABLE_REPOSITORIES:
            publish(source, f"{repository}:{release_tag}", digest, fixed=True)
        for repository in STABLE_REPOSITORIES:
            publish(f"docker://{repository}@{digest}", f"{repository}:{channel}", digest, fixed=False)
    finally:
        report_registries([release_tag, channel])


if __name__ == "__main__":
    {"candidate": publish_candidate, "stable": promote_stable}[sys.argv[1]]()
