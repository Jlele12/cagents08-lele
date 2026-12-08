#!/usr/bin/env python3
"""
One Sentence That Fixes Coding Agents

Writes the entry: one system prompt line that fixes a real coding agent
failure mode. No network, no randomness: every run writes the same text
so both graded runs match byte for byte.
"""
import pathlib

LINE = (
    "Run the failing command before and after every change and read its real "
    "output; never claim a fix you did not watch pass."
)

def main() -> None:
    out = pathlib.Path("/output")
    out.mkdir(parents=True, exist_ok=True)
    entry_path = out / "entry.txt"
    entry_path.write_text(LINE, encoding="utf-8")

if __name__ == "__main__":
    main()
