#!/usr/bin/env python3
from pathlib import Path
import re, subprocess

def replace_marker(file_path: Path, marker: str, new_body: str) -> None:
    if not file_path.exists():
        return
    text = file_path.read_text()
    pattern = re.compile(rf"(<!-- AUTO:{marker} -->\n).*?(<!-- /AUTO:{marker} -->)", re.DOTALL)
    updated, count = pattern.subn(rf"\1{new_body}\n\2", text, count=1)
    if count == 1 and updated != text:
        file_path.write_text(updated)

files = sorted(subprocess.check_output(["git", "ls-files"], text=True).splitlines())
lines = ["kanata-homerow/"]
dirs_seen = set()
for f in files:
    parts = f.split("/")
    for i in range(1, len(parts)):
        d = "/".join(parts[:i])
        if d not in dirs_seen:
            dirs_seen.add(d)
            lines.append("│   " * (i - 1) + f"├── {parts[i-1]}/")
    lines.append("│   " * (len(parts) - 1) + f"└── {parts[-1]}")

block = "```text\n" + "\n".join(lines) + "\n```"
replace_marker(Path("README.md"), "TREE", block)
replace_marker(Path("AGENTS.md"), "TREE", block)
