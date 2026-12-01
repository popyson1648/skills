"""Append the fetched Gist rules to both root instruction files."""

import argparse
import subprocess
from pathlib import Path


def normalized(content):
    return content.replace(b"\r\n", b"\n").rstrip(b"\n")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("gist_body", type=Path)
    args = parser.parse_args()
    rules = normalized(args.gist_body.read_bytes())
    if not rules.strip():
        parser.error("the Gist body is empty")

    root = Path(subprocess.check_output(
        ["git", "rev-parse", "--show-toplevel"], text=True
    ).rstrip("\n")).resolve()
    if Path.cwd().resolve() != root:
        parser.error("run from the target repository root")

    instruction_files = [root / name for name in ("AGENTS.md", "CLAUDE.md")]
    for path in instruction_files:
        if path.is_symlink() or (path.exists() and not path.is_file()):
            parser.error(f"review the existing {path.name} before editing it")

    for path in instruction_files:
        previous = path.read_bytes() if path.exists() else b""
        if b"\n" + rules + b"\n" in b"\n" + normalized(previous) + b"\n":
            print(f"{path.name}: already contains the Gist rules")
            continue
        newline = b"\r\n" if b"\r\n" in previous else b"\n"
        separator = b""
        if previous and not previous.endswith(newline * 2):
            separator = newline if previous.endswith(newline) else newline * 2
        with path.open("ab") as target:
            target.write(separator + rules.replace(b"\n", newline) + newline)
        print(f"{path.name}: added the Gist rules")


if __name__ == "__main__":
    main()
