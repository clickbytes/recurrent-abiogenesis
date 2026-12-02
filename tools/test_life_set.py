#!/usr/bin/env python3
"""`life set` and `life new` seen to refuse, to change, and to put a file back or take it away.

A command that edits records is a check on nothing until it has been seen to leave a record alone when it must. Each case
touches a real record and restores it to the byte, whatever happens. Run after touching tools/life.py:

    python tools/test_life_set.py
"""
import os
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PY = sys.executable
LIFE = os.path.join(ROOT, "tools", "life.py")
failures = []


def run(*args):
    p = subprocess.run([PY, "-I", LIFE, "set"] + list(args), cwd=ROOT, capture_output=True)
    return p.returncode, p.stdout.decode("utf-8", "replace") + p.stderr.decode("utf-8", "replace")


def read(rel):
    with open(os.path.join(ROOT, rel), "rb") as fh:
        return fh.read()


def expect(name, ok, detail=""):
    print("%-4s %s%s" % ("ok" if ok else "FAIL", name, "" if ok else "  " + detail))
    if not ok:
        failures.append(name)


def case(rel, fn):
    before = read(rel)
    try:
        fn(before)
    finally:
        with open(os.path.join(ROOT, rel), "wb") as fh:
            fh.write(before)


# refusals that touch nothing
code, out = run("Q-047", "id", "Q-999")
expect("an identifier is never changed", code == 2 and "never reused" in out, out)
code, out = run("Q-999", "status", "open")
expect("a record that does not exist is refused", code == 2 and "No record" in out, out)
code, out = run("Q-047", "colour", "blue")
expect("a field the record does not have is refused", code == 2 and "has no field" in out, out)
code, out = run("clue-1.1".replace("clue-", ""), "statement", "surely")
expect("a statement outside the five words is refused", code == 2 and "not a statement" in out, out)

# a change the validator accepts, and the file after it
def accepted(before):
    code, out = run("Q-047", "status", "open")
    after = read("questions/Q-047.md")
    expect("a valid change is made and reported", code == 0 and b"status: open" in after and b"status: proposed" not in after, out)
    expect("and the status line in the question's text follows the field", b"**Status:** open" in after and b"**Status:** proposed" not in after, out)
    code, out = run("Q-047", "status", "open")
    expect("the same change again says it is already so", code == 0 and "already" in out, out)

case("questions/Q-047.md", accepted)


# a change the validator rejects: the file must come back as it was
def rejected(before):
    code, out = run("9.2", "statement", "found")
    after = read("claims/clue-09.02.md")
    expect("a change the validator rejects returns non-zero", code == 1 and "Not changed" in out, out)
    expect("and leaves the file as it was, to the byte", after == before)
    expect("and says which check disagreed", "statement" in out and "FAIL" in out, out)

case("claims/clue-09.02.md", rejected)

# a regrade is three edits, and one of them is refused for being one
def regrade(before):
    code, out = run("3.3", "certainty", "C")
    after = read("claims/clue-03.03.md")
    expect("one third of a regrading, of a clue the paper counts, is refused and undone", code == 1 and after == before, out)
    expect("and the message names the check that counts it", "grades" in out, out)

case("claims/clue-03.03.md", regrade)

# `life new`: a record that passes is kept, one the validator rejects is removed, and nothing is made that should not be
def run_new(*args):
    p = subprocess.run([PY, "-I", LIFE, "new"] + list(args), cwd=ROOT, capture_output=True)
    return p.returncode, p.stdout.decode("utf-8", "replace") + p.stderr.decode("utf-8", "replace")


made = os.path.join(ROOT, "questions", "Q-900.md")
retired = os.path.join(ROOT, "decisions", "D-0025.md")
try:
    code, out = run_new("question", "Q-900", "A question made by the test", "--threads", "T-03")
    expect("a new question is made when the validator passes", code == 0 and os.path.exists(made), out)
    code, out = run_new("question", "Q-900", "again", "--threads", "T-03")
    expect("an identifier in use is refused", code == 2 and "never reused" in out, out)
    code, out = run_new("question", "Q-901", "no thread")
    expect("a question with no thread is refused",
           code == 2 and "thread" in out and not os.path.exists(os.path.join(ROOT, "questions", "Q-901.md")), out)
    code, out = run_new("clue", "1.1", "x")
    expect("a clue is not made here", code == 2 and "by hand" in out, out)
    code, out = run_new("decision", "D-0025", "A retired identifier")
    expect("a retired identifier is refused by the validator and the file is removed",
           code == 1 and "retired" in out and not os.path.exists(retired), out)
finally:
    for f in (made, retired):
        if os.path.exists(f):
            os.remove(f)

# tasks: made, closed, refused when the status is not one of the four, and put back
task_file = os.path.join(ROOT, "tasks", "T-9000.md")
try:
    code, out = run_new("task", "T-9000", "A task made by the test", "--sort", "decide", "--needs", "author")
    made_text = read("tasks/T-9000.md") if os.path.exists(task_file) else b""
    expect("a new task is made, open and checked, when the validator passes",
           code == 0 and b"status: open" in made_text and b"checked: yes" in made_text and b"sort: decide" in made_text, out)
    code, out = run_new("task", "T-9000", "again")
    expect("a task identifier in use is refused", code == 2 and "never reused" in out, out)
    code, out = run_new("task", "T-90", "a short identifier")
    expect("a task identifier of the wrong shape is refused", code == 2 and "T-0300" in out, out)
    code, out = run_new("task", "T-9001", "an unknown sort", "--sort", "urgent")
    expect("a task of an unknown sort is refused and not made",
           code == 2 and not os.path.exists(os.path.join(ROOT, "tasks", "T-9001.md")), out)
    code, out = run("T-9000", "status", "done")
    expect("a task is closed by setting its status", code == 0 and b"status: done" in read("tasks/T-9000.md"), out)
    before_bad = read("tasks/T-9000.md")
    code, out = run("T-9000", "status", "finished")
    expect("an unknown status is refused by the validator and the file is as it was",
           code == 1 and "Not changed" in out and "tasks" in out and read("tasks/T-9000.md") == before_bad, out)
    code, out = run("T-9000", "checked", "perhaps")
    expect("an unknown value of checked is refused", code == 1 and read("tasks/T-9000.md") == before_bad, out)
    code, out = run("T-9000", "title", "A new title of the task")
    expect("a title is changed", code == 0 and b'title: "A new title of the task"' in read("tasks/T-9000.md"), out)
    p = subprocess.run([PY, "-I", LIFE, "tasks", "done"], cwd=ROOT, capture_output=True)
    expect("`life tasks done` lists it", b"T-9000" in p.stdout and p.returncode == 0, p.stdout.decode("utf-8", "replace"))
finally:
    for f in (task_file, os.path.join(ROOT, "tasks", "T-9001.md")):
        if os.path.exists(f):
            os.remove(f)

print("\n%d failed." % len(failures))
sys.exit(1 if failures else 0)
