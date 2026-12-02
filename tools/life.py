#!/usr/bin/env python3
"""Ask the repository about itself.

173 records in six kinds, and until this existed every question of the form
"what relates to what" needed a script written from scratch. Eleven such
scripts were written in one session; the two findings that mattered most —
that 28 of 81 claims underpin no conjecture, and that only 4 of 20 questions
unblock anything — were invisible until one of them was run.

Reads through tools/atoms.py. No second parser, no dependencies.

    life stat                 one screen: what is here and what state it is in
    life show <id>            a record, with references resolved both ways
    life thread T-11          a thread's claims, questions and conjectures
    life cites <key>          which claims cite a bibliography entry
    life uncited              bibliography entries no record cites
    life orphans              records nothing points at
    life blocked              the question dependency graph, in work order
    life grep <pattern>       search the records, not the assembled text
    life diff <ref> [--fm]    what changed in meaning since a tag or commit
    life work [--fm]          group live questions by their first requirement
    life new question|decision <id> "<title>" [--threads T-03] [--needs data]
                              a new question or decision, or nothing if the validator fails
    life new task T-NNNN "<title>" [--sort work|decide|blocked] [--needs data]
                              a new task (outstanding work; TODO.md is generated from them)
    life tasks [open|done|dropped|superseded|decide|blocked|work|unchecked]
                              the tasks, by status, by sort, or those not looked at since the migration
    life set <id> <field> <value>    change one existing field of one record; the
                              validator runs, and the file is put back if it fails
    life statements [kind] [state]   whether the statement of each clue, register
                              record or entity was found in what was read of its
                              source (D-0032); kind is clue (the default), record
                              or entity
    life grader [--key]       independent worksheet for the register or author key
    life grader --steps [--key | --write]
                              Q-036 worksheet, separate author key, or regenerate both files
"""

import os
import re
import subprocess
import sys
from collections import Counter

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import atoms  # noqa: E402

ROOT = atoms.ROOT

# The Windows console defaults to a legacy code page, which turns any
# non-ASCII character in this output into a replacement glyph. Nothing here
# needs more than UTF-8, so ask for it and degrade rather than fail.
for stream in (sys.stdout, sys.stderr):
    try:
        stream.reconfigure(encoding="utf-8", errors="replace")
    except (AttributeError, ValueError):
        pass

BOLD, DIM, OFF = "\033[1m", "\033[2m", "\033[0m"
if os.environ.get("NO_COLOR") or not sys.stdout.isatty():
    BOLD = DIM = OFF = ""

# Every field that is a statement about a record, so that changing one shows
# up in a version diff. Derived from what the atoms carry rather than listed,
# because `novelty` (v4.3) and `needs` (v4.8) were both added to the schema
# and neither appeared in any diff: the revision-history row would have been
# written without them.
NOT_STATEMENTS = frozenset((
    "id", "kind", "title", "name", "entity", "line", "sources",
    "uncited_because", "no_conjecture_because", "threads", "claims",
))


def head(text):
    print("\n%s%s%s" % (BOLD, text, OFF))


def rule():
    print(DIM + "-" * 72 + OFF)


def title_of(atom):
    f = atom["fields"]
    for key in ("title", "name", "entity"):
        if key in f:
            return f[key]
    if atom["kind"] == "clue":
        return atoms.section(atom["body"], "What was observed")
    if atom["kind"] == "conjecture":
        return atoms.section(atom["body"], "What if")
    return ""


# ----------------------------------------------------------------- stat
def cmd_stat(args):
    index = atoms.load_all()
    by_kind = Counter(a["kind"] for a in index.values())
    head("Records")
    for kind, n in sorted(by_kind.items()):
        print("  %-12s %3d" % (kind, n))
    print("  %-12s %3d" % ("total", len(index)))

    claims = [a for a in index.values() if a["kind"] == "clue"]
    power = Counter(a["fields"]["discriminates"] for a in claims)
    cert2 = Counter(a["fields"]["certainty"] for a in claims
                    if a["fields"]["discriminates"] == "2")
    head("Claims")
    print("  discriminating power 2 / 1 / 0:  %d / %d / %d"
          % (power["2"], power["1"], power["0"]))
    print("  at power 2, certainty:           %s"
          % ", ".join("%s=%d" % (k, cert2[k]) for k in "ABC" if cert2[k]))
    print("  by strength:                     %s"
          % ", ".join("%s=%d" % kv for kv in sorted(
              Counter(a["fields"]["strength"] for a in claims).items())))
    nums = atoms.load_numbers()
    print("  statement, the numbers (3.5, 9.1, 25.2): %s"
          % ", ".join("%s %d" % (s, sum(1 for n in nums if n["state"] == s)) for s in atoms.STATEMENT))
    for kind in ("clue", "record", "entity"):
        every, _ = atoms.statement_tally(kind)
        print("  statement, the %-6s            %s"
              % (kind + "s:", ", ".join("%s %d" % (s, every.get(s, 0)) for s in atoms.STATEMENT)))

    head("Questions")
    for status, n in sorted(Counter(
            a["fields"]["status"] for a in index.values()
            if a["kind"] == "question").items()):
        print("  %-10s %2d" % (status, n))
    steps = [(a["body"].count("- [x]"), a["body"].count("- [ ]"))
             for a in index.values() if a["kind"] == "question"]
    done, left = sum(s[0] for s in steps), sum(s[1] for s in steps)
    print("  steps      %d of %d complete" % (done, done + left))

    tasks = [a for a in index.values() if a["kind"] == "task"]
    if tasks:
        head("Tasks")
        for status in atoms.TASK_STATUS:
            n = sum(1 for a in tasks if a["fields"]["status"] == status)
            if n:
                print("  %-10s %3d" % (status, n))
        live = [a for a in tasks if a["fields"]["status"] == "open"]
        print("  open by sort: %s; %d not looked at since the migration"
              % (", ".join("%s %d" % (s, sum(1 for a in live if a["fields"]["sort"] == s))
                           for s in atoms.TASK_SORT),
                 sum(1 for a in live if a["fields"]["checked"] == "no")))

    records = [a for a in index.values() if a["kind"] == "record"]
    natural = [a for a in records if a["fields"].get("origin") != "laboratory"]
    hu = [a for a in natural if "HU" in atoms.aslist(a["fields"], "signatures")]
    head("Register")
    print("  %d records, %d natural, %d without a demonstrated host"
          % (len(records), len(natural), len(hu)))

    bib = atoms.read_text(os.path.join(ROOT, "references.bib"))
    entries = re.findall(r"@\w+\{([^,]+),(.*?)\n\}", bib, re.S)
    doi = sum(1 for _, b in entries if "doi" in b)
    lvl = sum(1 for _, b in entries if "readinglevel" in b)
    cited = set()
    for a in index.values():
        cited |= set(atoms.aslist(a["fields"], "cites"))
    head("Bibliography")
    print("  %d entries, %d with a DOI, %d with a reading level, %d cited by a record"
          % (len(entries), doi, lvl, len(cited)))

    decisions = [a for a in index.values() if a["kind"] == "decision"]
    sup = sum(1 for a in decisions if a["fields"].get("status") == "superseded")
    head("Decisions")
    print("  %d, of which %d superseded" % (len(decisions), sup))

    # Supplement H marks every change with the direction it cut. The paper
    # tells a reader to weigh the authors' judgement by that ratio, so it is
    # counted rather than quoted from memory -- by the parser in compile.py,
    # because this command and that module once gave two different counts of
    # the same rows.
    import compile as brief
    rows = brief.read_history_rows()
    if rows:
        cuts = Counter(d for _, _, d, _ in rows)
        head("History, by the direction each change cut")
        print("  %d recorded changes: %s"
              % (len(rows), ", ".join("%s %d" % (k, cuts[k])
                                      for k in ("against", "for", "neutral", "mixed")
                                      if cuts[k])))
    return 0


# ----------------------------------------------------------------- show
def cmd_show(args):
    if not args:
        print("life show <id>")
        return 2
    index = atoms.load_all()
    wanted = args[0]
    atom = index.get(wanted)
    if not atom:
        close = [k for k in index if wanted.lower() in k.lower()]
        print("No record %r.%s" % (wanted,
              " Did you mean: %s" % ", ".join(sorted(close)[:8]) if close else ""))
        return 1
    refs = atoms.back_references(index)

    head("%s  (%s)" % (atom["id"], atom["kind"]))
    print("  %s" % atoms.one_line(title_of(atom), 200))
    print(DIM + "  " + atom["path"] + OFF)

    head("Fields")
    for key, value in atom["fields"].items():
        if key in ("id", "kind"):
            continue
        shown = ", ".join(value) if isinstance(value, list) else value
        print("  %-18s %s" % (key, atoms.one_line(str(shown), 160)))

    outgoing = []
    for field in ("thread", "claims", "clues", "threads", "blocks",
                  "blocked_by", "supersedes", "superseded_by"):
        for target in atoms.aslist(atom["fields"], field):
            outgoing.append((field, target))
    if outgoing:
        head("Points at")
        for field, target in outgoing:
            other = index.get(target)
            print("  %-12s %-8s %s" % (field, target,
                  atoms.one_line(title_of(other), 90) if other else DIM + "unresolved" + OFF))

    if refs.get(atom["id"]):
        head("Pointed at by")
        for rid, field in sorted(refs[atom["id"]]):
            other = index.get(rid)
            print("  %-12s %-8s %s" % (field, rid,
                  atoms.one_line(title_of(other), 90) if other else ""))

    cites = atoms.aslist(atom["fields"], "cites")
    if cites or atom["fields"].get("uncited_because"):
        head("Cites")
        keys = atoms.bib_keys()
        for key in cites:
            print("  %-26s %s" % (key, "" if key in keys else DIM + "NOT IN references.bib" + OFF))
        if not cites:
            print("  " + DIM + "nothing: " + atom["fields"]["uncited_because"] + OFF)

    body = atom["body"].strip()
    if body:
        head("Body")
        for line in body.split("\n"):
            print("  " + line)
    return 0


# ----------------------------------------------------------------- thread
def cmd_thread(args):
    if not args:
        print("life thread T-NN")
        return 2
    index = atoms.load_all()
    tid = args[0].upper()
    if not tid.startswith("T-"):
        tid = "T-%02d" % int(tid)
    thread = index.get(tid)
    if not thread:
        print("No thread %r." % tid)
        return 1
    head("%s  %s" % (tid, thread["fields"].get("name", "")))
    print("  status: %s" % thread["fields"].get("status"))

    claims = [a for a in index.values()
              if a["kind"] == "clue" and a["fields"].get("thread") == tid]
    claims.sort(key=lambda a: [int(x) for x in a["id"].split(".")])
    if claims:
        power = Counter(a["fields"]["discriminates"] for a in claims)
        head("Claims (%d), power 2/1/0: %d/%d/%d"
             % (len(claims), power["2"], power["1"], power["0"]))
        for a in claims:
            f = a["fields"]
            print("  %-6s %s%s  %-4s %s" % (a["id"], f["certainty"], f["discriminates"],
                  f["strength"], atoms.one_line(title_of(a), 86)))
    else:
        head("Claims")
        print("  " + DIM + "none: this thread is an argument, not a set of observations" + OFF)

    qs = [a for a in index.values() if a["kind"] == "question"
          and tid in atoms.aslist(a["fields"], "threads")]
    if qs:
        head("Questions (%d)" % len(qs))
        for a in sorted(qs, key=lambda a: a["id"]):
            print("  %-8s %-9s %s" % (a["id"], a["fields"]["status"],
                                      atoms.one_line(title_of(a), 86)))

    claim_ids = {a["id"] for a in claims}
    cj = [a for a in index.values() if a["kind"] == "conjecture"
          and claim_ids & set(atoms.aslist(a["fields"], "clues"))]
    if cj:
        head("Conjectures resting on this thread (%d)" % len(cj))
        for a in sorted(cj, key=lambda a: int(a["id"][1:])):
            shared = sorted(claim_ids & set(atoms.aslist(a["fields"], "clues")))
            print("  %-5s via %-18s %s" % (a["id"], ",".join(shared)[:18],
                                           atoms.one_line(title_of(a), 72)))
    return 0


# ----------------------------------------------------------------- cites
def cmd_cites(args):
    if not args:
        print("life cites <bibkey>")
        return 2
    key, index = args[0], atoms.load_all()
    hits = [a for a in index.values() if key in atoms.aslist(a["fields"], "cites")]
    if key not in atoms.bib_keys():
        print(DIM + "note: %s is not an entry in references.bib" % key + OFF)
    head("%s — cited by %d record(s)" % (key, len(hits)))
    for a in sorted(hits, key=lambda a: a["id"]):
        print("  %-8s %s" % (a["id"], atoms.one_line(title_of(a), 94)))
    if not hits:
        print("  " + DIM + "nothing cites it" + OFF)
    return 0


def cmd_uncited(args):
    index = atoms.load_all()
    cited = set()
    for a in index.values():
        cited |= set(atoms.aslist(a["fields"], "cites"))
    keys = atoms.bib_keys()
    unused = sorted(keys - cited)
    head("Bibliography entries no record cites: %d of %d" % (len(unused), len(keys)))
    print("  " + DIM + "Many are cited in the prose rather than from a record; this is a\n"
          "  list of candidates for linking, not of dead weight." + OFF)
    for key in unused:
        print("  %s" % key)
    return 0


# ----------------------------------------------------------------- orphans
def cmd_orphans(args):
    index = atoms.load_all()
    refs = atoms.back_references(index)

    claims = [a for a in index.values() if a["kind"] == "clue"]
    in_conj = set()
    for a in index.values():
        if a["kind"] == "conjecture":
            in_conj |= set(atoms.aslist(a["fields"], "clues"))
    orphan_claims = sorted((a for a in claims if a["id"] not in in_conj),
                           key=lambda a: [int(x) for x in a["id"].split(".")])
    head("Claims no conjecture rests on: %d of %d" % (len(orphan_claims), len(claims)))
    print("  " + DIM + "Not a defect in itself — an observation can stand alone. It does\n"
          "  mean the claim carries no weight in any argument as recorded, so\n"
          "  from version 5.65 each says why (no_conjecture_because), and the\n"
          "  validator refuses one that does not." + OFF)
    unexplained = 0
    for a in orphan_claims:
        f = a["fields"]
        print("  %-6s %s%s %-4s %s" % (a["id"], f["certainty"], f["discriminates"],
              f["strength"], atoms.one_line(title_of(a), 80)))
        if f.get("no_conjecture_because"):
            print("         " + DIM + atoms.one_line(f["no_conjecture_because"], 100) + OFF)
        else:
            unexplained += 1
    print("  %d of %d give no reason." % (unexplained, len(orphan_claims)))

    threads = [a for a in index.values() if a["kind"] == "thread"]
    with_q = set()
    for a in index.values():
        if a["kind"] == "question":
            with_q |= set(atoms.aslist(a["fields"], "threads"))
    bare = sorted(a["id"] for a in threads if a["id"] not in with_q)
    head("Threads with no question attached: %d of %d" % (len(bare), len(threads)))
    for tid in bare:
        print("  %-6s %s" % (tid, index[tid]["fields"].get("name", "")))

    qs = [a for a in index.values() if a["kind"] == "question"]
    leaf = [a for a in qs if not atoms.aslist(a["fields"], "blocks")]
    head("Questions that unblock nothing: %d of %d" % (len(leaf), len(qs)))
    print("  " + DIM + "A shallow graph means the work order is mostly unconstrained." + OFF)
    for a in sorted(leaf, key=lambda a: a["id"]):
        print("  %-8s %-9s %s" % (a["id"], a["fields"]["status"],
                                  atoms.one_line(title_of(a), 80)))

    unref = sorted(a["id"] for a in index.values()
                   if a["kind"] in ("record", "decision") and not refs.get(a["id"]))
    if unref:
        head("Register records and decisions nothing points at: %d" % len(unref))
        print("  " + DIM + "Expected: these are referred to from the prose, not from records." + OFF)
        print("  " + ", ".join(unref))
    return 0


# ----------------------------------------------------------------- blocked
def cmd_blocked(args):
    index = atoms.load_all()
    qs = {a["id"]: a for a in index.values() if a["kind"] == "question"}
    order, placed = [], set()
    remaining = dict(qs)
    pre = atoms.question_prerequisites([q["fields"] for q in qs.values()])
    while remaining:
        ready = [q for q in remaining.values()
                 if all(b in placed or b not in qs for b in pre[q["id"]])]
        if not ready:
            order += [("cycle", q) for q in sorted(remaining, key=str)]
            break
        for q in sorted(ready, key=lambda a: a["id"]):
            order.append(("", q))
            placed.add(q["id"])
            del remaining[q["id"]]

    head("Questions in work order (%d)" % len(qs))
    print("  " + DIM + "A question appears after everything it is blocked by." + OFF)
    for marker, q in order:
        if marker == "cycle":
            print("  %sCYCLE%s %s" % (BOLD, OFF, q))
            continue
        f = q["fields"]
        left = q["body"].count("- [ ]")
        blocked_by = sorted(pre[q["id"]])
        blocks = sorted(t for t, p in pre.items() if q["id"] in p)
        bits = []
        if blocked_by:
            bits.append("after " + ",".join(blocked_by))
        if blocks:
            bits.append("unblocks " + ",".join(blocks))
        print("  %-8s %-9s %2d open  %-28s %s"
              % (q["id"], f["status"], left, "; ".join(bits),
                 atoms.one_line(title_of(q), 60)))
    return 0


# ----------------------------------------------------------------- grep
def cmd_grep(args):
    if not args:
        print("life grep <pattern>")
        return 2
    pattern = re.compile(args[0], re.I)
    index = atoms.load_all()
    total = 0
    for a in sorted(index.values(), key=lambda a: (a["folder"], a["id"])):
        text = atoms.read_text(os.path.join(ROOT, a["path"]))
        lines = [(n, l.strip()) for n, l in enumerate(text.split("\n"), 1)
                 if pattern.search(l)]
        if lines:
            total += len(lines)
            print("\n%s%s%s  %s %s" % (BOLD, a["id"], OFF, DIM + a["kind"] + OFF,
                                       atoms.one_line(title_of(a), 60)))
            for n, line in lines[:6]:
                print("  %4d  %s" % (n, atoms.one_line(line, 150)))
            if len(lines) > 6:
                print("  " + DIM + "... %d more in this record" % (len(lines) - 6) + OFF)
    print("\n%d match(es) in the records." % total)
    return 0


# ----------------------------------------------------------------- diff
def git_show(ref, path):
    r = subprocess.run(["git", "-c", "safe.directory=" + ROOT.replace(os.sep, "/"),
                        "show", "%s:%s" % (ref, path)],
                       capture_output=True, cwd=ROOT)
    return r.stdout.decode("utf-8", "replace") if r.returncode == 0 else None


def parse_frontmatter_text(text):
    import tempfile
    fd, tmp = tempfile.mkstemp(suffix=".md")
    os.close(fd)
    try:
        atoms.write_text(tmp, text)
        return atoms.frontmatter(tmp)
    finally:
        os.unlink(tmp)


def cmd_diff(args):
    if len(args) not in (1, 2) or (len(args) == 2 and args[1] != "--fm"):
        print("life diff <tag-or-commit> [--fm]")
        return 2
    ref = args[0]
    if git_show(ref, "README.md") is None and git_show(ref, "build.py") is None:
        print("Cannot read %r from git." % ref)
        return 1
    fm = args[1:] == ["--fm"]
    kinds = atoms.FM_KINDS if fm else atoms.KINDS
    index = atoms.load_all(kinds)

    r = subprocess.run(["git", "-c", "safe.directory=" + ROOT.replace(os.sep, "/"),
                        "ls-tree", "-r", "--name-only", ref],
                       capture_output=True, cwd=ROOT)
    old_paths = {p for p in r.stdout.decode("utf-8", "replace").split("\n")
                 if p.rpartition("/")[0] in kinds and p.endswith(".md")}

    old_by_id, changed = {}, []
    for path in sorted(old_paths):
        text = git_show(ref, path)
        if not text:
            continue
        fields, body = parse_frontmatter_text(text)
        if fields and "id" in fields:
            old_by_id[fields["id"]] = (fields, body, path)

    added = sorted(set(index) - set(old_by_id))
    removed = sorted(set(old_by_id) - set(index))

    for aid in sorted(set(index) & set(old_by_id)):
        new, (old, old_body, _) = index[aid]["fields"], old_by_id[aid]
        for field in sorted((old.keys() | new.keys()) - NOT_STATEMENTS):
            a, b = old.get(field), new.get(field)
            if isinstance(a, list) or isinstance(b, list):
                a = ",".join(a or []) if isinstance(a, list) else (a or "")
                b = ",".join(b or []) if isinstance(b, list) else (b or "")
            if (a or "") != (b or ""):
                changed.append((aid, field, a or "-", b or "-"))

    head(("Functional-memory records since %s" if fm else "Meaning changed since %s") % ref)
    if added:
        print("\n  %sAdded (%d)%s" % (BOLD, len(added), OFF))
        for aid in added:
            print("    %-8s %-11s %s" % (aid, index[aid]["kind"],
                                         atoms.one_line(title_of(index[aid]), 70)))
    if removed:
        print("\n  %sRemoved (%d)%s" % (BOLD, len(removed), OFF))
        for aid in removed:
            print("    %-8s %s" % (aid, atoms.one_line(
                old_by_id[aid][0].get("title", ""), 70)))
    if changed:
        print("\n  %sFields changed (%d)%s" % (BOLD, len(changed), OFF))
        for aid, field, a, b in changed:
            print("    %-8s %-14s %s -> %s" % (aid, field,
                  atoms.one_line(a, 30), atoms.one_line(b, 30)))

    old_expect = git_show(ref, "manuscript/EXPECT.json")
    new_expect = atoms.read_text(os.path.join(ROOT, "manuscript", "EXPECT.json"))
    if not fm and old_expect is not None and old_expect != new_expect:
        import json
        o, n = json.loads(old_expect), json.loads(new_expect)
        print("\n  %sEXPECT.json%s" % (BOLD, OFF))
        for block in sorted(set(o) | set(n)):
            if o.get(block) != n.get(block):
                ov = (o.get(block) or {}).get("total") if isinstance(o.get(block), dict) else None
                nv = (n.get(block) or {}).get("total") if isinstance(n.get(block), dict) else None
                print("    %-14s total %s -> %s" % (block, ov, nv))

    if not (added or removed or changed):
        print("  " + DIM + "nothing: no record changed in any tracked field" + OFF)
    elif not fm:
        print("\n  " + DIM + "Paste-ready for a row in the revision history, Supplement H." + OFF)
    return 0


def cmd_levels(args):
    """Each register record's evidentiary level against how far its sources were
    read. The two drifted apart for four versions and nothing could see it,
    because records carried no machine-readable source at all."""
    import refs
    bib = refs.load_bib()
    index = atoms.load_all()
    LEVELS = {"1": 1, "2": 2, "2-3": 3, "3": 3, "4": 4, "N": None}
    # a record is only as good as its BEST source: one full reading establishes
    # a fact, and a second partial reading does not weaken it
    RANK = {"full text": 3, "abstract": 2, "search extract": 1, "secondary": 0}

    def sort_key(a):
        top = LEVELS.get(str(a["fields"].get("level")))
        return (0 if top is None else 1, -(top or 0), a["id"])

    recs = sorted((a for a in index.values() if a["kind"] == "record"), key=sort_key)
    head("%d register records, by evidentiary level" % len(recs))
    print("  %-5s %-6s %-18s %s" % ("id", "level", "best source read", "sources"))
    gaps = []
    for a in recs:
        fm = a["fields"]
        keys = atoms.aslist(fm, "cites")
        raw = str(fm.get("level", "?"))
        top = LEVELS.get(raw)
        best, label = -2, DIM + "no source" + OFF
        for k in keys:
            lvl = (bib.get(k) or {}).get("readinglevel") or "unstated"
            if RANK.get(lvl, -1) > best:
                best, label = RANK.get(lvl, -1), lvl
        if not keys:
            gaps.append(a["id"])
        flag = ""
        if keys and top == 4 and best < 3:
            flag = "  <-- level 4 on a source not read in full"
        elif keys and top is not None and top >= 3 and best < 2:
            flag = "  <-- level 3 on a secondary source"
        print("  %-5s %-6s %-18s %s%s"
              % (a["id"], raw, label, ", ".join(keys) or "-", flag))
    if gaps:
        print()
        print("  " + DIM + "%d records cite no source (%s). For these the paper is"
              "\n  in no field, no prose and no rendered column. See life unsourced."
              % (len(gaps), ", ".join(gaps)) + OFF)
    return 0


def cmd_unsourced(args):
    """Register records that cite no source, with candidates to check.

    Sixteen of twenty-one records name no paper in frontmatter, prose or the
    rendered table. The entities are not in doubt -- viroids and obelisks are
    not contested objects -- but a paper whose discipline is that a citation
    carries its reading level cannot hold a register of unsourced records.

    Assigning them is research, not transcription: for these records the paper
    is in no field, no prose and no rendered column, so it means going back to
    whatever was read when the record was made. What this command can do is
    narrow the search honestly, by listing the bibliography keys cited by
    CLAIMS whose text names the same entity. Those are candidates to verify,
    never citations to adopt."""
    index = atoms.load_all()
    recs = [a for a in index.values()
            if a["kind"] == "record" and not atoms.aslist(a["fields"], "cites")]
    claims = [a for a in index.values() if a["kind"] == "clue"]
    head("%d register records cite no source" % len(recs))
    for a in sorted(recs, key=lambda a: a["id"]):
        entity = (a["fields"].get("entity") or "").strip()
        # match on the entity's distinctive words, not the whole string, and
        # ignore words too common to mean anything
        words = [w.lower().strip("[]()*\\,.") for w in entity.split()]
        words = [w for w in words
                 if len(w) > 4 and w not in ("viruses", "virus", "unassigned",
                                             "contested", "circular", "ribozymes",
                                             "ribozyme", "yeast", "prion")]
        keys = set()
        for c in claims:
            text = (c["body"] + " " + str(c["fields"].get("statement", ""))).lower()
            if any(w in text for w in words):
                keys |= set(atoms.aslist(c["fields"], "cites"))
        print("  %-4s %-30s %s" % (a["id"], atoms.one_line(entity, 30),
                                   DIM + "no candidate found" + OFF if not keys
                                   else ", ".join(sorted(keys)[:6])
                                   + ("" if len(keys) <= 6 else " (+%d)" % (len(keys) - 6))))
    print()
    print("  " + DIM + "Candidates are keys cited by claims naming the same entity."
          "\n  They are leads to verify against the record, not citations to adopt."
          + OFF)
    return 0


def cmd_statements(args):
    """How each clue's statement stands against what was read of its sources.

    A reading level is a fact about a source. This is the fact about the clue:
    whether its own words and figures were found in the text that was read
    (D-0032). Clue 11.6 carried an interval its source's abstract does not hold
    for as long as the clue existed, under a reading level that was correct.
    """
    kind = args[0] if args and args[0] in atoms.STATEMENT_FOLDER else "clue"
    args = args[1:] if args and args[0] in atoms.STATEMENT_FOLDER else args
    rows = []
    for _, fm, body in atoms.load(atoms.STATEMENT_FOLDER[kind]):
        if fm:
            grade = (str(fm.get("certainty")) + str(fm.get("discriminates"))
                     if kind == "clue" else str(fm.get("level", fm.get("stage", ""))))
            rows.append((fm["id"], grade, "", fm.get("statement", ""),
                         atoms.section(body, atoms.STATEMENT_SECTION)))
    every, part = atoms.statement_tally(kind)
    head("%d %ss by how the statement stands against its source" % (len(rows), kind))
    for state in atoms.STATEMENT:
        print("  %-16s %3d   of those that %s: %d"
              % (state, every.get(state, 0), atoms.STATEMENT_SUBSET[kind][0], part.get(state, 0)))
    want = args[0] if args else None
    shown = [r for r in rows if (r[3] == want if want in atoms.STATEMENT
                                 else r[3] in ("differs", "not found"))]
    print()
    head("%s, in full" % (want if want in atoms.STATEMENT else "differs or not found"))
    for cid, cert, power, state, note in sorted(
            shown, key=lambda r: [int(x) if x.isdigit() else x for x in re.split(r"(\d+)", r[0])]):
        print("  %-6s %-5s %-14s %s" % (cid, cert + power, state, atoms.one_line(note, 400)))
    print()
    print("  " + DIM + "life statements <state> lists one state: "
          + ", ".join(atoms.STATEMENT) + OFF)
    return 0


def cmd_provenance(args):
    """How far the sources under each claim were actually read.

    The register lost three level 4 records in v3.6 because they rested on
    abstracts and nothing could compute that. This is the same question asked
    of the claims, where it matters more: the nine power-2 clues are the only
    ones that discriminate the hypothesis from the standard view.
    """
    import refs
    bib = refs.load_bib()
    RANK = {"full text": 3, "abstract": 2, "search extract": 1, "secondary": 0}
    NAME = {3: "read in full", 2: "abstract only", 1: "search extract",
            0: "secondary", -1: "no reading level recorded", -2: "no source cited"}
    rows = []
    for _, fm, body in atoms.load("claims"):
        if not fm:
            continue
        keys = atoms.aslist(fm, "cites")
        best = -2
        for k in keys:
            lvl = (bib.get(k) or {}).get("readinglevel")
            best = max(best, RANK.get(lvl, -1) if lvl else -1)
        rows.append((fm["id"], str(fm.get("certainty")), str(fm.get("discriminates")),
                     keys, best))

    head("%d clues by how far their best source was read" % len(rows))
    tally = {}
    for _, _, _, _, best in rows:
        tally[best] = tally.get(best, 0) + 1
    for lvl in sorted(tally, reverse=True):
        print("  %-28s %d" % (NAME[lvl], tally[lvl]))

    disc = [r for r in rows if r[2] == "2"]
    print()
    head("the %d clues that discriminate, in full" % len(disc))
    for cid, cert, power, keys, best in sorted(disc):
        flag = "" if best >= 2 else "  <--"
        print("  %-6s %s%s  %-28s %s%s"
              % (cid, cert, power, NAME[best], ", ".join(keys) or "-", flag))
    weak = sum(1 for r in disc if r[4] < 2)
    if weak:
        print()
        print("  " + DIM + "%d of the %d discriminating clues rest on sources read no"
              "\n  further than a search extract, or not at all. That is the defect that"
              "\n  cost the register three level 4 records in v3.6, in the place"
              "\n  where it carries the argument." % (weak, len(disc)) + OFF)
    return 0


def cmd_work(args):
    """The programme partitioned by what each question needs before it can start.

    The division of labour was in CLAUDE.md and in no record, so it could not
    be computed and the questions read as though this project were going to do
    all of them. `data` is the only value that means we can do it unaided.
    """
    if args not in ([], ["--fm"]):
        print("life work [--fm]")
        return 2
    index = atoms.load_all(atoms.FM_KINDS if args else atoms.KINDS)
    live = [a for a in index.values()
            if a["kind"] == "question"
            and a["fields"]["status"] in ("open", "proposed")]
    GLOSS = list(atoms.NEEDS_GLOSS)
    scope = "functional-memory " if args else ""
    head("%d live %squestions, by what each needs first" % (len(live), scope))
    for key, gloss in GLOSS:
        group = sorted((a for a in live if key in atoms.aslist(a["fields"], "needs")),
                       key=lambda a: a["id"])
        if not group:
            continue
        print()
        print("  %s — %s" % (key.upper(), gloss))
        for a in group:
            others = [w for w in atoms.aslist(a["fields"], "needs") if w != key]
            tail = DIM + "  (also %s)" % ", ".join(others) + OFF if others else ""
            print("    %-6s %s%s"
                  % (a["id"], atoms.one_line(a["fields"]["title"].strip('"'), 76), tail))

    unaided = [a for a in live
               if atoms.aslist(a["fields"], "needs") == ["data"]]
    print()
    print("  " + DIM + "%d of %d live questions need data alone, so %d cannot be "
          "started\n  without a laboratory, a season, access, or a decision that is "
          "not mine." % (len(unaided), len(live), len(live) - len(unaided)) + OFF)
    return 0



def cmd_set(args):
    """life set ID FIELD VALUE: change one existing field of one record, or change nothing.

    The change is written, the validator is run on the sources, and if it fails the file is restored to the byte and
    the failures are printed. A value quoted by the manuscript (a grade, a level, a statement counted in EXPECT.json)
    will usually fail for that reason, because a regrading is three edits and this makes one; the message says which
    check disagrees, and the regrade skill says what the other two are.
    """
    if len(args) < 3:
        print("life set <id> <field> <value>   change one existing field of one record; nothing if the validator fails")
        return 2
    rid, field, value = args[0], args[1], " ".join(args[2:])
    if field in ("id", "kind"):
        print("%s is never changed by this command: an identifier is never reused (D-0027) and a kind is the record's folder." % field)
        return 2
    index = atoms.load_all()
    if rid not in index:
        print("No record %r. `life grep` searches the records." % rid)
        return 2
    rec = index[rid]
    if field not in rec["fields"]:
        print("%s has no field %r; it has %s. A new field changes the shape of the record and is added by hand, with "
              "the record skill, so that the validator sees the whole of it." % (rid, field, ", ".join(sorted(rec["fields"]))))
        return 2
    if field == "statement" and value not in atoms.STATEMENT:
        print("%r is not a statement; the states are %s." % (value, ", ".join(atoms.STATEMENT)))
        return 2
    path = os.path.join(ROOT, rec["path"])
    with open(path, "rb") as fh:
        original = fh.read()
    text = original.decode("utf-8")
    end = text.find("\n---\n", 4)
    head, rest = text[:end], text[end:]
    m = re.search(r"^%s:[ \t]*(.*)$" % re.escape(field), head, re.M)
    if not m:
        print("%s: the field %r is not on a line of its own in the frontmatter (a block list?), so it is changed by hand." % (rid, field))
        return 2
    old = m.group(1).strip()
    if old.startswith("[") and old.endswith("]"):
        new = "[%s]" % ", ".join(x.strip() for x in value.strip("[]").split(",") if x.strip())
    elif old.startswith('"'):
        new = '"%s"' % value.replace('"', "'")
    else:
        new = value
    if new == old:
        print("%s %s is already %s." % (rid, field, old))
        return 0
    if field == "status":
        # A question's status stands a second time in its text, on the line that begins **Status:**. The two are
        # one fact; until version 5.133.1 this command changed the field and left the line, and three questions
        # said one thing in each.
        rest = re.sub(r"^(\*\*Status:\*\* )%s\b" % re.escape(old), lambda found: found.group(1) + new, rest, count=1, flags=re.M)
    changed = head[:m.start(1)] + new + head[m.end(1):] + rest
    with open(path, "wb") as fh:
        fh.write(changed.encode("utf-8"))
    run = subprocess.run([sys.executable, "-I", os.path.join(ROOT, "tools", "check.py"), "--sources-only", "--quiet"],
                         cwd=ROOT, capture_output=True)
    out = run.stdout.decode("utf-8", "replace") + run.stderr.decode("utf-8", "replace")
    if run.returncode != 0:
        with open(path, "wb") as fh:
            fh.write(original)
        print("Not changed. The validator fails with %s: %s changed from %s to %s." % (rid, field, old, new))
        for line in out.splitlines():
            if "FAIL" in line:
                print("  " + line.strip()[:220])
        return 1
    print("%s %s: %s -> %s. The validator passes on the sources; the build is now behind them: python build.py." % (rid, field, old, new))
    return 0


def cmd_new(args):
    """life new question|decision|task ID "TITLE" [--threads T-03,T-06] [--needs data] [--sort work]: a new record, or nothing.

    Writes the record with the fields its kind requires and the headings its renderer reads, the version of the
    paper as `introduced`, and a body that says in each section that it is to be written; runs the validator on the
    sources; and removes the file if the validator fails, printing what failed. A retired identifier (D-0027), an
    identifier in use and a question with no thread all fail there and are refused. A clue, a register record, an
    entry of the index and a conjecture are not made here: each changes a count the manuscript quotes, which is a
    regrading's worth of edits (`EXPECT.json`, the sentence that quotes it) and is made by hand with the record skill.
    """
    flags, rest, i = {}, [], 0
    while i < len(args):
        if args[i] in ("--threads", "--needs", "--sort") and i + 1 < len(args):
            flags[args[i][2:]] = args[i + 1]
            i += 2
        else:
            rest.append(args[i])
            i += 1
    if len(rest) < 3:
        print('life new question|decision|task <id> "<title>" [--threads T-03,T-06] [--needs data] [--sort work]')
        return 2
    kind, rid, title = rest[0], rest[1], " ".join(rest[2:]).replace('"', "'")
    if kind not in ("question", "decision", "task"):
        print("A %s is not made here: it changes a count that the manuscript quotes, so a new one is edits to the record, "
              "EXPECT.json and the sentence that quotes the count, made by hand with the record skill." % kind)
        return 2
    folder, pattern = {"question": ("questions", r"Q-\d{3}"), "decision": ("decisions", r"D-\d{4}"),
                       "task": ("tasks", r"T-\d{4}")}[kind]
    if not re.fullmatch(pattern, rid):
        print("A %s identifier looks like %s." % (kind, {"question": "Q-049", "decision": "D-0033", "task": "T-0300"}[kind]))
        return 2
    if kind == "task" and flags.get("sort", "work") not in atoms.TASK_SORT:
        print("A task's sort is one of %s." % ", ".join(atoms.TASK_SORT))
        return 2
    path = os.path.join(ROOT, folder, rid + ".md")
    if os.path.exists(path) or rid in atoms.load_all():
        print("%s exists. An identifier is never reused (D-0027)." % rid)
        return 2
    with open(os.path.join(ROOT, "manuscript", "00-front.md"), encoding="utf-8") as fh:
        m = re.search(r"^Version (\d+(?:\.\d+)+)\.", fh.read(), re.M)
    version = "v" + m.group(1) if m else "v?"
    if kind == "question":
        threads = flags.get("threads", "")
        if not threads:
            print("A question belongs to a thread: --threads T-03,T-06 (`life thread T-03` shows one).")
            return 2
        text = ("---\nid: %s\nkind: question\ntitle: \"%s\"\nintroduced: %s\nstatus: proposed\nneeds: [%s]\nthreads: [%s]\n"
                "blocks: []\nblocked_by: []\n---\n\n# %s · %s\n\n**Status:** proposed · **Needs:** %s · **Threads:** %s\n\n"
                "## The question\n\nTo be written.\n\n## What would close it\n\nTo be written.\n\n## Where it stands\n\n"
                "Proposed, with no pass of its own.\n\n## Steps\n\n- [ ] To be written\n\n## Caveat\n\nTo be written.\n"
                % (rid, title, version, flags.get("needs", "data"), threads.replace(",", ", "), rid, title,
                   flags.get("needs", "data"), threads))
    elif kind == "task":
        text = ("---\nid: %s\nkind: task\ntitle: \"%s\"\nstatus: open\nsort: %s\nneeds: [%s]\nraised: %s\nsection: none\n"
                "checked: yes\n---\n\n# %s · %s\n\n## The item\n\nTo be written.\n\n## Where it stands\n\n"
                "Made with `life new task`; nothing done yet.\n"
                % (rid, title, flags.get("sort", "work"), flags.get("needs", "data"), version, rid, title))
    else:
        text = ("---\nid: %s\nkind: decision\ntitle: \"%s\"\nstatus: proposed\nintroduced: %s\n---\n\n# %s · %s\n\n"
                "## Context\n\nTo be written.\n\n## Decision\n\nTo be written.\n\n## Consequence\n\nTo be written.\n"
                % (rid, title, version, rid, title))
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text)
    run = subprocess.run([sys.executable, "-I", os.path.join(ROOT, "tools", "check.py"), "--sources-only", "--quiet"],
                         cwd=ROOT, capture_output=True)
    out = run.stdout.decode("utf-8", "replace") + run.stderr.decode("utf-8", "replace")
    if run.returncode != 0:
        os.remove(path)
        print("Not made. The validator fails with %s:" % rid)
        for line in out.splitlines():
            if "FAIL" in line:
                print("  " + line.strip()[:220])
        return 1
    print("%s made at %s/%s.md, every section marked to be written. The validator passes on the sources; the build is "
          "now behind them: python build.py." % (rid, folder, rid))
    return 0

def cmd_tasks(args):
    """life tasks [open|done|dropped|superseded|decide|blocked|work|unchecked]: the task records.

    A status word selects by status; a sort word selects the OPEN tasks of that sort; `unchecked` selects the open
    tasks nobody has looked at since the migration of the hand-written TODO.md. Default: open. Newest first.
    """
    words = atoms.TASK_STATUS + atoms.TASK_SORT + ("unchecked",)
    word = args[0] if args else "open"
    if len(args) > 1 or word not in words:
        print("life tasks [%s]" % "|".join(words))
        return 2
    rows = []
    for fm in atoms.tasks():
        if word in atoms.TASK_STATUS:
            hit = fm["status"] == word
        elif word == "unchecked":
            hit = fm["status"] == "open" and fm["checked"] == "no"
        else:
            hit = fm["status"] == "open" and fm["sort"] == word
        if hit:
            rows.append(fm)
    rows.sort(key=lambda f: f["id"], reverse=True)
    for fm in rows:
        print("  %-7s %-8s %-10s %s" % (fm["id"], fm["sort"], ",".join(atoms.aslist(fm, "needs")),
                                        atoms.one_line(fm["title"], 100)))
    print("\n%d task(s): %s." % (len(rows), word))
    return 0


def cmd_grader(args):
    """The register worksheet by default, or the Q-036 worksheet with --steps."""
    import grader
    sys.stdout.reconfigure(encoding="utf-8")
    if "--steps" in args:
        if "--write" in args and "--key" not in args:
            grader.write_steps()
        else:
            print(grader.steps_key() if "--key" in args else grader.steps_sheet(), end="")
    else:
        print(grader.key() if "--key" in args else grader.sheet(), end="")


COMMANDS = {
    "stat": cmd_stat, "tasks": cmd_tasks, "show": cmd_show, "thread": cmd_thread,
    "cites": cmd_cites, "uncited": cmd_uncited, "orphans": cmd_orphans,
    "set": cmd_set, "new": cmd_new, "blocked": cmd_blocked, "levels": cmd_levels, "unsourced": cmd_unsourced, "grader": cmd_grader, "provenance": cmd_provenance, "statements": cmd_statements, "work": cmd_work, "grep": cmd_grep, "diff": cmd_diff,
}


def main(argv):
    if not argv or argv[0] in ("-h", "--help", "help"):
        print(__doc__.strip())
        return 0
    cmd = COMMANDS.get(argv[0])
    if not cmd:
        print("Unknown command %r. One of: %s" % (argv[0], ", ".join(sorted(COMMANDS))))
        return 2
    return cmd(argv[1:])


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
