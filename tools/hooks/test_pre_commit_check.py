#!/usr/bin/env python3
"""Cases for the commit detection in pre_commit_check.

The cases live in a file rather than on a command line because a command
that merely mentions a commit must not be treated as one, and a test
written inline would be such a command.

    python tools/hooks/test_pre_commit_check.py
"""

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import pre_commit_check as hook  # noqa: E402

GIT = "git"
COMMIT = "commit"

CASES = [
    ("%s %s -m x" % (GIT, COMMIT), True),
    ("%s -c safe.directory=D:/Git/life %s -q -F -" % (GIT, COMMIT), True),
    ("cd /d/Git/life && %s %s -m x" % (GIT, COMMIT), True),
    ("%s %s --dry-run" % (GIT, COMMIT), False),
    ("%s status" % GIT, False),
    ("%s add -A" % GIT, False),
    ("%s log --oneline -3" % GIT, False),
    ("echo 'please %s %s now' | cat" % (GIT, COMMIT), False),
    ("grep -n '%s %s' README.md" % (GIT, COMMIT), False),
    ("python -I tools/check.py && echo done", False),
    ("%s tag -a v1 -m x && %s push origin master" % (GIT, GIT), False),
]


def main():
    wrong = [(c, want, hook.is_commit(c)) for c, want in CASES
             if hook.is_commit(c) != want]
    for command, want, got in wrong:
        print("WRONG  %-62r wanted %s, got %s" % (command, want, got))
    print("is_commit: %d of %d correct" % (len(CASES) - len(wrong), len(CASES)))
    return 1 if wrong else 0


if __name__ == "__main__":
    sys.exit(main())
