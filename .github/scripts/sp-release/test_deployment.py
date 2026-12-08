import os
import unittest
from unittest.mock import Mock, patch

import deployment
import promote


class CandidateDeploymentTest(unittest.TestCase):
    def setUp(self):
        self.repo = "bradoctech/metabase"
        self.env = patch.dict(os.environ, GITHUB_REPOSITORY=self.repo, GITHUB_SERVER_URL="https://github.com")
        self.env.start()
        self.addCleanup(self.env.stop)
        self.url = deployment.run_url(42)
        self.card_url = self.url + "?candidate=7&branch=saopaulov65&version=v0.65.7.4-SAOPAULO"
        self.digest = "sha256:" + "d" * 64
        self.revision = "c" * 40
        self.date = "2026-12-08T10:00:00Z"
        self.candidate = {"workflow_run": {"path": promote.CANDIDATE_WORKFLOW, "id": 42,
                                           "display_title": "Candidate · saopaulov65", "updated_at": self.date}}
        self.rollback = {"workflow_run": {"path": ".github/workflows/promote-sp-stable.yml", "id": 50,
                                          "display_title": "rollback-candidate · " + self.url,
                                          "updated_at": "2026-12-08T11:00:00Z"}}
        self.manual = {"inputs": {"candidate_url": self.url}}
        self.rows = []
        self.statuses = {}
        self.build = {"run_number": 7, "display_title": "Candidate · saopaulov65", "updated_at": self.date}

        def read(endpoint):
            if "/statuses?" in endpoint:
                return self.statuses[int(endpoint.split("/")[-2])][:1]
            return self.rows[:1]

        def post(endpoint, data):
            if endpoint.endswith("/statuses"):
                self.statuses[int(endpoint.split("/")[-2])].insert(0, data)
                return data
            row = dict(data, sha=data["ref"], id=len(self.rows) + 1)
            self.rows.insert(0, row)
            self.statuses[row["id"]] = []
            return row

        def receipt(url):
            self.assertEqual(url, self.url)
            return "42", self.build, self.digest

        for method, replacement in (
            ("candidate_record", receipt), ("github_api", read), ("verify_digest", Mock()),
            ("image_labels", Mock(return_value={"org.opencontainers.image.revision": self.revision})),
            ("image_version", Mock(return_value="0.65.7.4")), ("summary", Mock()),
            ("manifest_digest", Mock(return_value=self.digest)),
        ):
            mock = patch.object(promote, method, replacement)
            mock.start()
            self.addCleanup(mock.stop)
        mock = patch.object(deployment, "post", side_effect=post)
        self.post = mock.start()
        self.addCleanup(mock.stop)

    def test_publication_uses_source_sha_and_visible_original_build_url(self):
        deployment.record(self.candidate)
        row, = self.rows
        self.assertEqual((row["environment"], row["ref"]), ("candidate", self.revision))
        self.assertFalse(row["auto_merge"])
        self.assertEqual(row["payload"]["digest"], self.digest)
        status, = self.statuses[1]
        self.assertEqual((status["state"], status["environment_url"]), ("success", self.card_url))
        self.assertIn("saopaulov65", status["description"])
        self.assertIn("v0.65.7.4-SAOPAULO", status["description"])
        self.assertTrue(status["auto_inactive"])
        promote.verify_digest.assert_called_once_with(f"docker://{promote.AIS}:metabase-sp-build-42", self.digest)
        self.assertEqual({call.args[0] for call in promote.manifest_digest.call_args_list},
                         {f"docker://{repo}:{promote.CANDIDATE}" for repo in promote.CANDIDATE_REPOSITORIES})

    def test_rollback_and_backfill_retries_preserve_original_build(self):
        deployment.record(self.manual)
        deployment.record(self.manual)
        self.assertEqual(len(self.rows), 1)
        deployment.record(self.rollback)
        self.assertEqual(len(self.rows), 2)
        self.assertEqual(self.statuses[2][0]["log_url"], deployment.run_url(50))
        self.assertEqual(self.statuses[2][0]["environment_url"], self.card_url)
        deployment.record(self.candidate)
        self.assertEqual(len(self.rows), 2)
        self.statuses[2].clear()  # Deployment was created but its status write failed.
        deployment.record(self.rollback)
        self.assertEqual(len(self.rows), 2)
        self.assertEqual(self.statuses[2][0]["state"], "success")

    def test_reconcile_updates_existing_card_once_and_keeps_rollback_log(self):
        deployment.record(self.rollback)
        self.statuses[1][0]["environment_url"] = self.url
        deployment.record(self.manual)
        deployment.record(self.manual)
        self.assertEqual(len(self.rows), 1)
        self.assertEqual(len(self.statuses[1]), 2)
        self.assertEqual(self.statuses[1][0]["environment_url"], self.card_url)
        self.assertEqual(self.statuses[1][0]["log_url"], deployment.run_url(50))
        self.assertEqual(self.rows[0]["payload"]["build_url"], self.url)

    def test_mismatch_or_partial_publication_does_not_record_success(self):
        for event in (self.candidate, self.rollback, self.manual):
            with self.subTest(event=event):
                with patch.object(promote, "manifest_digest", side_effect=[self.digest, None]):
                    with self.assertRaisesRegex(ValueError, "missing or disagree"):
                        deployment.record(event)
        with patch.object(promote, "manifest_digest", return_value="sha256:" + "e" * 64):
            deployment.record(self.candidate)
            with self.assertRaisesRegex(ValueError, "no longer"):
                deployment.record(self.manual)
        self.post.assert_not_called()

    def test_verify_only_stable_and_failed_receipts_do_not_write(self):
        for path, title in ((promote.CANDIDATE_WORKFLOW, "Verify build · saopaulov65"),
                            (".github/workflows/promote-sp-stable.yml", "promote-stable · " + self.url),
                            (".github/workflows/promote-sp-stable.yml", "rollback-stable · " + self.url)):
            with self.subTest(title=title), self.assertRaises(ValueError):
                deployment.record({"workflow_run": {"path": path, "display_title": title}})
        with patch.object(promote, "candidate_record", side_effect=ValueError("failed run")):
            with self.assertRaises(ValueError):
                deployment.record(self.manual)
        self.post.assert_not_called()
