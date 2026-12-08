import json
import os
import subprocess
import tempfile
import unittest
from unittest.mock import patch

import promote


class StablePromotionTest(unittest.TestCase):
    def setUp(self):
        self.digest = "sha256:" + "a" * 64
        self.newer = "sha256:" + "b" * 64
        self.repo = "bradoctech/metabase"
        self.url = f"https://github.com/{self.repo}/actions/runs/456"
        self.run = {"path": promote.CANDIDATE_WORKFLOW, "head_branch": "saopaulo-workflow",
                    "event": "workflow_dispatch", "conclusion": "success", "run_number": 312}
        self.images = {
            f"docker://{promote.AIS}:metabase-sp-build-456": self.digest,
            f"docker://{promote.AIS}:metabase-sp-candidate": self.newer,
        }
        self.fixed = "metabase-0.65.7.4-saopaulo-r312"
        self.moving = "metabase-sp-stable"
        self.fail_on = None
        self.inspection_failure = None
        self.writes = []
        self.versions = {self.digest: "v0.65.7.4-SAOPAULO", self.newer: "v0.65.10-SAOPAULO"}
        self.permissions = {"manager": "admin", "other-admin": "admin", "developer": "write"}

        def api(endpoint):
            if endpoint.endswith("/permission"):
                return {"permission": self.permissions[endpoint.split("/")[-2]]}
            if "/jobs?" in endpoint:
                return {"jobs": [{"name": "Candidate manifest " + self.digest, "conclusion": "success"}]}
            return self.run

        def copy(command, check):
            self.assertEqual(command[:4], ["skopeo", "copy", "--all", "--preserve-digests"])
            source, destination = command[-2:]
            self.writes.append(destination)
            if destination == self.fail_on:
                raise RuntimeError("registry unavailable")
            self.images[destination] = source.split("@")[1] if "@" in source else self.images[source]

        def inspect(image):
            if image == self.inspection_failure:
                raise RuntimeError("registry unavailable")
            return self.images.get(image)

        def config(command):
            image = command[-1]
            digest = image.split("@")[1] if "@" in image else self.images[image]
            return json.dumps({"config": {"Labels": {"org.opencontainers.image.version": self.versions[digest]}}})

        for mock in (
            patch.dict(os.environ, GITHUB_SERVER_URL="https://github.com", GITHUB_REPOSITORY=self.repo,
                       CANDIDATE_URL=self.url, GITHUB_ACTOR="manager", GITHUB_TRIGGERING_ACTOR="manager",
                       GITHUB_REF="refs/heads/saopaulo-workflow", OPERATION="promote-stable"),
            patch.object(promote, "github_api", side_effect=api),
            patch.object(promote, "manifest_digest", side_effect=inspect),
            patch.object(promote.subprocess, "check_output", side_effect=config),
            patch.object(promote.subprocess, "run", side_effect=copy),
            patch.object(promote, "summary"),
        ):
            mock.start()
            self.addCleanup(mock.stop)

    def test_retry_after_partial_promotion_keeps_approved_digest(self):
        first, second = promote.STABLE_REPOSITORIES
        self.fail_on = f"docker://{second}:{self.moving}"
        with self.assertRaisesRegex(RuntimeError, "unavailable"):
            promote.promote_stable()
        self.assertEqual(self.images[f"docker://{first}:{self.moving}"], self.digest)
        self.assertNotIn(self.fail_on, self.images)
        self.fail_on = None
        self.writes.clear()
        promote.promote_stable()
        self.assertEqual(self.writes, [f"docker://{second}:{self.moving}"])
        for repo in (first, second):
            for tag in (self.fixed, self.moving):
                self.assertEqual(self.images[f"docker://{repo}:{tag}"], self.digest)
        self.assertEqual(self.images[f"docker://{promote.AIS}:metabase-sp-candidate"], self.newer)

    def test_conflicting_fixed_tag_stops_both_channels(self):
        repo = promote.STABLE_REPOSITORIES[-1]
        self.images[f"docker://{repo}:{self.fixed}"] = self.newer
        with self.assertRaisesRegex(ValueError, "Fixed tag"):
            promote.promote_stable()
        self.assertEqual(self.writes, [])
        for repo in promote.STABLE_REPOSITORIES:
            self.assertNotIn(f"docker://{repo}:{self.moving}", self.images)

    def test_historical_v64_candidate_still_promotes_using_original_url(self):
        self.digest = promote.LEGACY_V64_DIGEST
        url = f"https://github.com/{self.repo}/actions/runs/{promote.LEGACY_V64_RUN_ID}"
        self.images[f"docker://{promote.AIS}:metabase-sp-build-{promote.LEGACY_V64_RUN_ID}"] = self.digest
        config = {"config": {"Labels": {"org.opencontainers.image.version": "v0.64.1-SAOPAULO"}}}
        with patch.dict(self.run, head_branch="saopaulo", run_number=1), patch.dict(os.environ, CANDIDATE_URL=url):
            with patch.object(promote.subprocess, "check_output", return_value=json.dumps(config)):
                promote.promote_stable()
        for repo in promote.STABLE_REPOSITORIES:
            self.assertEqual(self.images[f"docker://{repo}:metabase-0.64.1-saopaulo-r1"], self.digest)
            self.assertEqual(self.images[f"docker://{repo}:{self.moving}"], self.digest)

    def test_historical_exception_is_bound_to_one_run_and_digest(self):
        url = f"https://github.com/{self.repo}/actions/runs/{promote.LEGACY_V64_RUN_ID}"
        with patch.dict(self.run, head_branch="saopaulo"):
            with self.assertRaisesRegex(ValueError, "Expected a candidate from"):
                promote.candidate_record(self.url)
            with self.assertRaisesRegex(ValueError, "original receipt"):
                promote.candidate_record(url)

    def test_rejects_failed_run_and_wrong_workflow(self):
        for field, value in (("conclusion", "failure"), ("path", "other.yml")):
            with self.subTest(field=field), patch.dict(self.run, {field: value}):
                with self.assertRaisesRegex(ValueError, "successful manual candidate"):
                    promote.promote_stable()

    def test_candidate_card_url_resolves_original_verified_build(self):
        suffix = "?candidate=312&branch=saopaulov65&version=v0.65.7.4-SAOPAULO"
        self.assertEqual(promote.candidate_record(self.url + suffix), promote.candidate_record(self.url))
        with self.assertRaisesRegex(ValueError, "this repository"):
            promote.candidate_record(self.url.replace(self.repo, "another/repo") + suffix)

    def test_rejects_wrong_repository_and_tampered_fixed_tag(self):
        with self.assertRaisesRegex(ValueError, "this repository"):
            promote.candidate_record(self.url.replace(self.repo, "another/repo"))
        self.images[f"docker://{promote.AIS}:metabase-sp-build-456"] = self.newer
        with self.assertRaisesRegex(ValueError, "expected"):
            promote.promote_stable()

    def test_failed_build_digest_verification_keeps_previous_candidate(self):
        with patch.dict(os.environ, DIGEST=self.digest, RUNNER_TEMP="/tmp"):
            with self.assertRaisesRegex(ValueError, "expected"):
                promote.publish_candidate()
        self.assertEqual(self.images[f"docker://{promote.AIS}:metabase-sp-candidate"], self.newer)

    def test_developers_can_request_and_rerun_stable_promotion(self):
        for original, current in (("developer", "developer"), ("manager", "developer"), ("developer", "manager")):
            with self.subTest(original=original, current=current), patch.dict(self.images), patch.dict(
                os.environ, GITHUB_ACTOR=original, GITHUB_TRIGGERING_ACTOR=current
            ):
                promote.authorize()
                promote.promote_stable()
                for repo in promote.STABLE_REPOSITORIES:
                    self.assertEqual(self.images[f"docker://{repo}:{self.moving}"], self.digest)

    def test_stable_promotion_requires_both_actors_to_still_have_write_access(self):
        for actor in ("developer", "manager"):
            with self.subTest(actor=actor), patch.dict(self.permissions), patch.dict(
                os.environ, GITHUB_ACTOR="developer", GITHUB_TRIGGERING_ACTOR="manager"
            ):
                promote.authorize()
                self.permissions[actor] = "read"
                with self.assertRaisesRegex(PermissionError, actor):
                    promote.authorize()
                with self.assertRaisesRegex(PermissionError, actor):
                    promote.promote_stable()
        self.assertEqual(self.writes, [])

    def test_rollback_requester_and_person_starting_each_rerun_must_both_be_admins(self):
        for operation in ("rollback-candidate", "rollback-stable"):
            for original, current in (("developer", "developer"), ("manager", "developer"), ("developer", "manager")):
                with self.subTest(operation=operation, original=original, current=current), patch.dict(
                    os.environ, GITHUB_ACTOR=original, GITHUB_TRIGGERING_ACTOR=current,
                    OPERATION=operation, DB_COMPATIBLE="true", ROLLBACK_REASON="regression"
                ):
                    with self.assertRaisesRegex(PermissionError, "admin access"):
                        promote.authorize()
                    with self.assertRaisesRegex(PermissionError, "admin access"):
                        promote.promote_stable()
        self.assertEqual(self.writes, [])

    def test_denies_wrong_ref_or_unavailable_permission_check(self):
        with patch.dict(os.environ, GITHUB_REF="refs/tags/saopaulo-workflow"):
            with self.assertRaisesRegex(ValueError, "Run this workflow"):
                promote.promote_stable()
        with patch.object(promote, "github_api", side_effect=RuntimeError("GitHub unavailable")):
            with self.assertRaises(RuntimeError):
                promote.promote_stable()
        self.assertEqual(self.writes, [])

    def test_v64_hotfix_can_go_stable_while_qa_is_on_v65(self):
        self.versions[self.digest] = "v0.64.1-SAOPAULO"
        previous = "sha256:" + "c" * 64
        self.versions[previous] = self.versions[self.digest]
        for repo in promote.STABLE_REPOSITORIES:
            self.images[f"docker://{repo}:{self.moving}"] = previous
        with patch.dict(os.environ, GITHUB_TRIGGERING_ACTOR="other-admin"):
            promote.promote_stable()
        for repo in promote.STABLE_REPOSITORIES:
            self.assertEqual(self.images[f"docker://{repo}:{self.moving}"], self.digest)
        self.assertEqual(self.images[f"docker://{promote.AIS}:{promote.CANDIDATE}"], self.newer)

    def test_newer_version_in_either_stable_destination_blocks_every_write(self):
        self.versions[self.digest] = "v0.64.1-SAOPAULO"
        for repo in promote.STABLE_REPOSITORIES:
            with self.subTest(repo=repo), patch.dict(self.images, {f"docker://{repo}:{self.moving}": self.newer}):
                with self.assertRaisesRegex(ValueError, "Downgrade blocked"):
                    promote.promote_stable()
        self.assertEqual(self.writes, [])

    def test_v64_candidate_blocked_when_qa_is_on_v65_before_fixed_build_tag(self):
        self.images["oci-archive:/tmp/metabase.tar"] = self.digest
        self.versions[self.digest] = "v0.64.1-SAOPAULO"
        for repo in promote.CANDIDATE_REPOSITORIES:
            with self.subTest(repo=repo), patch.dict(os.environ, DIGEST=self.digest, VERSION=self.versions[self.digest],
                                                    RUNNER_TEMP="/tmp", GITHUB_RUN_ID="789"), patch.dict(self.images):
                self.images.pop(f"docker://{promote.AIS}:{promote.CANDIDATE}", None)
                self.images[f"docker://{repo}:{promote.CANDIDATE}"] = self.newer
                with self.assertRaisesRegex(ValueError, "Downgrade blocked"):
                    promote.publish_candidate()
        self.assertEqual(self.writes, [])

    def test_write_access_can_publish_first_candidate_and_same_version_hotfix(self):
        self.versions[self.newer] = self.versions[self.digest]
        for prior in (None, self.newer):
            with self.subTest(prior=prior), tempfile.TemporaryDirectory() as directory, patch.dict(self.images):
                for repo in promote.CANDIDATE_REPOSITORIES:
                    self.images[f"docker://{repo}:{promote.CANDIDATE}"] = prior
                self.images[f"oci-archive:{directory}/metabase.tar"] = self.digest
                with patch.dict(os.environ, GITHUB_ACTOR="developer", DIGEST=self.digest,
                                VERSION=self.versions[self.digest], RUNNER_TEMP=directory, GITHUB_RUN_ID="789",
                                GITHUB_OUTPUT=f"{directory}/output", SOURCE_BRANCH="saopaulov65", REVISION="abc"):
                    promote.publish_candidate()
                for repo in (promote.AIS, promote.GHCR):
                    self.assertEqual(self.images[f"docker://{repo}:{promote.CANDIDATE}"], self.digest)
                    self.assertEqual(self.images[f"docker://{repo}:metabase-sp-build-789"], self.digest)

    def test_ghcr_copy_failure_leaves_qa_on_previous_candidate(self):
        self.versions[self.newer] = self.versions[self.digest]
        self.images["oci-archive:/tmp/metabase.tar"] = self.digest
        for tag in ("metabase-sp-build-789", promote.CANDIDATE):
            self.fail_on = f"docker://{promote.GHCR}:{tag}"
            with self.subTest(tag=tag), patch.dict(self.images), patch.dict(
                os.environ, DIGEST=self.digest, VERSION=self.versions[self.digest], RUNNER_TEMP="/tmp", GITHUB_RUN_ID="789"
            ):
                with self.assertRaisesRegex(RuntimeError, "unavailable"):
                    promote.publish_candidate()
                self.assertEqual(self.images[f"docker://{promote.AIS}:{promote.CANDIDATE}"], self.newer)

    def test_ais_only_candidate_can_be_rolled_back_on_both_registries(self):
        with patch.dict(os.environ, OPERATION="rollback-candidate", DB_COMPATIBLE="true", ROLLBACK_REASON="regression"):
            promote.promote_stable()
        for repo in (promote.AIS, promote.GHCR):
            self.assertEqual(self.images[f"docker://{repo}:metabase-sp-build-456"], self.digest)
            self.assertEqual(self.images[f"docker://{repo}:{promote.CANDIDATE}"], self.digest)

    def test_verify_only_run_without_candidate_receipt_cannot_be_promoted(self):
        with patch.object(promote, "github_api", side_effect=[self.run, {"jobs": [{"name": "publish", "conclusion": "success"}]}]):
            with self.assertRaisesRegex(ValueError, "digest recorded"):
                promote.candidate_record(self.url)
        self.assertEqual(self.writes, [])

    def test_failed_candidate_channel_read_leaves_fixed_and_moving_tags_untouched(self):
        self.images["oci-archive:/tmp/metabase.tar"] = self.digest
        self.inspection_failure = f"docker://{promote.AIS}:{promote.CANDIDATE}"
        with patch.dict(os.environ, DIGEST=self.digest, VERSION=self.versions[self.digest],
                        RUNNER_TEMP="/tmp", GITHUB_RUN_ID="789"):
            with self.assertRaisesRegex(RuntimeError, "unavailable"):
                promote.publish_candidate()
        self.assertEqual(self.writes, [])

    def test_either_stable_preflight_read_failure_blocks_every_write_even_on_rollback(self):
        repo = promote.STABLE_REPOSITORIES[-1]
        for tag in (self.fixed, self.moving):
            self.inspection_failure = f"docker://{repo}:{tag}"
            with self.subTest(tag=tag), patch.dict(os.environ, OPERATION="rollback-stable", DB_COMPATIBLE="true",
                                                  ROLLBACK_REASON="regression"):
                with self.assertRaisesRegex(RuntimeError, "unavailable"):
                    promote.promote_stable()
        self.assertEqual(self.writes, [])

    def test_unreadable_channel_version_blocks_publication(self):
        repo = promote.STABLE_REPOSITORIES[-1]
        self.images[f"docker://{repo}:{self.moving}"] = self.newer
        self.versions[self.newer] = "latest"
        with self.assertRaisesRegex(ValueError, "SP version"):
            promote.promote_stable()
        self.assertEqual(self.writes, [])

    def test_rollback_requires_reason_confirmation_and_exact_receipt(self):
        for reason, compatible in ((" ", "true"), ("regression", "false"), ("regression", "")):
            with self.subTest(reason=reason, compatible=compatible), patch.dict(
                os.environ, OPERATION="rollback-stable", ROLLBACK_REASON=reason, DB_COMPATIBLE=compatible
            ):
                with self.assertRaisesRegex(ValueError, "Rollback requires"):
                    promote.promote_stable()
        with patch.dict(os.environ, OPERATION="rollback-candidate", CANDIDATE_URL="latest", DB_COMPATIBLE="true",
                        ROLLBACK_REASON="restore previous build"):
            with self.assertRaisesRegex(ValueError, "run URL"):
                promote.promote_stable()
        self.assertEqual(self.writes, [])

    def test_rollback_changes_only_the_selected_channel(self):
        for repo in promote.STABLE_REPOSITORIES:
            self.images[f"docker://{repo}:{self.moving}"] = self.newer
        for operation in ("rollback-candidate", "rollback-stable"):
            with self.subTest(operation=operation), patch.dict(self.images), patch.dict(
                os.environ, OPERATION=operation, DB_COMPATIBLE="true", ROLLBACK_REASON="regression"
            ):
                promote.promote_stable()
                expected = self.digest if operation == "rollback-candidate" else self.newer
                self.assertEqual(self.images[f"docker://{promote.AIS}:{promote.CANDIDATE}"], expected)
                expected = self.digest if operation == "rollback-stable" else self.newer
                for repo in promote.STABLE_REPOSITORIES:
                    self.assertEqual(self.images[f"docker://{repo}:{self.moving}"], expected)


class RegistryTest(unittest.TestCase):
    def test_numeric_versions(self):
        self.assertGreater(promote.version_key("0.65.10"), promote.version_key("0.65.7.4"))
        self.assertEqual(promote.version_key("0.65.10.0"), promote.version_key("0.65.10"))

    def test_only_explicit_not_found_permits_first_publication(self):
        for message, absent in (("manifest unknown: unknown tag", True), ("unauthorized", False),
                                ("connection timed out", False), ("denied", False)):
            result = subprocess.CompletedProcess([], 1, b"", f"reading manifest abc: {message}".encode())
            with self.subTest(message=message), patch.object(promote.subprocess, "run", return_value=result):
                if absent:
                    self.assertIsNone(promote.manifest_digest(f"docker://{promote.AIS}:abc"))
                else:
                    with self.assertRaises(RuntimeError):
                        promote.manifest_digest(f"docker://{promote.AIS}:abc")
