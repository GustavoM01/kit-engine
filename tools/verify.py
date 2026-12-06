"""Generate every catalog combination and check it (stdlib only).

Usage: python tools/verify.py [--update-golden]

- tests/test_*.py: unit tests for the engine tools.
- tests/answers/*.yml: each must generate successfully and pass
  kit_check --allow-slots, and its files must equal the snapshot in
  tests/golden/<combo>/ (all generated files except .copier-answers.yml,
  whose _commit changes with every commit). --update-golden rewrites
  the snapshots instead (make golden); review the diff before committing.
- tests/filled/<combo>/<slot>.md: when present, each fragment replaces its
  slot block in a copy of the generated kit, and the result must pass the
  strict kit_check (no slots left). Proves the slots can be filled into a
  complete kit.
- tests/invalid/*.yml: each must be rejected; the first line
  `# expect: <text>` names text that must appear in Copier's output.
"""

from __future__ import annotations

import filecmp
import re
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

import kit_check

ROOT = Path(__file__).resolve().parent.parent
COPIER = [sys.executable, "-m", "copier"]
GOLDEN = ROOT / "tests" / "golden"
NOT_IN_GOLDEN = {".copier-answers.yml"}


def snapshot_files(root: Path) -> set[str]:
    return {
        p.relative_to(root).as_posix()
        for p in root.rglob("*")
        if p.is_file() and p.relative_to(root).as_posix() not in NOT_IN_GOLDEN
    }


def compare_golden(kit: Path, golden: Path) -> list[str]:
    """Return differences between a generated kit and its snapshot."""
    if not golden.is_dir():
        return [f"missing snapshot {golden.relative_to(ROOT)} (run make golden)"]
    got, want = snapshot_files(kit), snapshot_files(golden)
    problems = [f"unexpected file {name}" for name in sorted(got - want)]
    problems += [f"missing file {name}" for name in sorted(want - got)]
    for name in sorted(got & want):
        if not filecmp.cmp(kit / name, golden / name, shallow=False):
            problems.append(f"content differs: {name}")
    return problems


SLOT_RE = re.compile(r"<!-- CUSTOMIZE:([a-z0-9-]+)")
PROMPT_ROW_RE = re.compile(r"^\| `([^`]+)` \| `([a-z0-9-]+)` \|", re.MULTILINE)


def check_slot_list(kit: Path) -> list[str]:
    """Slots listed in docs/customize-prompt.md must equal the slots generated."""
    generated = set()
    for path in kit.rglob("*.md"):
        for name in SLOT_RE.findall(path.read_text(encoding="utf-8")):
            generated.add((path.relative_to(kit).as_posix(), name))
    prompt = kit / "docs" / "customize-prompt.md"
    listed = set(PROMPT_ROW_RE.findall(prompt.read_text(encoding="utf-8")))
    problems = [f"slot not in customize-prompt: {f} {n}" for f, n in sorted(generated - listed)]
    problems += [f"customize-prompt lists missing slot: {f} {n}" for f, n in sorted(listed - generated)]
    return problems


def check_layer_blocks() -> list[str]:
    """Each path in copier.yml's layer _exclude blocks: one block, real file.

    Reads copier.yml as text (stdlib only): within `_exclude:`, a line that
    is a block scalar start (`- |`) opens a layer block and indented lines
    starting with `/` are the paths that block owns.
    """
    owners: dict[str, int] = {}
    problems: list[str] = []
    in_exclude, block = False, 0
    for line in (ROOT / "copier.yml").read_text(encoding="utf-8").splitlines():
        if re.match(r"^\S", line):
            in_exclude = line.startswith("_exclude:")
            continue
        if not in_exclude:
            continue
        if re.match(r"^\s+- \|", line):
            block += 1
            continue
        match = re.match(r"^\s+/(\S+)$", line)
        if not match or not block:
            continue
        path = match.group(1)
        if path in owners and owners[path] != block:
            problems.append(f"copier.yml: {path} is claimed by two layer blocks")
        owners[path] = block
        source = ROOT / "template" / path
        if not (source.exists() or source.with_name(source.name + ".jinja").exists()):
            problems.append(f"copier.yml: layer block lists {path}, not in template/")
    return problems


FILLED = ROOT / "tests" / "filled"
BLOCK_RE = re.compile(
    r"<!-- CUSTOMIZE:([a-z0-9-]+)\b.*?<!-- /CUSTOMIZE -->\n?", re.DOTALL
)


def fill_slots(kit: Path, fragments: Path) -> list[str]:
    """Replace every slot block with tests/filled/<combo>/<slot>.md."""
    problems: list[str] = []
    used: set[str] = set()
    for path in kit.rglob("*.md"):
        text = path.read_text(encoding="utf-8")

        def replace(match: re.Match[str]) -> str:
            fragment = fragments / f"{match.group(1)}.md"
            if not fragment.is_file():
                problems.append(f"no fill for slot {match.group(1)}")
                return match.group(0)
            used.add(match.group(1))
            return fragment.read_text(encoding="utf-8")

        new = BLOCK_RE.sub(replace, text)
        if new != text:
            path.write_text(new, encoding="utf-8")
    unused = {p.stem for p in fragments.glob("*.md")} - used
    problems += [f"fill {name}.md matches no slot" for name in sorted(unused)]
    return problems


def check_filled(kit: Path, combo: str) -> list[str]:
    fragments = FILLED / combo
    if not fragments.is_dir():
        return []
    with tempfile.TemporaryDirectory(prefix="kit-filled-") as tmp:
        filled = Path(tmp) / combo
        shutil.copytree(kit, filled)
        problems = fill_slots(filled, fragments)
        problems += [str(f) for f in kit_check.check_kit(filled)]
    return problems


def update_golden(kit: Path, golden: Path) -> None:
    if golden.exists():
        shutil.rmtree(golden)
    for name in snapshot_files(kit):
        target = golden / name
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(kit / name, target)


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


def main(argv: list[str]) -> int:
    rewrite = "--update-golden" in argv
    failures: list[str] = []
    suite = unittest.defaultTestLoader.discover(
        str(ROOT / "tests"), top_level_dir=str(ROOT)
    )
    if not unittest.TextTestRunner(verbosity=0).run(suite).wasSuccessful():
        failures.append("unit tests failed")
    failures += check_layer_blocks()
    with tempfile.TemporaryDirectory(prefix="kit-verify-") as tmp:
        out = Path(tmp)
        for answers in sorted((ROOT / "tests" / "answers").glob("*.yml")):
            result = generate(answers, out / answers.stem)
            if result.returncode != 0:
                failures.append(f"{answers.name}: generation failed\n{result.stderr}")
                continue
            kit = out / answers.stem
            findings = [str(f) for f in kit_check.check_kit(kit, allow_slots=True)]
            findings += check_slot_list(kit)
            if findings:
                listed = "\n".join(f"  {f}" for f in findings)
                failures.append(f"{answers.name}: kit-check failed\n{listed}")
                continue
            problems = check_filled(kit, answers.stem)
            if problems:
                listed = "\n".join(f"  {p}" for p in problems)
                failures.append(f"{answers.name}: filled kit failed\n{listed}")
                continue
            golden = GOLDEN / answers.stem
            if rewrite:
                update_golden(kit, golden)
                print(f"ok    golden updated {answers.name}")
                continue
            problems = compare_golden(kit, golden)
            if problems:
                listed = "\n".join(f"  {p}" for p in problems)
                failures.append(f"{answers.name}: golden test failed\n{listed}")
            else:
                print(f"ok    generate + kit-check + golden {answers.name}")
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
    sys.exit(main(sys.argv[1:]))
