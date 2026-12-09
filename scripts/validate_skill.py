#!/usr/bin/env python3
"""Validate the poteto-prompting universal Agent Skill package.

Enforces Lauren Tan (@poteto)'s own engineering discipline:
- Valid SKILL.md frontmatter (name + description)
- Anti-bloat budget on SKILL.md (lines <= 220, bytes <= 12000)
- Zero broken relative markdown links across SKILL.md and references/
- Complete expected reference set
- Snapshot date presence in references/sources.md
"""

from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKILL_DIR = ROOT / "skills" / "poteto-prompting"
SKILL_MD = SKILL_DIR / "SKILL.md"
REFS_DIR = SKILL_DIR / "references"

MAX_SKILL_LINES = 220
MAX_SKILL_BYTES = 12_000

EXPECTED_REFS = [
    "prompt-cookbook.md",
    "principles.md",
    "vocabulary-and-reframe.md",
    "verification-and-auditing.md",
    "autonomy-and-management.md",
    "pitfalls.md",
    "sources.md",
]

LINK_RE = re.compile(r"\[[^\]]+\]\(([^)]+)\)")


def check_frontmatter(text: str, errors: list[str]) -> None:
    if not text.startswith("---\n"):
        errors.append("SKILL.md is missing YAML frontmatter opening '---'")
        return
    end = text.find("\n---\n", 4)
    if end == -1:
        errors.append("SKILL.md is missing YAML frontmatter closing '---'")
        return
    fm = text[4:end]
    if not re.search(r"^name:\s*poteto-prompting\s*$", fm, re.MULTILINE):
        errors.append("SKILL.md frontmatter must declare 'name: poteto-prompting'")
    if not re.search(r"^description:\s*", fm, re.MULTILINE):
        errors.append("SKILL.md frontmatter must declare 'description'")


def check_links(md_path: Path, errors: list[str]) -> int:
    text = md_path.read_text(encoding="utf-8")
    checked = 0
    for match in LINK_RE.finditer(text):
        target = match.group(1).strip()
        if target.startswith(("http://", "https://", "mailto:", "#")):
            continue
        rel_path = target.split("#", 1)[0]
        if not rel_path:
            continue
        resolved = (md_path.parent / rel_path).resolve()
        checked += 1
        if not resolved.exists():
            errors.append(f"Broken relative link in {md_path.relative_to(ROOT)}: {target}")
    return checked


def main() -> int:
    errors: list[str] = []

    if not SKILL_MD.exists():
        print(f"FAIL: Missing {SKILL_MD.relative_to(ROOT)}")
        return 1

    skill_bytes = SKILL_MD.read_bytes()
    skill_text = skill_bytes.decode("utf-8")
    skill_lines = skill_text.splitlines()

    check_frontmatter(skill_text, errors)

    if len(skill_lines) > MAX_SKILL_LINES:
        errors.append(
            f"SKILL.md exceeds line budget: {len(skill_lines)} > {MAX_SKILL_LINES}"
        )
    if len(skill_bytes) > MAX_SKILL_BYTES:
        errors.append(
            f"SKILL.md exceeds byte budget: {len(skill_bytes)} > {MAX_SKILL_BYTES}"
        )

    for ref_name in EXPECTED_REFS:
        ref_path = REFS_DIR / ref_name
        if not ref_path.exists():
            errors.append(f"Missing required reference file: {ref_path.relative_to(ROOT)}")
        elif ref_path.stat().st_size == 0:
            errors.append(f"Empty reference file: {ref_path.relative_to(ROOT)}")

    total_links = check_links(SKILL_MD, errors)
    for ref_path in sorted(REFS_DIR.glob("*.md")):
        total_links += check_links(ref_path, errors)

    sources_path = REFS_DIR / "sources.md"
    if sources_path.exists():
        sources_text = sources_path.read_text(encoding="utf-8")
        if not re.search(r"Snapshot Date\*\*:\s*`\d{4}-\d{2}-\d{2}`", sources_text):
            errors.append("references/sources.md must include '- **Snapshot Date**: `YYYY-MM-DD`'")

    if errors:
        print("VALIDATION FAILED:")
        for err in errors:
            print(f"  - {err}")
        return 1

    ref_total_bytes = sum(p.stat().st_size for p in REFS_DIR.glob("*.md"))
    print("VALIDATION PASSED")
    print(f"  SKILL.md: {len(skill_lines)} lines / {len(skill_bytes):,} bytes (budget: <= {MAX_SKILL_LINES} lines, <= {MAX_SKILL_BYTES:,} bytes)")
    print(f"  References: {len(list(REFS_DIR.glob('*.md')))} files / {ref_total_bytes:,} bytes total")
    print(f"  Relative links verified: {total_links}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
