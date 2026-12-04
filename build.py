#!/usr/bin/env python3
"""One entry point for the whole repository. There is no make on this machine.

    python build.py            check, then build everything
    python build.py --check    validate only
    python build.py --quick    build without the HTML pages (not tracked, so
                               `--check` is unaffected); no PDF is printed
    python build.py --test     run every test suite, each as its own process;
                               stops at the first failure and exits with its code
    python build.py --pdf      build, then print build/paper.pdf and
                               build/companion.pdf with a browser already
                               installed (tools/pdf.py); the PDFs are not
                               tracked and not checked

Order matters: validate before building, because a build from invalid
sources produces a document that looks finished and is not.
"""
import os
import subprocess
import sys

ROOT = os.path.dirname(os.path.abspath(__file__))
PY = [sys.executable, "-I"]

STEPS = [
    ("validate",         ["tools/check.py"]),
    ("open questions",   ["tools/questions.py"]),
    ("evidence gaps",    ["tools/gaps.py"]),
    ("bibliography",     ["tools/refs.py", "--render"]),
    ("figures",          ["analysis/make_figures.py"]),
    ("manuscript",       ["tools/assemble.py"]),
    # TODO.md is generated from the task records (tasks/), like OPEN_QUESTIONS.md from the questions.
    ("task list",        ["tools/tasks.py"]),
    # Last, because it reads the assembled state and the revision history:
    # the brief is how this project is described to anyone outside it, and
    # every briefing written by hand instead asserted something the records
    # had already withdrawn.
    ("brief",            ["tools/compile.py"]),
    # The README is generated from a template and the same records.
    ("readme",           ["tools/readme.py"]),
]


def run(label, args):
    print("\n=== %s ===" % label)
    r = subprocess.run(PY + [os.path.join(ROOT, args[0])] + args[1:], cwd=ROOT)
    return r.returncode


# Every suite, in the order they are run. Each is its own process, its output
# passed through; only the exit code is read.
SUITES = [
    ("check",     ["tools/test_check.py"]),
    ("generators", ["tools/test_generators.py"]),
    ("gate",      ["tools/hooks/test_gate_end_to_end.py"]),
    ("assemble",  ["tools/test_assemble.py"]),
    ("life set",  ["tools/test_life_set.py"]),
    ("grader",    ["tools/test_grader.py"]),
    ("release",   ["tools/release.py", "--self-test"]),
    ("readme",    ["tools/readme.py", "--self-test"]),
    ("tasks",     ["tools/tasks.py", "--self-test"]),
    ("tldr",      ["tools/tldr.py", "--self-test"]),
    ("site",      ["tools/site.py", "--self-test"]),
    ("init",      ["init.py", "--self-test"]),
    ("cohort recovery", ["analysis/test_obelisk_cohort_recover.py"]),
    # A pool that gives way to the person at the machine, and two broken ones that must be caught.
    ("polite",    ["analysis/polite.py", "--self-test"]),
    ("gate, the question it asks", ["tools/hooks/test_pre_commit_check.py"]),
    ("task migration", ["tools/migrate_todo.py", "--verify"]),
    ("deposit",   ["tools/deposit.py", "--self-test"]),
    # What the clickbytes index reads from this repository: every clue and conjecture once, as recorded.
    ("findings",  ["tools/findings.py", "--self-test"]),
    ("simulations", ["simulations/lib/test_core.py"]),
]


def self_tested(folder):
    """The scripts of a folder that carry a self-test, by name, from their own text."""
    found = []
    for name in sorted(os.listdir(os.path.join(ROOT, folder))):
        if not name.endswith(".py") or name.startswith("test_"):
            continue
        with open(os.path.join(ROOT, folder, name), encoding="utf-8") as fh:
            if "--self-test" in fh.read():
                found.append("%s/%s" % (folder, name))
    return found


def all_suites():
    """SUITES, and the self-test of every analysis script that has one.

    Until 3 December 2026 the list above was the whole of it, and thirty-five scripts of
    analysis/ carried a self-test nothing ran (T-0357). They are found by their text and not
    listed, so one written tomorrow is run. A tool is listed by hand, and one that carries a
    self-test and is not in the list stops the run: its test would otherwise pass unrun.
    """
    listed = set(args[0] for _, args in SUITES)
    unlisted = [p for p in self_tested("tools") if p not in listed]
    if unlisted:
        raise SystemExit("build.py: a self-test nothing runs: %s. Add it to SUITES."
                         % ", ".join(unlisted))
    more = [("analysis: " + os.path.basename(p)[:-3], [p, "--self-test"])
            for p in self_tested("analysis") if p not in listed]
    return SUITES + more


def run_tests():
    passed = []
    for name, args in all_suites():
        code = run("test: " + name, args)
        if code != 0:
            print("\nSuite failed: %s (exit %d)" % (name, code))
            return code
        passed.append(name)
    print()
    for name in passed:
        print("%s passed" % name)
    return 0


def main():
    if "--test" in sys.argv:
        return run_tests()
    only_check = "--check" in sys.argv
    # --check verifies everything, including that the committed build is
    # current. A normal run validates the sources, builds, and so has
    # nothing stale left to find.
    steps = STEPS[:1] if only_check else (
        [("validate sources", ["tools/check.py", "--sources-only"])] + STEPS[1:])
    if "--quick" in sys.argv:
        steps = [(l, a + ["--no-html"] if a[0].endswith("assemble.py") else a)
                 for l, a in steps]
    failed = []
    for label, args in steps:
        if run(label, args) != 0:
            failed.append(label)
            if label.startswith("validate"):
                print("\nValidation failed; not building. Fix the sources first.")
                return 1
    # Printed only from a build that succeeded, and never from --quick, which
    # leaves the page the PDF is printed from stale.
    if "--pdf" in sys.argv and not only_check:
        if failed or "--quick" in sys.argv:
            print("\nNot printing a PDF: %s." % (
                "the build failed" if failed else "--quick leaves the HTML page stale"))
            failed.append("pdf")
        elif run("pdf", ["tools/pdf.py"]) != 0:
            failed.append("pdf")
    print()
    if failed:
        print("Failed: %s" % ", ".join(failed))
        return 1
    print("Done." if only_check else "Done. Output in build/.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
