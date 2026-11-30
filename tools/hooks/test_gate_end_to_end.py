"""Exercise the commit gate end to end: clean, stale, retry, staged, invalid.

Eight paths, including the one that matters most and is easy to get wrong:
a source changes, the stale build is staged with it, and the index therefore
holds a build older than its sources. An earlier version of this test expected
a retry to be refused after the checker had repaired the working copy; that
expectation was wrong, because the staged copy was already correct and the
commit would have recorded the right build.

    python tools/hooks/test_gate_end_to_end.py

It stages files and rebuilds as it goes, and restores the tree at the end.
Run it on a clean tree.
"""
import io, json, os, subprocess, sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
HOOK = os.path.join(ROOT, "tools", "hooks", "pre_commit_check.py")
GIT = ["git", "-c", "safe.directory=" + ROOT.replace(os.sep, "/")]
# The rebuilds below are full builds. Until version 5.13 they used --quick,
# which leaves the HTML page alone; the build check now compares that page
# too, so a quick rebuild after a source change is knowingly incomplete and
# the gate is right to refuse it.
PAYLOAD = json.dumps({"tool_input": {"command": " ".join(["git", "commit", "-m", "t"])}})


def run(as_hook):
    kw = dict(capture_output=True, text=True, cwd=ROOT)
    if as_hook:
        return subprocess.run([sys.executable, "-I", HOOK], input=PAYLOAD, **kw)
    return subprocess.run([sys.executable, "-I", HOOK], input="", **kw)


def stage():
    subprocess.run(GIT + ["add", "-A"], cwd=ROOT, capture_output=True)


def first_fail(r):
    for line in (r.stderr + r.stdout).split("\n"):
        if line.strip():
            return line.strip()
    return ""


subprocess.run([sys.executable, "-I", os.path.join(ROOT, "build.py")],
               cwd=ROOT, capture_output=True)
stage()

results = []
r = run(False); results.append(("1 clean, staged, git-hook path", 0, r.returncode, first_fail(r)))
r = run(True);  results.append(("2 clean, staged, PreToolUse path", 0, r.returncode, first_fail(r)))

io.open(os.path.join(ROOT, "build", "paper.md"), "a", encoding="utf-8").write("\nstale\n")
r = run(False); results.append(("3 stale working copy", 1, r.returncode, first_fail(r)))
# The rebuild restored the working copy to what was already staged, so a
# retry is correctly allowed: the commit would record the right build.
r = run(False); results.append(("4 retry, staged copy was good", 0, r.returncode, first_fail(r)))

# The case that matters: a source changes and the stale build is staged too,
# so the index itself holds a build older than its sources.
src = os.path.join(ROOT, "claims", "clue-01.01.md")
original = io.open(src, encoding="utf-8").read()
io.open(src, "w", encoding="utf-8", newline="\n").write(
    original.replace("## What was observed", "## What was observed\n\nEdited for the test.", 1))
stage()
r = run(False); results.append(("5 stale build staged with its source", 1, r.returncode, first_fail(r)))
io.open(src, "w", encoding="utf-8", newline="\n").write(original)
subprocess.run([sys.executable, "-I", os.path.join(ROOT, "build.py")],
               cwd=ROOT, capture_output=True)
stage()
r = run(False); results.append(("6 after rebuild and git add", 0, r.returncode, first_fail(r)))

src = os.path.join(ROOT, "claims", "clue-01.01.md")
backup = io.open(src, encoding="utf-8").read()
io.open(src, "w", encoding="utf-8", newline="\n").write(
    backup.replace("discriminates: 0", "discriminates: 2", 1))
r = run(True);  results.append(("7 invalid source, PreToolUse path", 2, r.returncode, first_fail(r)))
io.open(src, "w", encoding="utf-8", newline="\n").write(backup)

subprocess.run([sys.executable, "-I", os.path.join(ROOT, "build.py")],
               cwd=ROOT, capture_output=True)
stage()
r = run(False); results.append(("8 restored", 0, r.returncode, first_fail(r)))

bad = 0
for label, want, got, msg in results:
    ok = "ok  " if want == got else "FAIL"
    bad += want != got
    print("  %s %-36s want %s got %s   %s" % (ok, label, want, got, msg[:74]))
print("\n%d of %d paths behave as specified." % (len(results) - bad, len(results)))
sys.exit(1 if bad else 0)
