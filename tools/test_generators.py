#!/usr/bin/env python3
"""Test the generators against the records, cell by cell.

`tools/check.py` verifies that what is committed is what the generators
produce. It cannot tell whether a generator produces the right thing: a
renderer that put every level in the wrong row would do so consistently and
pass. These tests read each rendered table back and compare it with the
fields of the records, by an independent path: the tables are parsed from the
output text, the fields from the files.

    python tools/test_generators.py

The last test breaks a renderer on purpose, in memory, and confirms that the
comparison notices: a test that has not been seen to fail is not a test.

Exit status is non-zero if any comparison fails.
"""

import io
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import atoms  # noqa: E402
import assemble  # noqa: E402
import compile as brief  # noqa: E402
import refs  # noqa: E402

ROOT = atoms.ROOT
problems, passed = [], []


def rows_of(table):
    """Cells of each data row of a Markdown table, header and separator dropped."""
    out = []
    for line in table.split("\n"):
        if line.startswith("|") and not re.match(r"^\|\s*:?-{3}", line):
            out.append([c.strip() for c in line.strip().strip("|").split("|")])
    return out[1:]


def expect(name, condition, detail=""):
    (passed if condition else problems).append("%s%s" % (name, (": " + detail) if detail and not condition else ""))


def records(folder):
    return {fm["id"]: (fm, body) for _, fm, body in atoms.load(folder) if fm}


def test_claims(render=assemble.render_claims):
    claims = records("claims")
    threads = records("threads")
    seen = set()
    for tid in sorted(threads):
        table = render(tid)
        for row in rows_of(table) if table.startswith("|") else []:
            cid = row[0]
            fm = claims.get(cid, ({}, ""))[0]
            seen.add(cid)
            expect("claims table %s: clue %s belongs to the thread" % (tid, cid), fm.get("thread") == tid)
            expect("claims table: grade of %s" % cid,
                   row[4].replace("*", "").strip().startswith(str(fm.get("certainty")) + str(fm.get("discriminates"))),
                   "rendered %r, record %s%s" % (row[4], fm.get("certainty"), fm.get("discriminates")))
            expect("claims table: strength of %s" % cid, row[5] == str(fm.get("strength")),
                   "rendered %r, record %r" % (row[5], fm.get("strength")))
    expect("claims tables: every clue rendered exactly once", seen == set(claims),
           "missing %s" % sorted(set(claims) - seen)[:5])


def test_register():
    recs = records("register")
    # the table is the first block; what a record says beyond its first
    # paragraph is set out after it and may hold tables of its own
    rendered = assemble.render_register()
    rows = rows_of(rendered.split("\n\n")[0])
    expect("register table: one row per record", sorted(r[0] for r in rows) == sorted(recs))
    expect("register table: every row has the six cells of its header",
           all(len(r) == 6 for r in rows),
           "rows of %s cells" % sorted({len(r) for r in rows}))
    for rid, (fm, body) in recs.items():
        for name in ("Level", "Kill criterion"):
            blocks = assemble.paragraphs(assemble.raw_section(body, name))
            for block in blocks[1:]:
                expect("register: what %s says under %s beyond its first paragraph is rendered"
                       % (rid, name), block in rendered, block[:50])
    for r in rows:
        fm, body = recs.get(r[0], ({}, ""))
        expect("register table: level of %s" % r[0],
               atoms.section(body, "Level")[:12] in r[4] or r[4][:12] in atoms.section(body, "Level"),
               "rendered %r" % r[4][:40])


def test_conjectures():
    recs = records("conjectures")
    rows = rows_of(assemble.render_conjectures())
    expect("conjectures table: one row per record", sorted(r[0] for r in rows) == sorted(recs))


def test_entities():
    ents = records("entities")
    rows = rows_of(assemble.render_entities())
    expect("entities table: one row per entry", sorted(r[0] for r in rows) == sorted(ents))
    for r in rows:
        fm = ents.get(r[0], ({}, ""))[0]
        expect("entities table: step of %s" % r[0], r[4] == fm.get("stage"),
               "rendered %r, record %r" % (r[4], fm.get("stage")))
        expect("entities table: role of %s" % r[0], r[3] == fm.get("role"))
        expect("entities table: aliases of %s" % r[0], r[2] == ", ".join(atoms.aslist(fm, "aliases")))


def test_novelty():
    recs = records("register")
    rows = rows_of(assemble.render_novelty())
    total = [r for r in rows if not r[0]]
    expect("novelty table: total equals the number of records",
           total and total[0][1].strip("*") == str(len(recs)))
    counted = sum(int(r[1].strip("*")) for r in rows if r[0])
    expect("novelty table: rows add up to the total", counted == len(recs), "rows give %d" % counted)


def test_provenance():
    claims = records("claims")
    rows = rows_of(assemble.render_provenance())
    expect("provenance table: counts add up to the clues",
           sum(int(r[1]) for r in rows) == len(claims))
    disc = sum(1 for fm, _ in claims.values() if str(fm.get("discriminates")) == "2")
    expect("provenance table: discriminating column adds up", sum(int(r[2]) for r in rows) == disc)
    # independent recount of the top row
    bib = refs.load_bib()
    full = sum(1 for fm, _ in claims.values()
               if any((bib.get(k) or {}).get("readinglevel") == "full text"
                      for k in atoms.aslist(fm, "cites")))
    expect("provenance table: 'read in full' recounted", int(rows[0][1]) == full,
           "rendered %s, recount %d" % (rows[0][1], full))


def test_physical():
    qs = records("questions")
    live = {q for q, (fm, _) in qs.items() if fm["status"] in ("open", "proposed")}
    rows = rows_of(assemble.render_physical().split("\n\n")[0])
    for r in rows:
        qid = re.search(r"Q-\d{3}", r[1]).group(0)
        needs = atoms.aslist(qs[qid][0], "needs")
        expect("handover table: %s is live and needs more than data" % qid,
               qid in live and needs != ["data"])


def test_questions_file():
    qs = records("questions")
    text = atoms.read_text(os.path.join(ROOT, "OPEN_QUESTIONS.md"))
    heads = re.findall(r"^### \[.\] (Q-\d{3}) ", text, re.M)
    expect("OPEN_QUESTIONS.md: one heading per question", sorted(heads) == sorted(qs))
    steps = sum(body.count("- [ ]") + body.count("- [x]") for _, body in qs.values())
    expect("OPEN_QUESTIONS.md: every step listed",
           len(re.findall(r"^- \[[ x]\] ", text, re.M)) == steps)


def test_references_file():
    bib = refs.load_bib()
    text = atoms.read_text(os.path.join(ROOT, "build", "references.md"))
    keys = re.findall(r"^- \*\*`([^`]+)`\*\*", text, re.M)
    expect("build/references.md: one line per entry", sorted(keys) == sorted(bib))


def test_brief():
    text = atoms.read_text(os.path.join(ROOT, "build", "BRIEF.md"))
    recs = records("register")
    m = re.search(r"^\| Records in the register \| (\d+) \|", text, re.M)
    expect("brief: register count", m and int(m.group(1)) == len(recs))
    at4 = sum(1 for fm, _ in recs.values() if str(fm.get("level")) == "4")
    m = re.search(r"evidentiary level 4[^|]*\| \*\*(\d+)\*\*", text)
    expect("brief: records at level 4", m and int(m.group(1)) == at4)
    front = atoms.read_text(os.path.join(ROOT, "manuscript", "00-front.md"))
    version = re.search(r"Version ([\d.]+)\. Hypothesis paper", front).group(1)
    expect("brief: names the version of the front matter", ("version " + version) in text)
    rows = brief.read_history_rows()
    expect("brief: history total", ("of %d recorded changes" % len(rows)) in text)
    decisions = records("decisions")
    listed = re.findall(r"^- \*\*(D-\d{4})\*\*", text, re.M)
    expect("brief: every decision listed", sorted(listed) == sorted(decisions))


def test_tables_are_whole():
    """Every table in the assembled documents has rows that match its header.

    Until version 5.19 nothing asked this, and the register table carried two
    rows of 18 and 26 cells under a header of 6 for as long as the records
    behind them held tables of their own.
    """
    for name in ("paper.md", "supplements.md", "companion.md"):
        ragged = assemble.ragged_tables(atoms.read_text(os.path.join(ROOT, "build", name)))
        expect("build/%s: no table has a row that differs from its header" % name,
               not ragged, "; ".join(ragged))
    broken = "## A heading\n\n| a | b |\n| --- | --- |\n| 1 | 2 |\n| 1 | 2 | 3 |\n"
    expect("the table check notices a row with a cell too many",
           len(assemble.ragged_tables(broken)) == 1)
    expect("the table check passes a whole table",
           assemble.ragged_tables(broken.replace("| 1 | 2 | 3 |", "| 1 | 2 |")) == [])


def test_the_tests_can_fail():
    """Swap two columns in the claims renderer and confirm the comparison notices."""
    before = len(problems)

    def broken(tid):
        table = assemble.render_claims(tid)
        out = []
        for line in table.split("\n"):
            cells = line.split("|")
            if len(cells) > 7 and not line.startswith("| ---"):
                cells[5], cells[6] = cells[6], cells[5]
            out.append("|".join(cells))
        return "\n".join(out)

    test_claims(render=broken)
    caught = len(problems) - before
    del problems[before:]
    expect("the comparison notices a renderer that swaps grade and strength", caught > 0)


def main():
    for test in (test_claims, test_register, test_conjectures, test_entities, test_novelty,
                 test_provenance, test_physical, test_questions_file, test_references_file,
                 test_brief, test_tables_are_whole, test_the_tests_can_fail):
        test()
    for p in problems:
        print("  FAIL  %s" % p)
    print("%d comparisons passed, %d failed." % (len(passed), len(problems)))
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
