"""Install the local project scaffold from a checked-out template."""

import argparse
import subprocess
from pathlib import Path


DIRECTORIES = (".project", ".decisions", ".plans", ".template")
EXCLUDED_PATTERNS = (
    *(f"/{name}/" for name in DIRECTORIES),
    "/.githooks/",
    "/AGENTS.md",
    "/CLAUDE.md",
    "/.agents/",
    "/.tmp/",
)
LOCAL_VERIFICATION_DOCS = (
    Path(".project/conventions.md"),
    Path(".project/testing.md"),
    Path(".project/verification.toml"),
)
UPSTREAM_VERIFIER = Path("scripts/verify.py")
LOCAL_VERIFIER = Path(".githooks/precommit")


def git(*args):
    return subprocess.check_output(["git", *args], text=True).rstrip("\n")


def check_file(path):
    if path.is_symlink() or (path.exists() and not path.is_file()):
        raise ValueError(f"review the existing path before editing it: {path}")


def check_directory(path):
    if path.is_symlink() or (path.exists() and not path.is_dir()):
        raise ValueError(f"review the existing path before using it: {path}")


def template_files(template):
    files = {}
    for name in DIRECTORIES:
        source = template / name
        if not source.is_dir() or source.is_symlink():
            raise ValueError(f"template directory unavailable: {source}")
        for path in sorted(source.rglob("*")):
            if path.is_symlink() or not (path.is_dir() or path.is_file()):
                raise ValueError(f"unsupported template entry: {path}")
            if path.is_file():
                relative = path.relative_to(template)
                content = path.read_bytes()
                if relative in LOCAL_VERIFICATION_DOCS:
                    content = content.replace(
                        UPSTREAM_VERIFIER.as_posix().encode("ascii"),
                        LOCAL_VERIFIER.as_posix().encode("ascii"),
                    )
                files[relative] = content

    verifier = (template / UPSTREAM_VERIFIER).read_bytes()
    compile(verifier, LOCAL_VERIFIER.as_posix(), "exec")
    files[LOCAL_VERIFIER] = verifier
    return files


def add_excludes(path):
    path.parent.mkdir(parents=True, exist_ok=True)
    previous = path.read_bytes() if path.exists() else b""
    patterns = {line.rstrip(b" ") for line in previous.splitlines()}
    requested = (pattern.encode("ascii") for pattern in EXCLUDED_PATTERNS)
    missing = [pattern for pattern in requested if pattern not in patterns]
    if not missing:
        return
    with path.open("ab") as file:
        if previous and not previous.endswith(b"\n"):
            file.write(b"\n")
        file.write(b"\n".join(missing) + b"\n")
    print(f"updated {path}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("template", type=Path, help="root of the checked-out template")
    args = parser.parse_args()
    root = Path(git("rev-parse", "--show-toplevel")).resolve()
    if Path.cwd().resolve() != root:
        parser.error("run from the target repository root")

    try:
        files = template_files(args.template.resolve())
        excludes = Path(git("rev-parse", "--path-format=absolute", "--git-path", "info/exclude"))
        check_file(excludes)
        directories = {Path(name) for name in (*DIRECTORIES, ".tmp")}
        for path in files:
            directories.update(parent for parent in path.parents if parent != Path("."))
        directories = sorted(directories, key=lambda path: (len(path.parts), path))
        for path in directories:
            check_directory(path)
        for path in files:
            check_file(path)

        add_excludes(excludes)
        for path in directories:
            path.mkdir(exist_ok=True)
        for path, content in files.items():
            try:
                with path.open("xb") as file:
                    file.write(content)
            except FileExistsError:
                if path != LOCAL_VERIFIER:
                    continue
                if path.read_bytes() != content:
                    print(f"kept {path}; review its existing verifier before registration")
                    continue
            else:
                print(f"created {path}")
            if path == LOCAL_VERIFIER:
                path.chmod(path.stat().st_mode | 0o111)
    except (OSError, SyntaxError, ValueError) as error:
        parser.error(str(error))


if __name__ == "__main__":
    main()
