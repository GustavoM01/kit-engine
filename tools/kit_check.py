"""Check a generated kit (stdlib only).

Usage: python tools/kit_check.py [--allow-slots] KIT_DIR

Checks:
- no remaining CUSTOMIZE markers (skipped with --allow-slots, for engine CI)
- no Jinja leftovers ({{, {%, {#; `${{` is a GitHub Actions expression)
- every relative Markdown link resolves to a file or folder in the kit
- required files for the kit's answers exist
- every .json file is valid JSON

Exit code 0 when the kit passes, 1 when there are findings, 2 on bad usage.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from dataclasses import dataclass
from pathlib import Path

ANSWERS_FILE = ".copier-answers.yml"
TEXT_SUFFIXES = {".md", ".yml", ".yaml", ".json", ".txt", ""}
SKIP_DIRS = {".git"}

# Files every kit must have, then files required per answer value.
# Extended as layers are added (docs/plan.md, Phase 2).
REQUIRED_BASE = (
    ANSWERS_FILE,
    "README.md",
    "AGENTS.md",
    "CLAUDE.md",
    "SECURITY.md",
    "DECISIONS.md",
    ".claude/settings.json",
    ".claude/hooks/block-secrets.sh",
    ".github/pull_request_template.md",
    "docs/standards/hard-rules.md",
    "docs/standards/base.md",
    "docs/project-rules.md",
    "docs/brief.md",
    "docs/plan.md",
    "docs/open-questions.md",
    "docs/glossary.md",
    "docs/threat-model.md",
    "docs/data-inventory.md",
    "docs/overview.md",
    "docs/backlog.md",
    "docs/kickoff-prompt.md",
    "docs/customize-prompt.md",
    "docs/adr/template.md",
)
REQUIRED_BY_ANSWER: dict[tuple[str, str], tuple[str, ...]] = {
    ("nature", "app"): (
        "docs/standards/nature-app.md",
        "docs/requirements.md",
        "docs/architecture.md",
        "docs/look-and-design.md",
    ),
    ("stack", "flutter"): (
        "docs/standards/stack-flutter.md",
        "docs/adr/0100-flutter.md",
    ),
    ("stack", "kotlin-android"): (
        "docs/standards/stack-kotlin-android.md",
        "docs/adr/0100-kotlin-android.md",
    ),
    ("stack", "python-desktop"): (
        "docs/standards/stack-python-desktop.md",
        "docs/adr/0100-python-desktop.md",
    ),
    ("backend", "none"): ("docs/standards/capability-backend-none.md",),
    ("backend", "own"): (
        "docs/standards/capability-backend-own.md",
        "docs/adr/0150-backend-own.md",
    ),
    ("backend", "baas"): (
        "docs/standards/capability-backend-baas.md",
        "docs/adr/0150-backend-vendor.md",
    ),
    ("auth", "local"): (
        "docs/standards/capability-auth-local.md",
        "docs/adr/0200-local-identity-and-keys.md",
    ),
    ("auth", "oidc"): (
        "docs/standards/capability-auth-oidc.md",
        "docs/adr/0200-identity-provider.md",
    ),
    ("sync", "file_exchange"): (
        "docs/standards/capability-sync-file-exchange.md",
        "docs/adr/0250-sync-file-exchange.md",
    ),
    ("sync", "server"): (
        "docs/standards/capability-sync-server.md",
        "docs/adr/0250-sync-server.md",
    ),
    ("sync", "p2p_bluetooth"): (
        "docs/standards/capability-sync-p2p-bluetooth.md",
        "docs/adr/0250-sync-p2p-bluetooth.md",
    ),
    ("offline_first", "true"): (
        "docs/standards/capability-offline-first.md",
        "docs/adr/0300-conflict-resolution.md",
    ),
    ("data_sensitivity", "personal"): ("docs/standards/capability-data-personal.md",),
    ("data_sensitivity", "special"): (
        "docs/standards/capability-data-personal.md",
        "docs/standards/capability-data-special.md",
        "docs/dpia.md",
    ),
    ("data_collection", "external"): (
        "docs/standards/capability-collection-external.md",
        "docs/adr/0450-data-sources.md",
    ),
    ("permission_budget", "zero"): ("docs/standards/capability-permissions-zero.md",),
    ("permission_budget", "minimal"): (
        "docs/standards/capability-permissions-minimal.md",
    ),
}

SLOT_RE = re.compile(r"CUSTOMIZE:")
# `${{ ... }}` is a GitHub Actions expression, not Jinja.
JINJA_RE = re.compile(r"(?<!\$)\{\{|\{%|\{#")
# [text](target) or [text](target "title"); images too. Not reference links.
LINK_RE = re.compile(r"!?\[[^\]]*\]\(\s*<?([^)\s>]+)>?(?:\s+\"[^\"]*\")?\s*\)")
FENCE_RE = re.compile(r"^\s*(```|~~~)")
INLINE_CODE_RE = re.compile(r"`[^`]*`")
SCHEME_RE = re.compile(r"^[a-zA-Z][a-zA-Z0-9+.-]*:")


@dataclass(frozen=True)
class Finding:
    path: str
    line: int
    message: str

    def __str__(self) -> str:
        return f"{self.path}:{self.line}: {self.message}"


def read_answers(kit: Path) -> dict[str, str]:
    """Read top-level scalar answers from .copier-answers.yml.

    Only `key: value` lines at column 0 are read; that is all the
    required-file rules need, and it keeps the tool stdlib-only.
    """
    answers: dict[str, str] = {}
    path = kit / ANSWERS_FILE
    if not path.is_file():
        return answers
    for line in path.read_text(encoding="utf-8").splitlines():
        match = re.match(r"^([A-Za-z_][A-Za-z0-9_]*):\s*(.*)$", line)
        if match:
            answers[match.group(1)] = match.group(2).strip().strip("'\"")
    return answers


def kit_files(kit: Path) -> list[Path]:
    files = []
    for path in sorted(kit.rglob("*")):
        rel = path.relative_to(kit)
        if any(part in SKIP_DIRS for part in rel.parts):
            continue
        if path.is_file():
            files.append(path)
    return files


def is_text(path: Path) -> bool:
    return path.suffix.lower() in TEXT_SUFFIXES


def check_required(kit: Path) -> list[Finding]:
    answers = read_answers(kit)
    required = list(REQUIRED_BASE)
    for (key, value), files in REQUIRED_BY_ANSWER.items():
        if answers.get(key) == value:
            required.extend(files)
    return [
        Finding(name, 0, "required file is missing")
        for name in required
        if not (kit / name).is_file()
    ]


def check_text(kit: Path, path: Path, allow_slots: bool) -> list[Finding]:
    rel = path.relative_to(kit).as_posix()
    findings: list[Finding] = []
    try:
        text = path.read_text(encoding="utf-8")
    except UnicodeDecodeError:
        return [Finding(rel, 0, "not valid UTF-8")]
    in_fence = False
    for number, line in enumerate(text.splitlines(), start=1):
        if not allow_slots and SLOT_RE.search(line):
            findings.append(Finding(rel, number, "unfilled CUSTOMIZE slot"))
        if JINJA_RE.search(line):
            findings.append(Finding(rel, number, "Jinja leftover"))
        if path.suffix.lower() != ".md":
            continue
        if FENCE_RE.match(line):
            in_fence = not in_fence
            continue
        if in_fence:
            continue
        for target in LINK_RE.findall(INLINE_CODE_RE.sub("", line)):
            problem = check_link(kit, path, target)
            if problem:
                findings.append(Finding(rel, number, problem))
    if path.suffix.lower() == ".json":
        try:
            json.loads(text)
        except json.JSONDecodeError as error:
            findings.append(Finding(rel, error.lineno, f"invalid JSON: {error.msg}"))
    return findings


def check_link(kit: Path, source: Path, target: str) -> str | None:
    if target.startswith("#") or SCHEME_RE.match(target) or target.startswith("//"):
        return None
    path_part = target.split("#", 1)[0].split("?", 1)[0]
    if not path_part:
        return None
    if path_part.startswith("/"):
        resolved = (kit / path_part.lstrip("/")).resolve()
    else:
        resolved = (source.parent / path_part).resolve()
    if not resolved.is_relative_to(kit.resolve()):
        return f"link leaves the kit: {target}"
    if not resolved.exists():
        return f"broken link: {target}"
    return None


def check_kit(kit: Path, allow_slots: bool = False) -> list[Finding]:
    findings = check_required(kit)
    for path in kit_files(kit):
        if is_text(path):
            findings.extend(check_text(kit, path, allow_slots))
    return findings


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Check a generated kit.")
    parser.add_argument("kit", type=Path, help="kit directory")
    parser.add_argument(
        "--allow-slots",
        action="store_true",
        help="do not fail on CUSTOMIZE slots (engine CI)",
    )
    args = parser.parse_args(argv)
    if not args.kit.is_dir():
        print(f"not a directory: {args.kit}", file=sys.stderr)
        return 2
    findings = check_kit(args.kit, allow_slots=args.allow_slots)
    for finding in findings:
        print(finding)
    if findings:
        print(f"kit-check: {len(findings)} finding(s)", file=sys.stderr)
        return 1
    print("kit-check: ok")
    return 0


if __name__ == "__main__":
    sys.exit(main())
