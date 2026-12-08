"""Resolve an SP source commit to its nearest official OSS release on its first-parent chain."""

import re
import subprocess
import sys

UPSTREAM = "https://github.com/metabase/metabase.git"


def git(*args):
    return subprocess.check_output(["git", *args], text=True)


def release_tags(listing, major):
    refs = {ref: oid for oid, ref in (line.split() for line in listing.splitlines())}
    by_commit = {}
    for ref, oid in refs.items():
        match = re.fullmatch(rf"refs/tags/(v0\.{major}\.[0-9]+(?:\.[0-9]+)?)", ref)
        if match:
            # Annotated tags advertise a separate peeled commit; lightweight tags point to it directly.
            commit = refs.get(ref + "^{}", oid)
            by_commit.setdefault(commit, []).append(match[1])
    return by_commit


def nearest_release(revision, by_commit):
    for commit in git("rev-list", "--first-parent", revision).splitlines():
        tags = by_commit.get(commit, [])
        if len(tags) > 1:
            raise ValueError(f"Ambiguous official release at {commit}: {', '.join(sorted(tags))}")
        if tags:
            return tags[0]
    return None


def resolve_version(branch, revision):
    match = re.fullmatch(r"saopaulov([0-9]+)", branch)
    if not match:
        raise ValueError(f"Expected a versioned São Paulo source branch, got {branch!r}")
    major = match[1]
    by_commit = release_tags(git("ls-remote", "--tags", UPSTREAM, f"refs/tags/v0.{major}.*"), major)
    if not by_commit:
        raise ValueError(f"No official numeric OSS release tags found for v0.{major}.")
    tag = nearest_release(revision, by_commit)
    if tag is None and git("rev-parse", "--is-shallow-repository").strip() == "true":
        # Fetch history for the already checked-out revision even if the remote branch has advanced.
        git("fetch", "--no-tags", "--filter=tree:0", "--unshallow", "origin", revision)
        tag = nearest_release(revision, by_commit)
    if tag is None:
        raise ValueError(f"No official v0.{major} release on the first-parent history of {revision}")
    return tag


if __name__ == "__main__":
    try:
        print(resolve_version(*sys.argv[1:]))
    except ValueError as error:
        sys.exit(str(error))
