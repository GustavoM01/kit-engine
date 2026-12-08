"""Tests for the kit's secret-blocking hook (template/.claude/hooks/block-secrets.sh)."""

from __future__ import annotations

import json
import shutil
import subprocess
import unittest
from pathlib import Path

HOOK = Path(__file__).resolve().parent.parent / "template" / ".claude" / "hooks" / "block-secrets.sh"

# Built at run time so no secret-shaped literal sits in the repository for scanners to flag.
FAKE_SECRETS = {
    "aws": "AKIA" + "Q" * 16,
    "github": "ghp_" + "a1" * 18,
    "anthropic": "sk-ant-" + "x" * 30,
    "private key": "-----BEGIN RSA " + "PRIVATE KEY-----",
}


def run_hook(tool_input: dict[str, str]) -> subprocess.CompletedProcess[str]:
    payload = json.dumps({"tool_name": "Write", "tool_input": tool_input})
    return subprocess.run(["bash", str(HOOK)], input=payload, capture_output=True, text=True, check=False)


@unittest.skipIf(shutil.which("bash") is None, "bash not available")
class BlockSecretsHookTest(unittest.TestCase):
    def test_blocks_secret_formats(self) -> None:
        for name, secret in FAKE_SECRETS.items():
            with self.subTest(name):
                result = run_hook({"file_path": "config.txt", "content": f"key = {secret}\n"})
                self.assertEqual(result.returncode, 2)
                self.assertIn("Blocked", result.stderr)

    def test_allows_ordinary_input(self) -> None:
        result = run_hook({"file_path": "notes.md", "content": "Use a placeholder such as YOUR_API_KEY.\n"})
        self.assertEqual(result.returncode, 0, result.stderr)


if __name__ == "__main__":
    unittest.main()
