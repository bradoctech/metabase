import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

import resolve_version


class ResolveVersionTest(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.upstream = Path(temp.name, "upstream")
        self.source = Path(temp.name, "source")
        self.git("init", "-q", "-b", "main", str(self.upstream))
        self.git("commit", "--allow-empty", "-qm", "base", cwd=self.upstream)
        self.git("tag", "v0.64.10", cwd=self.upstream)
        self.git("branch", "side", cwd=self.upstream)
        self.git("commit", "--allow-empty", "-qm", "nearer release", cwd=self.upstream)
        self.git("tag", "-a", "v0.64.2.1", "-m", "annotated release", cwd=self.upstream)
        self.git("switch", "-q", "side", cwd=self.upstream)
        self.git("commit", "--allow-empty", "-qm", "side release", cwd=self.upstream)
        self.git("tag", "v0.64.99", cwd=self.upstream)
        self.git("tag", "v0.65.1", cwd=self.upstream)
        self.git("switch", "-q", "main", cwd=self.upstream)
        self.git("merge", "-q", "--no-ff", "side", "-m", "merge", cwd=self.upstream)
        self.git("tag", "v0.64.11-RC1", cwd=self.upstream)
        self.git("tag", "v1.64.11", cwd=self.upstream)
        self.git("clone", "-q", "--depth=1", "--no-tags", self.upstream.as_uri(), str(self.source))
        self.git("config", f"url.{self.upstream.as_uri()}.insteadOf", resolve_version.UPSTREAM, cwd=self.source)
        self.git("tag", "v0.64.100", cwd=self.source)
        self.revision = self.git("rev-parse", "HEAD", cwd=self.source).strip()

    @staticmethod
    def git(*args, cwd=None):
        return subprocess.check_output(
            ["git", "-c", "user.name=Test", "-c", "user.email=test@example.com", *args],
            cwd=cwd, text=True,
        )

    def resolve(self, branch):
        return subprocess.run(
            [sys.executable, resolve_version.__file__, branch, self.revision],
            cwd=self.source, text=True, capture_output=True,
        )

    def test_shallow_checkout_uses_nearest_official_numeric_first_parent_tag(self):
        result = self.resolve("saopaulov64")
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(result.stdout.strip(), "v0.64.2.1")

    def test_release_only_on_merged_side_is_rejected(self):
        result = self.resolve("saopaulov65")
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("No official v0.65 release on the first-parent history", result.stderr)

    def test_conflicting_official_tags_on_nearest_commit_fail_closed(self):
        self.git("tag", "v0.64.2.2", "v0.64.2.1^{}", cwd=self.upstream)
        result = self.resolve("saopaulov64")
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("Ambiguous official release", result.stderr)
