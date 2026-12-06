"""Update a kit from the engine template, safely (stdlib only; ADR 0008).

Usage:
  python tools/update_kit.py --check KIT [--vcs-ref REF] [--data KEY=VALUE ...]
  python tools/update_kit.py KIT [--yes] [--vcs-ref REF] [--data KEY=VALUE ...]

Both run `copier update --defaults` first in a throwaway clone of the kit
and report what would be created, modified and deleted. --check stops
there. Otherwise, if any file would be deleted, the deletions are listed
and the update stops until confirmed (typing "yes", or --yes). When a
docs/standards/capability-*.md file changes, a notice asks to review
docs/threat-model.md.

The kit must be a git repository with a clean working tree.
Exit codes: 0 ok, 1 aborted or failed, 2 bad usage.
"""

from __future__ import annotations

import argparse
import re
import subprocess
import sys
import tempfile
from dataclasses import dataclass, field
from pathlib import Path

ANSWERS = ".copier-answers.yml"
CAPABILITY_RE = re.compile(r"^docs/standards/capability-[^/]+\.md$")
CONFLICT_MARK = "<<<<<<< "


@dataclass
class Report:
    created: list[str] = field(default_factory=list)
    modified: list[str] = field(default_factory=list)
    deleted: list[str] = field(default_factory=list)
    conflicts: list[str] = field(default_factory=list)
    old_version: str = "?"
    new_version: str = "?"

    @property
    def changed(self) -> list[str]:
        return self.created + self.modified + self.deleted

    @property
    def capability_changes(self) -> list[str]:
        return [p for p in self.changed if CAPABILITY_RE.match(p)]


class UpdateError(Exception):
    pass


def git(cwd: Path, *args: str) -> str:
    result = subprocess.run(
        ["git", *args], cwd=cwd, capture_output=True, text=True, check=False
    )
    if result.returncode != 0:
        raise UpdateError(f"git {' '.join(args)} failed: {result.stderr.strip()}")
    return result.stdout


def copier_update(kit: Path, vcs_ref: str | None, data: list[str]) -> None:
    cmd = [sys.executable, "-m", "copier", "update", "--defaults", "--quiet"]
    if vcs_ref:
        cmd.append(f"--vcs-ref={vcs_ref}")
    for item in data:
        cmd += ["--data", item]
    result = subprocess.run(cmd, cwd=kit, capture_output=True, text=True, check=False)
    if result.returncode != 0:
        raise UpdateError(f"copier update failed:\n{result.stderr.strip()}")


def answer_version(path: Path) -> str:
    if not path.is_file():
        return "?"
    match = re.search(r"^_commit:\s*(\S+)", path.read_text(encoding="utf-8"), re.M)
    return match.group(1) if match else "?"


def ensure_clean_repo(kit: Path) -> None:
    if not (kit / ANSWERS).is_file():
        raise UpdateError(f"{kit} has no {ANSWERS}; not a generated kit")
    try:
        status = git(kit, "status", "--porcelain")
    except UpdateError as error:
        raise UpdateError(f"{kit} is not a git repository") from error
    if status.strip():
        raise UpdateError(f"{kit} has uncommitted changes; commit or stash them first")


def dry_run(kit: Path, vcs_ref: str | None, data: list[str]) -> Report:
    """Run the update in a throwaway clone and report the changes."""
    report = Report(old_version=answer_version(kit / ANSWERS))
    with tempfile.TemporaryDirectory(prefix="kit-update-") as tmp:
        clone = Path(tmp) / "kit"
        git(Path(tmp), "clone", "--quiet", "--no-hardlinks", str(kit.resolve()), str(clone))
        copier_update(clone, vcs_ref, data)
        report.new_version = answer_version(clone / ANSWERS)
        status = git(clone, "status", "--porcelain", "--untracked-files=all")
        for line in status.splitlines():
            code, path = line[:2], line[3:]
            if path == ANSWERS:
                continue
            if "D" in code:
                report.deleted.append(path)
            elif code == "??" or "A" in code:
                report.created.append(path)
            else:
                report.modified.append(path)
            if path.endswith(".rej"):
                report.conflicts.append(path)
            elif "D" not in code:
                text = (clone / path).read_text(encoding="utf-8", errors="replace")
                if CONFLICT_MARK in text:
                    report.conflicts.append(path)
    for items in (report.created, report.modified, report.deleted, report.conflicts):
        items.sort()
    return report


def print_report(kit: Path, report: Report) -> None:
    print(f"Kit {kit}: template {report.old_version} -> {report.new_version}")
    if not report.changed:
        print("  No file changes.")
    for label, items in (
        ("create", report.created),
        ("modify", report.modified),
        ("DELETE", report.deleted),
    ):
        for path in items:
            print(f"  {label:7} {path}")
    if report.deleted:
        print()
        print("WARNING: this update deletes the files marked DELETE above.")
        print("  An answer changed or the template removed them. Customized content in")
        print("  them is lost from the working tree (git history keeps it).")
    if report.conflicts:
        print()
        print("WARNING: merge conflicts to resolve by hand after updating:")
        for path in report.conflicts:
            print(f"  {path}")
    if report.capability_changes:
        print()
        print("NOTICE: capability standards changed; review docs/threat-model.md:")
        for path in report.capability_changes:
            print(f"  {path}")


def confirm(prompt: str) -> bool:
    try:
        return input(prompt).strip().lower() == "yes"
    except EOFError:
        return False


def run(
    kit: Path,
    check: bool,
    assume_yes: bool,
    vcs_ref: str | None = None,
    data: list[str] | None = None,
) -> int:
    data = data or []
    try:
        ensure_clean_repo(kit)
        report = dry_run(kit, vcs_ref, data)
    except UpdateError as error:
        print(f"update: {error}", file=sys.stderr)
        return 1
    print_report(kit, report)
    if check:
        return 0
    if not report.changed and report.old_version == report.new_version:
        print("Already up to date.")
        return 0
    if report.deleted and not assume_yes:
        if not confirm("Type 'yes' to delete these files and update: "):
            print("Aborted; the kit is unchanged.")
            return 1
    try:
        copier_update(kit, vcs_ref, data)
    except UpdateError as error:
        print(f"update: {error}", file=sys.stderr)
        return 1
    print()
    print("Updated. Review `git diff`, resolve any conflicts, then commit.")
    return 0


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Update a kit safely.")
    parser.add_argument("kit", type=Path)
    parser.add_argument("--check", action="store_true", help="report only")
    parser.add_argument("--yes", action="store_true", help="confirm deletions")
    parser.add_argument("--vcs-ref", help="template version (default: latest tag)")
    parser.add_argument(
        "--data", action="append", default=[], metavar="KEY=VALUE",
        help="change an answer (may repeat)",
    )
    args = parser.parse_args(argv)
    if not args.kit.is_dir():
        print(f"not a directory: {args.kit}", file=sys.stderr)
        return 2
    return run(args.kit, args.check, args.yes, args.vcs_ref, args.data)


if __name__ == "__main__":
    sys.exit(main())
