import json
import os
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

        def api(endpoint):
            if "/jobs?" in endpoint:
                return {"jobs": [{"name": "Candidate manifest " + self.digest, "conclusion": "success"}]}
            return self.run

        def copy(command, check):
            self.assertEqual(command[:4], ["skopeo", "copy", "--all", "--preserve-digests"])
            source, destination = command[-2:]
            if destination == self.fail_on:
                raise RuntimeError("registry unavailable")
            self.images[destination] = source.split("@")[1]

        config = {"config": {"Labels": {"org.opencontainers.image.version": "v0.65.7.4-SAOPAULO"}}}
        for mock in (
            patch.dict(os.environ, GITHUB_SERVER_URL="https://github.com", GITHUB_REPOSITORY=self.repo,
                       CANDIDATE_URL=self.url),
            patch.object(promote, "github_api", side_effect=api),
            patch.object(promote, "manifest_digest", side_effect=self.images.get),
            patch.object(promote.subprocess, "check_output", return_value=json.dumps(config)),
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
        promote.promote_stable()
        for repo in (first, second):
            for tag in (self.fixed, self.moving):
                self.assertEqual(self.images[f"docker://{repo}:{tag}"], self.digest)
        self.assertEqual(self.images[f"docker://{promote.AIS}:metabase-sp-candidate"], self.newer)

    def test_conflicting_fixed_tag_stops_both_channels(self):
        repo = promote.STABLE_REPOSITORIES[-1]
        self.images[f"docker://{repo}:{self.fixed}"] = self.newer
        with self.assertRaisesRegex(ValueError, "Fixed tag"):
            promote.promote_stable()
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
