#!/usr/bin/env python3
"""Link Hive instructions and review skill without replacing existing files."""
import argparse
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
pending = []
for target, source in links.items():
    ours = target.is_symlink() and target.readlink() == source
    if args.action == "remove":
        if ours:
            target.unlink()
            print("Removed", target)
        continue
    if ours:
        continue
    if target.exists() or target.is_symlink():
        parser.error(f"Existing path left intact: {target}")
    pending.append((target, source))

for target, source in pending:
    if args.action == "install":
        target.parent.mkdir(parents=True, exist_ok=True)
        target.symlink_to(source)
    print(f"{target} -> {source}")
