"""Tests for tools/update_kit.py and tools/update_all.py.

Builds a throwaway copy of the engine template, tags it v0.1.0, generates
a kit, changes the template and tags v0.2.0, then updates the kit.
"""

from __future__ import annotations

import contextlib
import io
import os
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))

import update_all  # noqa: E402
import update_kit  # noqa: E402

GIT_ENV = {
    "GIT_AUTHOR_NAME": "test",
    "GIT_AUTHOR_EMAIL": "test@example.invalid",
    "GIT_COMMITTER_NAME": "test",
    "GIT_COMMITTER_EMAIL": "test@example.invalid",
}
ANSWERS = ROOT / "tests" / "answers" / "app-mobile-flutter-local.yml"
CAPABILITY = "docs/standards/capability-sync-file-exchange.md"


def sh(cwd: Path, *cmd: str) -> str:
    return subprocess.run(
        cmd, cwd=cwd, check=True, capture_output=True, text=True
    ).stdout


def append(path: Path, text: str) -> None:
    path.write_text(path.read_text(encoding="utf-8") + text, encoding="utf-8")


class UpdateKitTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls._env = mock.patch.dict(os.environ, GIT_ENV)
        cls._env.start()
        cls._tmp = tempfile.TemporaryDirectory(prefix="kit-update-test-")
        base = Path(cls._tmp.name)
        engine = cls.engine = base / "engine"
        engine.mkdir()
        for name in ("template", "includes"):
            shutil.copytree(ROOT / name, engine / name)
        shutil.copy(ROOT / "copier.yml", engine / "copier.yml")
        sh(engine, "git", "init", "-q")
        sh(engine, "git", "add", "-A")
        sh(engine, "git", "commit", "-qm", "v0.1.0")
        sh(engine, "git", "tag", "v0.1.0")

        kit = cls.kit_v1 = base / "kit-v1"
        sh(base, sys.executable, "-m", "copier", "copy", "--defaults", "--quiet",
           "--data-file", str(ANSWERS), str(engine), str(kit))
        append(kit / "docs" / "brief.md", "\nCustomized by the project.\n")
        sh(kit, "git", "init", "-q")
        sh(kit, "git", "add", "-A")
        sh(kit, "git", "commit", "-qm", "kit")

        template = engine / "template" / "docs"
        append(template / "standards" / "base.md.jinja", "\nNew base rule in v0.2.0.\n")
        append(template / "brief.md.jinja", "\nNew brief guidance in v0.2.0.\n")
        append(template / "standards" / "capability-sync-file-exchange.md.jinja",
               "\nNew sync rule in v0.2.0.\n")
        sh(engine, "git", "commit", "-qam", "v0.2.0")
        sh(engine, "git", "tag", "v0.2.0")

    @classmethod
    def tearDownClass(cls) -> None:
        cls._tmp.cleanup()
        cls._env.stop()

    def setUp(self) -> None:
        self._kit_tmp = tempfile.TemporaryDirectory(prefix="kit-")
        self.kit = Path(self._kit_tmp.name) / "kit"
        shutil.copytree(self.kit_v1, self.kit)

    def tearDown(self) -> None:
        self._kit_tmp.cleanup()

    def run_update(self, *args: str, answer: str = "no") -> tuple[int, str]:
        out = io.StringIO()
        with contextlib.redirect_stdout(out), mock.patch("builtins.input", return_value=answer):
            code = update_kit.main([str(self.kit), *args])
        return code, out.getvalue()

    def read(self, rel: str) -> str:
        return (self.kit / rel).read_text(encoding="utf-8")

    def test_check_reports_without_changing_the_kit(self) -> None:
        code, out = self.run_update("--check")
        self.assertEqual(code, 0)
        self.assertIn("v0.1.0 -> v0.2.0", out)
        self.assertIn("modify  docs/standards/base.md", out)
        self.assertNotIn("docs/brief.md", out)
        self.assertIn("review docs/threat-model.md", out)
        self.assertIn(CAPABILITY, out)
        self.assertNotIn("New base rule", self.read("docs/standards/base.md"))
        self.assertEqual(sh(self.kit, "git", "status", "--porcelain"), "")

    def test_update_changes_template_files_only(self) -> None:
        code, out = self.run_update()
        self.assertEqual(code, 0, out)
        self.assertIn("New base rule in v0.2.0.", self.read("docs/standards/base.md"))
        self.assertIn("New sync rule in v0.2.0.", self.read(CAPABILITY))
        brief = self.read("docs/brief.md")
        self.assertIn("Customized by the project.", brief)
        self.assertNotIn("New brief guidance", brief)
        self.assertIn("_commit: v0.2.0", self.read(".copier-answers.yml"))

    def test_deletion_stops_until_confirmed(self) -> None:
        code, out = self.run_update("--data", "sync=none", answer="no")
        self.assertEqual(code, 1)
        self.assertIn("DELETE  " + CAPABILITY, out)
        self.assertIn("DELETE  docs/adr/0250-sync-file-exchange.md", out)
        self.assertIn("WARNING: this update deletes", out)
        self.assertIn("Aborted", out)
        self.assertTrue((self.kit / CAPABILITY).is_file())

        code, out = self.run_update("--data", "sync=none", answer="yes")
        self.assertEqual(code, 0, out)
        self.assertFalse((self.kit / CAPABILITY).exists())

    def test_yes_flag_confirms_deletions(self) -> None:
        code, out = self.run_update("--data", "sync=none", "--yes")
        self.assertEqual(code, 0, out)
        self.assertFalse((self.kit / CAPABILITY).exists())

    def test_dirty_kit_is_refused(self) -> None:
        append(self.kit / "docs" / "brief.md", "uncommitted\n")
        err = io.StringIO()
        with contextlib.redirect_stderr(err):
            code, _ = self.run_update("--check")
        self.assertEqual(code, 1)
        self.assertIn("uncommitted changes", err.getvalue())

    def test_update_all_updates_listed_kits(self) -> None:
        listing = self.kit.parent / "kits.txt"
        listing.write_text("# kits\nkit\n\nmissing-kit\n", encoding="utf-8")
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            code = update_all.main([str(listing)])
        self.assertEqual(code, 1)  # missing-kit failed
        self.assertIn("New base rule in v0.2.0.", self.read("docs/standards/base.md"))
        self.assertIn("updated", out.getvalue())
        self.assertIn("failed", out.getvalue())


if __name__ == "__main__":
    unittest.main()
