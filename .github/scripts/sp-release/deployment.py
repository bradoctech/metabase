"""Record the published candidate in GitHub Deployments without changing images."""

import json
import os
import re
import subprocess
from pathlib import Path
from urllib.parse import urlencode

import promote

ROLLBACK_TITLE = "rollback-candidate · "


def run_url(run_id):
    return f'{os.environ["GITHUB_SERVER_URL"]}/{os.environ["GITHUB_REPOSITORY"]}/actions/runs/{run_id}'


def selected_build(event):
    if "workflow_run" not in event:
        return event["inputs"]["candidate_url"], "reconcile"
    run = event["workflow_run"]
    if run["path"] == promote.CANDIDATE_WORKFLOW and run["display_title"].startswith("Candidate · "):
        return run_url(run["id"]), "promote"
    if (run["path"] == ".github/workflows/promote-sp-stable.yml"
            and run["display_title"].startswith(ROLLBACK_TITLE)):
        return run["display_title"][len(ROLLBACK_TITLE):], "rollback"
    raise ValueError("Expected a candidate publication or candidate rollback.")


def post(endpoint, data):
    response = subprocess.check_output(["gh", "api", "--method", "POST", endpoint, "--input", "-"],
                                       input=json.dumps(data), text=True)
    return json.loads(response)


def candidate_ref(repo, tag, revision):
    ref = f"refs/tags/{tag}"
    matches = promote.github_api(f"{repo}/git/matching-refs/tags/{tag}")
    existing = next((entry for entry in matches if entry["ref"] == ref), None)
    if existing is None:
        existing = post(f"{repo}/git/refs", {"ref": ref, "sha": revision})
    target = existing["object"]
    if target["type"] != "commit" or target["sha"] != revision:
        raise ValueError(f"Expected {ref} to point directly to commit {revision}, found {target}.")
    return ref


def record(event):
    url, operation = selected_build(event)
    run_id, build, digest = promote.candidate_record(url)
    branch = re.fullmatch(r"Candidate · (saopaulov[0-9]+)", build["display_title"])
    if not branch:
        raise ValueError("Cannot identify the source branch of the candidate build.")
    url = run_url(run_id)
    image = f"docker://{promote.AIS}@{digest}"
    promote.verify_digest(f"docker://{promote.AIS}:metabase-sp-build-{run_id}", digest)
    labels = promote.image_labels(image)
    revision = labels.get("org.opencontainers.image.revision", "")
    if not re.fullmatch(r"[0-9a-f]{40}", revision):
        raise ValueError("Missing or invalid source commit on the verified image.")
    base_version = f"v{promote.image_version(image)}"
    version = f"{base_version}-SAOPAULO"
    payload = {"branch": branch[1], "commit": revision, "version": version, "digest": digest, "build_url": url}
    label = "Rollback to candidate" if operation == "rollback" else "Candidate"
    description = f'{label} #{build["run_number"]} · {branch[1]} · {revision[:7]} · {version}'
    trigger = event.get("workflow_run")
    action_url = run_url(trigger["id"]) if trigger else url
    repo = f'repos/{os.environ["GITHUB_REPOSITORY"]}'
    endpoint = f"{repo}/deployments"
    latest = promote.github_api(endpoint + "?environment=candidate&per_page=1")
    current = {repo: promote.manifest_digest(f"docker://{repo}:{promote.CANDIDATE}")
               for repo in promote.CANDIDATE_REPOSITORIES}
    if any(not value for value in current.values()) or len(set(current.values())) != 1:
        raise ValueError(f"Candidate registry tags are missing or disagree: {current}")
    if current[promote.AIS] != digest:
        if operation == "reconcile":
            raise ValueError("The supplied build is no longer the published candidate.")
        promote.summary(f"Skipped superseded build {url}. Current candidate: `{current[promote.AIS]}`.")
        return

    # A retry may find the deployment already created, with its success status still missing.
    previous = (latest[0].get("payload") or {}) if latest else {}
    if trigger and previous.get("digest") == digest and previous.get("published_at", "") > trigger["updated_at"]:
        promote.summary("Skipped an event older than the recorded candidate deployment.")
        return
    tag = f'rc{build["run_number"]}-{branch[1]}-{base_version}'
    ref = candidate_ref(repo, tag, revision)
    same_build = latest and latest[0]["sha"] == revision and all(previous.get(k) == v for k, v in payload.items())
    same_event = not trigger or previous.get("operation_url") == action_url
    reuse_event = same_build and same_event
    if reuse_event:
        description = latest[0]["description"]
        payload = previous
    else:
        payload.update(operation=operation, operation_url=action_url,
                       published_at=trigger["updated_at"] if trigger else build["updated_at"])
    if reuse_event and latest[0]["ref"] == ref:
        deployment = latest[0]
    else:
        deployment = post(endpoint, {"ref": ref, "environment": "candidate", "auto_merge": False,
                                     "required_contexts": [], "production_environment": False,
                                     "description": description, "payload": payload})
        if deployment["sha"] != revision:
            raise ValueError(f"Deployment of {ref} resolved to {deployment['sha']}, expected {revision}.")
    query = urlencode({"candidate": build["run_number"], "branch": branch[1], "version": version})
    card_url = f"{url}?{query}"
    statuses = f'{endpoint}/{deployment["id"]}/statuses'
    last_status = promote.github_api(statuses + "?per_page=1")
    if (not last_status or last_status[0]["state"] != "success"
            or last_status[0].get("environment_url") != card_url or last_status[0].get("log_url") != url):
        post(statuses, {"state": "success", "description": description, "environment_url": card_url,
                        "log_url": url, "auto_inactive": True})
    promote.summary(f"GitHub deployment #{deployment['id']} · {description}\n\nBuild: {url}\n\nDigest: `{digest}`")


if __name__ == "__main__":
    record(json.loads(Path(os.environ["GITHUB_EVENT_PATH"]).read_text()))
