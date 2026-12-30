#!/usr/bin/env python3
from pathlib import Path
import subprocess

out = Path("docs/context-dump.md")
out.parent.mkdir(parents=True, exist_ok=True)
files = sorted(subprocess.check_output(["git", "ls-files"], text=True).splitlines())

buf = [
    "# Repository Context Dump\n\n> Auto-generated on commit.\n\n",
    "## Repository Tree\n```text\n" + "\n".join(files) + "\n```\n\n",
]
for f in files:
    if f in ("flake.lock", "docs/context-dump.md"):
        continue
    p = Path(f)
    if p.is_file():
        ext = p.suffix.lstrip(".") or "text"
        buf.append(f"## `{f}`\n```{ext}\n{p.read_text()}\n```\n\n")

out.write_text("".join(buf))
