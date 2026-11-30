#!/usr/bin/env python3
"""One entry point for the whole repository. There is no make on this machine.

    python build.py            check, then build everything
    python build.py --check    validate only
    python build.py --quick    build without the HTML page

Order matters: validate before building, because a build from invalid
sources produces a document that looks finished and is not.
"""
import os
import subprocess
import sys

ROOT = os.path.dirname(os.path.abspath(__file__))
for _stream in (sys.stdout, sys.stderr):
    try:
        _stream.reconfigure(encoding="utf-8", errors="replace")
    except (AttributeError, ValueError):
        pass
PY = [sys.executable, "-I"]

STEPS = [
    ("sprawdzenie",      ["tools/check.py"]),
    ("otwarte pytania",  ["tools/questions.py"]),
    ("bibliografia",     ["tools/refs.py", "--render"]),
    ("ryciny",           ["analysis/make_figures.py"]),
    ("manuskrypt",       ["tools/assemble.py"]),
    # Last, because it reads the assembled state and the revision history:
    # the brief is how this project is described to anyone outside it, and
    # every briefing written by hand instead asserted something the records
    # had already withdrawn.
    ("brief",            ["tools/compile.py"]),
]


def run(label, args):
    print("\n=== %s ===" % label)
    sys.stdout.flush()
    r = subprocess.run(PY + [os.path.join(ROOT, args[0])] + args[1:], cwd=ROOT)
    return r.returncode


def main():
    only_check = "--check" in sys.argv
    # --check verifies everything, including that the committed build is
    # current. A normal run validates the sources, builds, and so has
    # nothing stale left to find.
    steps = STEPS[:1] if only_check else (
        [("sprawdzenie źródeł", ["tools/check.py", "--sources-only"])] + STEPS[1:])
    if "--quick" in sys.argv:
        steps = [(l, a + ["--no-html"] if a[0].endswith("assemble.py") else a)
                 for l, a in steps]
    failed = []
    for label, args in steps:
        if run(label, args) != 0:
            failed.append(label)
            if args[0].endswith("check.py"):
                print("\nSprawdzenie się nie powiodło; nie buduję. Najpierw napraw źródła.")
                return 1
    print()
    if failed:
        print("Nie powiodło się: %s" % ", ".join(failed))
        return 1
    print("Gotowe." if only_check else "Gotowe. Wynik w build/.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
