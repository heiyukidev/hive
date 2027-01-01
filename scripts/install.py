#!/usr/bin/env python3
"""Link Hive instructions and review skill without replacing existing files."""
import argparse
import os
import sys
from pathlib import Path

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("action", choices=["plan", "install", "remove"], default="plan", nargs="?")
args = parser.parse_args()
root = Path(__file__).resolve().parents[1]
home = Path.home()
links = {
    home / ".codex/AGENTS.md": root / "AGENTS.md",
    home / ".claude/CLAUDE.md": root / "AGENTS.md",
    home / ".agents/skills/hive-review": root / "shared/skills/hive-review",
    home / ".claude/skills/hive-review": root / "shared/skills/hive-review",
}


def managed(target, source):
    return target.is_symlink() and target.readlink() == source


def plan():
    pending = {}
    for target, source in links.items():
        # Resolve only the directory. A link at the destination belongs to its owner.
        if managed(target, source):
            continue
        if target.exists() or target.is_symlink():
            parser.error(f"Existing path left intact: {target}")
        parent = target.parent.resolve()
        ancestor = parent
        while not ancestor.exists():
            if ancestor == ancestor.parent:
                parser.error(f"Cannot access {parent}")
            ancestor = ancestor.parent
        if not ancestor.is_dir() or not os.access(ancestor, os.W_OK | os.X_OK):
            parser.error(f"Cannot install under {ancestor}")
        if not target.parent.exists() and any(
            path.is_symlink() and not path.exists() for path in target.parents
        ):
            parser.error(f"Broken parent link for {target}")
        pending[parent / target.name] = source
    return pending


def install():
    created = []
    try:
        for target, source in plan().items():
            if args.action == "install":
                target.parent.mkdir(parents=True, exist_ok=True)
                if managed(target, source):
                    continue
                target.symlink_to(source)
                created.append((target, source))
            print(f"{target} -> {source}")
    except (OSError, RuntimeError, KeyboardInterrupt):
        for target, source in reversed(created):
            try:
                if managed(target, source):
                    target.unlink()
            except OSError as error:
                print(f"Could not roll back {target}: {error}", file=sys.stderr)
        raise


try:
    if args.action == "remove":
        for target, source in links.items():
            if managed(target, source):
                target.unlink()
                print("Removed", target)
    else:
        install()
except (OSError, RuntimeError) as error:
    parser.error(str(error))
