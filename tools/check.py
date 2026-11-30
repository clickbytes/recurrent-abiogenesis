#!/usr/bin/env python3
"""Validate the repository. The manuscript is tested like code.

Checks, in order of how much trouble each has already caused:

  1  every atom has a well-formed frontmatter with the fields its kind needs
  2  the grade distribution computed from the claim atoms matches what the
     manuscript asserts in prose
  3  every cross-reference resolves: thread, question, decision, claim
  4  no decision is active at the same time as one it supersedes
  5  question status matches its steps: open and proposed carry unfinished
     work, closed carries none, and answered means the question as posed is
     settled while a residual task remains
  6  every claim names at least one source
  7  every path cited in the manuscript exists
  8  the committed build is what the sources produce now

Exit status is non-zero if any check fails, so this can gate a commit.

Usage:
    python tools/check.py            # all checks
    python tools/check.py --quiet    # failures only
"""

import io
import os
import re
import sys
from collections import Counter

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
QUIET = "--quiet" in sys.argv

REQUIRED = {
    "clue": ["id", "kind", "thread", "certainty", "discriminates", "strength", "status"],
    "thread": ["id", "kind", "name", "line", "status"],
    "decision": ["id", "kind", "title", "status", "introduced"],
    "question": ["id", "kind", "title", "status", "threads"],
    "evidence": ["id", "kind", "citation", "reading"],
}
GRADE_CLAIM = {"2": 9, "1": 43, "0": 29}
CERTAINTY_AT_2 = {"A": 7, "B": 1, "C": 1}

failures = []
notes = []


def fail(check, message):
    failures.append((check, message))


def ok(check, message):
    if not QUIET:
        notes.append((check, message))


def frontmatter(path):
    text = io.open(path, encoding="utf-8").read()
    if not text.startswith("---\n"):
        return None, text
    end = text.find("\n---\n", 4)
    if end < 0:
        return None, text
    fields = {}
    for line in text[4:end].split("\n"):
        m = re.match(r"^([a-z_]+):\s*(.*)$", line)
        if m:
            fields[m.group(1)] = m.group(2).strip().strip('"')
    return fields, text[end + 5:]


def atoms(folder):
    d = os.path.join(ROOT, folder)
    if not os.path.isdir(d):
        return []
    out = []
    for name in sorted(os.listdir(d)):
        if name.endswith(".md"):
            path = os.path.join(d, name)
            fm, body = frontmatter(path)
            out.append((folder + "/" + name, fm, body))
    return out


def listfield(fm, key):
    raw = fm.get(key, "")
    return [x.strip() for x in raw.strip("[]").split(",") if x.strip()]


def main():
    claims = atoms("claims")
    threads = atoms("threads")
    decisions = atoms("decisions")
    questions = atoms("questions")
    evidence = atoms("evidence")

    # 1 — frontmatter
    bad = 0
    for group in (claims, threads, decisions, questions, evidence):
        for path, fm, _ in group:
            if fm is None:
                fail("frontmatter", "%s has no frontmatter" % path)
                bad += 1
                continue
            kind = fm.get("kind")
            for field in REQUIRED.get(kind, []):
                if field not in fm:
                    fail("frontmatter", "%s (%s) lacks %s" % (path, kind, field))
                    bad += 1
    if not bad:
        ok("frontmatter", "%d atoms, all with the fields their kind requires"
           % sum(len(g) for g in (claims, threads, decisions, questions, evidence)))

    # 2 — grades against the manuscript
    power = Counter()
    cert_at_2 = Counter()
    for path, fm, _ in claims:
        if not fm:
            continue
        power[fm["discriminates"]] += 1
        if fm["discriminates"] == "2":
            cert_at_2[fm["certainty"]] += 1
    if dict(power) != {k: v for k, v in GRADE_CLAIM.items()}:
        fail("grades", "distribution from atoms is %s, expected %s"
             % (dict(power), GRADE_CLAIM))
    elif dict(cert_at_2) != CERTAINTY_AT_2:
        fail("grades", "certainty at power 2 is %s, expected %s"
             % (dict(cert_at_2), CERTAINTY_AT_2))
    else:
        ok("grades", "%d claims: %s at power 2, %s at 1, %s at 0; the nine are %s"
           % (len(claims), power["2"], power["1"], power["0"],
              ", ".join("%s=%d" % (k, cert_at_2[k]) for k in "ABC")))

    man = ""
    for folder in ("manuscript",):
        d = os.path.join(ROOT, folder)
        if os.path.isdir(d):
            for base, _, files in os.walk(d):
                for f in sorted(files):
                    if f.endswith(".md"):
                        man += io.open(os.path.join(base, f), encoding="utf-8").read()

    if man:
        for stated, expect in (("9 of them, 1 for 43", "9/43"),
                               ("29 of 81", "29 of 81")):
            if stated not in man:
                fail("prose", "the manuscript no longer states %r; a count changed "
                              "without the prose following" % expect)
        if not [f for f in failures if f[0] == "prose"]:
            ok("prose", "the counts asserted in prose match the atoms")

    # 3 — references resolve
    thread_ids = {fm["id"] for _, fm, _ in threads if fm}
    question_ids = {fm["id"] for _, fm, _ in questions if fm}
    decision_ids = {fm["id"] for _, fm, _ in decisions if fm}
    claim_ids = {fm["id"] for _, fm, _ in claims if fm}
    dangling = 0
    for path, fm, _ in claims:
        if fm and fm["thread"] not in thread_ids:
            fail("refs", "%s points at unknown thread %s" % (path, fm["thread"]))
            dangling += 1
    for path, fm, body in questions:
        if not fm:
            continue
        for t in listfield(fm, "threads"):
            if t not in thread_ids:
                fail("refs", "%s points at unknown thread %s" % (path, t))
                dangling += 1
        for key in ("blocks", "blocked_by"):
            for q in listfield(fm, key):
                if q not in question_ids:
                    fail("refs", "%s %s points at unknown question %s" % (path, key, q))
                    dangling += 1
    for path, fm, _ in threads:
        if not fm:
            continue
        for c in listfield(fm, "claims"):
            if c.strip('"') not in claim_ids:
                fail("refs", "%s lists unknown claim %s" % (path, c))
                dangling += 1
    for path, fm, _ in decisions:
        if not fm:
            continue
        for d in listfield(fm, "supersedes"):
            if d not in decision_ids:
                fail("refs", "%s supersedes unknown decision %s" % (path, d))
                dangling += 1
    if not dangling:
        ok("refs", "every thread, question, claim and decision reference resolves")

    # 4 — superseded decisions are not still accepted
    by_id = {fm["id"]: fm for _, fm, _ in decisions if fm}
    clash = 0
    for path, fm, _ in decisions:
        if not fm:
            continue
        for d in listfield(fm, "supersedes"):
            other = by_id.get(d)
            if other and other.get("status") == "accepted" and fm.get("status") == "accepted":
                fail("decisions", "%s and %s are both accepted, but one supersedes "
                                  "the other" % (fm["id"], d))
                clash += 1
    if not clash:
        ok("decisions", "%d decisions, none active alongside one it supersedes"
           % len(decisions))

    # 5 — question steps match status
    mismatch = 0
    for path, fm, body in questions:
        if not fm:
            continue
        open_steps = body.count("- [ ]")
        status = fm["status"]
        if status not in ("open", "proposed", "answered", "closed"):
            fail("questions", "%s has unknown status %r" % (path, status))
            mismatch += 1
        if status in ("open", "proposed") and open_steps == 0:
            fail("questions", "%s is %s but every step is checked; it is answered "
                              "or closed" % (path, status))
            mismatch += 1
        if status == "closed" and open_steps > 0:
            fail("questions", "%s is closed but has %d unchecked steps; a question "
                              "with residual work is answered, not closed"
                 % (path, open_steps))
            mismatch += 1
    if not mismatch:
        ok("questions", "%d questions, each with steps consistent with its status"
           % len(questions))

    # 6 — claims cite something
    unsourced = [p for p, fm, body in claims
                 if fm and "sources:" not in io.open(os.path.join(ROOT, p),
                                                     encoding="utf-8").read()]
    if unsourced:
        fail("sources", "%d claims name no source: %s"
             % (len(unsourced), ", ".join(unsourced[:4])))
    else:
        ok("sources", "every claim names at least one source")

    # 7 — paths cited in the manuscript exist
    missing = sorted({m for m in re.findall(r"`((?:analysis|figures|sources|tools|claims|threads|decisions|questions)/[\w./-]+)`", man)
                      if not os.path.exists(os.path.join(ROOT, m))})
    if missing:
        fail("paths", "cited but absent: %s" % ", ".join(missing))
    else:
        ok("paths", "every repository path cited in the manuscript exists")

    # 8 — the committed build matches what the sources would produce now
    import subprocess
    built = os.path.join(ROOT, "build", "paper.md")
    if os.path.exists(built):
        before = io.open(built, encoding="utf-8").read()
        r = subprocess.run([sys.executable, "-I", os.path.join(ROOT, "tools", "assemble.py"),
                            "--no-html"], capture_output=True, text=True, cwd=ROOT)
        after = io.open(built, encoding="utf-8").read()
        if r.returncode != 0:
            fail("build", "assemble.py exited %d" % r.returncode)
        elif before != after:
            fail("build", "build/paper.md was stale; it has been rebuilt — commit it")
        else:
            ok("build", "build/paper.md matches what the sources produce now")

    width = max([len(c) for c, _ in notes + failures] + [6])
    for check, message in notes:
        print("  ok    %-*s  %s" % (width, check, message))
    for check, message in failures:
        print("  FAIL  %-*s  %s" % (width, check, message))
    print()
    if failures:
        print("%d check(s) failed." % len(failures))
        return 1
    print("All checks passed.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
