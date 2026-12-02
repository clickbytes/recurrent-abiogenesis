"""List simulation model READMEs in the checkout or across fetched origin branches."""

import argparse
from pathlib import Path, PurePosixPath
import subprocess


ROOT = Path(__file__).resolve().parents[1]


def git(*args):
    return subprocess.check_output(["git", *args], cwd=ROOT, encoding="utf-8")


def published_models():
    refs = git("for-each-ref", "--format=%(refname:lstrip=3)%09%(objectname)%09%(symref)",
               "refs/remotes/origin/")
    for line in refs.splitlines():
        branch, commit, symbolic_target = line.split("\t")
        if symbolic_target:
            continue
        files = git("ls-tree", "-r", "-z", "--name-only", commit, "--", "simulations")
        for name in files.split("\0"):
            path = PurePosixPath(name)
            if len(path.parts) == 3 and path.name == "README.md":
                yield branch, commit, name


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--branches", action="store_true", help="read fetched remote branches of origin")
    if parser.parse_args().branches:
        rows = list(published_models())
        if rows:
            print("branch\tcommit\tmodel instructions")
            for row in rows:
                print(*row, sep="\t")
        else:
            print("No models found on fetched origin branches. Run git fetch origin to refresh.")
    else:
        models = sorted(p for p in (ROOT / "simulations").glob("*/README.md") if p.is_file())
        if models:
            for path in models:
                print(path.relative_to(ROOT).as_posix())
        else:
            print("No models in this checkout. Use --branches to list published models.")


if __name__ == "__main__":
    main()
