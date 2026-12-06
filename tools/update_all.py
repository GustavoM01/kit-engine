"""Check, then update, every kit listed in a file (stdlib only; ADR 0008).

Usage: python tools/update_all.py KITS_FILE [--yes] [--vcs-ref REF]

KITS_FILE lists one kit folder per line (blank lines and # comments are
ignored; relative paths are relative to the file). For each kit the
check report is printed, then the update runs. A kit whose update would
delete files is skipped unless --yes is given; run `make update` on it
to confirm interactively. Exit code 1 if any kit was skipped or failed.
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

import update_kit


def read_kits(listing: Path) -> list[Path]:
    kits = []
    for line in listing.read_text(encoding="utf-8").splitlines():
        line = line.split("#", 1)[0].strip()
        if line:
            path = Path(line).expanduser()
            kits.append(path if path.is_absolute() else listing.parent / path)
    return kits


def update_one(kit: Path, assume_yes: bool, vcs_ref: str | None) -> str:
    print(f"\n=== {kit}")
    if not kit.is_dir():
        print("  not a directory")
        return "failed"
    try:
        update_kit.ensure_clean_repo(kit)
        report = update_kit.dry_run(kit, vcs_ref, [])
    except update_kit.UpdateError as error:
        print(f"  {error}")
        return "failed"
    update_kit.print_report(kit, report)
    if not report.changed and report.old_version == report.new_version:
        return "up to date"
    if report.deleted and not assume_yes:
        print("  Skipped: deletions need confirmation (make update DEST=...).")
        return "skipped"
    try:
        update_kit.copier_update(kit, vcs_ref, [])
    except update_kit.UpdateError as error:
        print(f"  {error}")
        return "failed"
    return "updated (review git diff and commit)"


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Update every listed kit.")
    parser.add_argument("kits_file", type=Path)
    parser.add_argument("--yes", action="store_true", help="confirm deletions")
    parser.add_argument("--vcs-ref", help="template version (default: latest tag)")
    args = parser.parse_args(argv)
    if not args.kits_file.is_file():
        print(f"not a file: {args.kits_file}", file=sys.stderr)
        return 2
    results = {
        kit: update_one(kit, args.yes, args.vcs_ref)
        for kit in read_kits(args.kits_file)
    }
    print("\nSummary:")
    for kit, outcome in results.items():
        print(f"  {outcome:40} {kit}")
    bad = [o for o in results.values() if o in ("skipped", "failed")]
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
