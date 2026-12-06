"""Generate every catalog combination and check it (stdlib only).

Usage: python tools/verify.py

- tests/answers/*.yml: each must generate successfully.
- tests/invalid/*.yml: each must be rejected; the first line
  `# expect: <text>` names text that must appear in Copier's output.
"""

from __future__ import annotations

import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
COPIER = [sys.executable, "-m", "copier"]


def generate(answers: Path, dest: Path) -> subprocess.CompletedProcess[str]:
    """Run `copier copy` from the working tree (HEAD plus dirty changes)."""
    cmd = [
        *COPIER,
        "copy",
        "--defaults",
        "--quiet",
        "--vcs-ref=HEAD",
        "--data-file",
        str(answers),
        str(ROOT),
        str(dest),
    ]
    return subprocess.run(cmd, capture_output=True, text=True, check=False)


def expected_text(answers: Path) -> str:
    first = answers.read_text(encoding="utf-8").splitlines()[0]
    prefix = "# expect:"
    if not first.startswith(prefix):
        raise SystemExit(f"{answers}: first line must be '{prefix} <text>'")
    return first[len(prefix):].strip()


def main() -> int:
    failures: list[str] = []
    with tempfile.TemporaryDirectory(prefix="kit-verify-") as tmp:
        out = Path(tmp)
        for answers in sorted((ROOT / "tests" / "answers").glob("*.yml")):
            result = generate(answers, out / answers.stem)
            if result.returncode != 0:
                failures.append(f"{answers.name}: generation failed\n{result.stderr}")
            else:
                print(f"ok    generate {answers.name}")
        for answers in sorted((ROOT / "tests" / "invalid").glob("*.yml")):
            want = expected_text(answers)
            result = generate(answers, out / f"invalid-{answers.stem}")
            output = result.stdout + result.stderr
            if result.returncode == 0:
                failures.append(f"{answers.name}: accepted, expected rejection")
            elif want not in output:
                failures.append(
                    f"{answers.name}: rejected without '{want}'\n{output}"
                )
            else:
                print(f"ok    reject   {answers.name}")
    for failure in failures:
        print(f"FAIL  {failure}", file=sys.stderr)
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())
