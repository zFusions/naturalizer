#!/usr/bin/env python3
"""Install the runtime files of the Multilingual Humanizer skill.

Copies only what an agent needs at run time (SKILL.md, LICENSE, references/,
and the runtime helper scripts) into <target>/multilingual-humanizer/.
Research documents, the benchmark corpus and results stay in the repository.

Usage:
  python scripts/install.py                      # -> ~/.claude/skills (personal, Claude Code)
  python scripts/install.py --target .claude/skills   # project-level skills folder
  python scripts/install.py --target ~/.agents/skills # other Agent Skills clients
  python scripts/install.py --dry-run

Refuses to overwrite an existing folder unless --force is given; with --force
the previous copy is moved to <name>.bak-<timestamp> first (nothing is deleted).
Part of the Multilingual Humanizer skill (AzurHOSTS). MIT licence.
"""

from __future__ import annotations

import argparse
import shutil
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
NAME = "multilingual-humanizer"
RUNTIME = ["SKILL.md", "LICENSE", "references", "scripts/protect.py", "scripts/analyze.py", "scripts/validate.py", "scripts/data"]


def copy_runtime(dest: Path) -> list[str]:
    copied = []
    for rel in RUNTIME:
        src = ROOT / rel
        dst = dest / rel
        dst.parent.mkdir(parents=True, exist_ok=True)
        if src.is_dir():
            shutil.copytree(src, dst, ignore=shutil.ignore_patterns("__pycache__", "*.pyc"))
        else:
            shutil.copy2(src, dst)
        copied.append(rel)
    return copied


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--target", default=str(Path.home() / ".claude" / "skills"))
    ap.add_argument("--force", action="store_true")
    ap.add_argument("--dry-run", action="store_true")
    args = ap.parse_args(argv)
    dest = Path(args.target).expanduser().resolve() / NAME
    if dest == ROOT:
        print("Target is the repository itself; nothing to do.")
        return 0
    print(f"Installing {NAME} -> {dest}")
    if args.dry_run:
        for rel in RUNTIME:
            print("  would copy", rel)
        return 0
    if dest.exists():
        if not args.force:
            print(f"{dest} already exists. Re-run with --force to replace it (the old copy is kept as a backup).")
            return 1
        backup = dest.with_name(f"{NAME}.bak-{time.strftime('%Y%m%d-%H%M%S')}")
        dest.rename(backup)
        print(f"  previous copy moved to {backup}")
    for rel in copy_runtime(dest):
        print("  copied", rel)
    print("Done. Restart your agent or start a new session so it discovers the skill.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
