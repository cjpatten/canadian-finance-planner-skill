#!/usr/bin/env python3
"""Build financial-planner.skill: a ZIP whose root is the skill folder.

Layout inside the archive:
    financial-planner/SKILL.md
    financial-planner/references/*.md
    financial-planner/scripts/plan_checks.py   (standard-library calculator for the working checks)

This is the layout the Claude apps expect for an uploaded skill ("a ZIP file containing your
skill folder") and it unzips directly into ~/.claude/skills/financial-planner/ for Claude Code.
Only SKILL.md, references/*.md and scripts/*.py are packaged: no demo, tests, tools or audit
output.
The build is deterministic (fixed timestamps, sorted entries) so two builds are identical.
"""

from __future__ import annotations

import os
import sys
import zipfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
NAME = "financial-planner"
FIXED = (2026, 12, 3, 0, 0, 0)


def package_files():
    files = ["SKILL.md"]
    ref = os.path.join(ROOT, "references")
    files += sorted("references/" + f for f in os.listdir(ref) if f.endswith(".md"))
    scr = os.path.join(ROOT, "scripts")
    files += sorted("scripts/" + f for f in os.listdir(scr) if f.endswith(".py"))
    return files


def build(out=None):
    out = out or os.path.join(ROOT, NAME + ".skill")
    tmp = out + ".tmp"
    with zipfile.ZipFile(tmp, "w", zipfile.ZIP_DEFLATED) as z:
        for d in (f"{NAME}/", f"{NAME}/references/", f"{NAME}/scripts/"):
            zi = zipfile.ZipInfo(d, FIXED)
            zi.external_attr = 0o40755 << 16
            z.writestr(zi, b"")
        for rel in package_files():
            with open(os.path.join(ROOT, rel), "rb") as fh:
                data = fh.read()
            zi = zipfile.ZipInfo(f"{NAME}/{rel}", FIXED)
            zi.compress_type = zipfile.ZIP_DEFLATED
            zi.external_attr = (0o100755 if rel.startswith("scripts/") else 0o100644) << 16
            z.writestr(zi, data)
    os.replace(tmp, out)
    return out


if __name__ == "__main__":
    path = build(sys.argv[1] if len(sys.argv) > 1 else None)
    print("Built", path, "with", len(package_files()), "files")
