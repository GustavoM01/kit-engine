"""Tests for tools/kit_check.py: one test per failure type (stdlib unittest)."""

from __future__ import annotations

import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "tools"))

import kit_check  # noqa: E402

ANSWERS = "_commit: v0.1.0\nnature: other\nproject_slug: demo\n"


class KitCheckTest(unittest.TestCase):
    def setUp(self) -> None:
        self._tmp = tempfile.TemporaryDirectory()
        self.kit = Path(self._tmp.name)
        for name in kit_check.REQUIRED_BASE:
            self.write(name, "{}\n" if name.endswith(".json") else "# Placeholder\n")
        self.write(".copier-answers.yml", ANSWERS)
        self.write("README.md", "# Demo\n\nSee [the brief](docs/brief.md).\n")
        self.write("docs/brief.md", "# Brief\n\nBack to [README](../README.md#demo).\n")

    def tearDown(self) -> None:
        self._tmp.cleanup()

    def write(self, rel: str, text: str) -> None:
        path = self.kit / rel
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8")

    def messages(self, allow_slots: bool = False) -> list[str]:
        return [str(f) for f in kit_check.check_kit(self.kit, allow_slots)]

    def test_valid_kit_passes(self) -> None:
        self.assertEqual(self.messages(), [])
        self.assertEqual(kit_check.main([str(self.kit)]), 0)

    def test_customize_slot_fails(self) -> None:
        self.write("docs/brief.md", "<!-- CUSTOMIZE:brief\nguide\n-->\nx\n<!-- /CUSTOMIZE -->\n")
        self.assertEqual(self.messages(), ["docs/brief.md:1: unfilled CUSTOMIZE slot"])
        self.assertEqual(kit_check.main([str(self.kit)]), 1)

    def test_allow_slots_skips_slot_check(self) -> None:
        self.write("docs/brief.md", "<!-- CUSTOMIZE:brief -->\nx\n<!-- /CUSTOMIZE -->\n")
        self.assertEqual(self.messages(allow_slots=True), [])

    def test_jinja_leftovers_fail(self) -> None:
        self.write("docs/brief.md", "a {{ name }}\nb {% if x %}\nc {# note #}\n")
        self.assertEqual(
            self.messages(),
            [f"docs/brief.md:{n}: Jinja leftover" for n in (1, 2, 3)],
        )

    def test_github_actions_expression_is_not_jinja(self) -> None:
        self.write(".github/workflows/x.yml", "token: ${{ github.token }}\n")
        self.assertEqual(self.messages(), [])

    def test_broken_relative_link_fails(self) -> None:
        self.write("README.md", "See [missing](docs/missing.md#x).\n")
        self.assertEqual(self.messages(), ["README.md:1: broken link: docs/missing.md#x"])

    def test_link_leaving_kit_fails(self) -> None:
        self.write("README.md", "See [outside](../outside.md).\n")
        self.assertEqual(self.messages(), ["README.md:1: link leaves the kit: ../outside.md"])

    def test_external_anchor_and_code_links_ignored(self) -> None:
        self.write(
            "README.md",
            "[a](https://example.com) [b](#top) [c](mailto:x@example.com)\n"
            "`[d](nope.md)`\n```\n[e](nope.md)\n```\n",
        )
        self.assertEqual(self.messages(), [])

    def test_missing_required_file_fails(self) -> None:
        (self.kit / "README.md").unlink()
        self.write("docs/brief.md", "# Brief\n")
        self.assertEqual(self.messages(), ["README.md:0: required file is missing"])

    def test_required_by_answer(self) -> None:
        original = kit_check.REQUIRED_BY_ANSWER
        kit_check.REQUIRED_BY_ANSWER = {("nature", "other"): ("docs/other.md",)}
        try:
            self.assertEqual(self.messages(), ["docs/other.md:0: required file is missing"])
        finally:
            kit_check.REQUIRED_BY_ANSWER = original

    def test_invalid_json_fails(self) -> None:
        self.write(".claude/settings.json", '{"permissions": {"deny": [}\n')
        result = self.messages()
        self.assertEqual(len(result), 1)
        self.assertTrue(result[0].startswith(".claude/settings.json:1: invalid JSON"))

    def test_not_a_directory_is_usage_error(self) -> None:
        self.assertEqual(kit_check.main([str(self.kit / "nope")]), 2)


if __name__ == "__main__":
    unittest.main()
