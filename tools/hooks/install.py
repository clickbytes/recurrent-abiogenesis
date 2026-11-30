#!/usr/bin/env python3
"""Install the commit gate as a git pre-commit hook, or report whether it is installed.

git does not version .git/hooks, so every clone needs this once:

    python tools/hooks/install.py            install (refuses to overwrite a different hook)
    python tools/hooks/install.py --status   say whether it is installed, change nothing

Without it the gate runs only inside Claude Code, and a commit made from a
plain terminal is not checked.
"""
import io
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
SRC = os.path.join(ROOT, "tools", "hooks", "pre-commit")
DST = os.path.join(ROOT, ".git", "hooks", "pre-commit")


def read(path):
    with io.open(path, "rb") as fh:
        return fh.read().replace(b"\r\n", b"\n")


def main(argv):
    installed = os.path.exists(DST) and read(DST) == read(SRC)
    if "--status" in argv:
        print("installed" if installed else
              ("a different pre-commit hook is present" if os.path.exists(DST) else "not installed"))
        return 0 if installed else 1
    if installed:
        print("already installed")
        return 0
    if os.path.exists(DST):
        print("refusing: .git/hooks/pre-commit exists and is not this hook")
        return 1
    if not os.path.isdir(os.path.dirname(DST)):
        print("refusing: this is not the main checkout of a git repository")
        return 1
    with io.open(DST, "wb") as fh:
        fh.write(read(SRC))
    try:
        os.chmod(DST, 0o755)
    except OSError:
        pass
    print("installed .git/hooks/pre-commit")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
