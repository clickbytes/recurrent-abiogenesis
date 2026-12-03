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
            # D-0032: the source ends with a mark exactly when the statement was not found
            # in full, and the mark is the one that state has. Written out here and not
            # read from atoms, so that the table is compared with the record and not with
            # the code that made it.
            marks = {"found in part": "*found in part*", "differs": "*differs from the source*",
                     "not found": "*not found in the source*",
                     "not compared": "*not compared with the source*"}
            state = fm.get("statement")
            if state == "found":
                expect("claims table: no mark on %s, whose statement was found" % cid,
                       not any(row[6].endswith(m) for m in marks.values()),
                       "rendered %r" % row[6])
            else:
                expect("claims table: mark on %s" % cid, row[6].endswith(marks.get(state, "?")),
                       "rendered %r, record %r" % (row[6], state))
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
        # D-0032: the mark follows the Level cell where the statement was not found in full,
        # and nowhere else
        mark = atoms.STATEMENT_MARK.get(fm.get("statement"), "")
        expect("register table: mark of %s is %r" % (r[0], mark or "none"),
               r[4].endswith(" · *%s*" % mark) if mark else " · *" not in r[4],
               "rendered %r" % r[4][-40:])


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
        expect("entities table: step of %s" % r[0], r[4].split(" · ")[0] == fm.get("stage"),
               "rendered %r, record %r" % (r[4], fm.get("stage")))
        mark = atoms.STATEMENT_MARK.get(fm.get("statement"), "")
        expect("entities table: mark of %s is %r" % (r[0], mark or "none"),
               r[4].endswith(" · *%s*" % mark) if mark else " · *" not in r[4],
               "rendered %r" % r[4][-40:])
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


def test_statements(kind="clue", folder="claims", render=None):
    """The two tables of a statements section against the records, counted here again.

    Section 19.2b for the clues and Supplement D.9 for the register records, which are the
    same renderer asked for another kind.
    """
    claims = records(folder)
    tally, listing = (render or assemble.render_statements)(kind).split("\n\n")
    rows = rows_of(tally)
    expect("statements table (%s): counts add up to the records" % kind,
           sum(int(r[1]) for r in rows) == len(claims))
    if kind == "clue":
        part = sum(1 for fm, _ in claims.values() if str(fm.get("discriminates")) == "2")
    elif kind == "record":
        part = sum(1 for fm, _ in claims.values() if str(fm.get("level")) == "3")
    else:
        part = sum(1 for fm, _ in claims.values()
                   if fm.get("stage") in ("formation", "maintenance", "heredity", "lineage"))
    expect("statements table (%s): the second column adds up" % kind,
           sum(int(r[2]) for r in rows) == part)
    found = sum(1 for fm, _ in claims.values() if fm.get("statement") == "found")
    expect("statements table (%s): 'found' recounted" % kind, int(rows[0][1]) == found,
           "rendered %s, recount %d" % (rows[0][1], found))
    listed = {r[0].replace(kind + " ", "", 1): r for r in rows_of(listing)}
    want = {cid for cid, (fm, _) in claims.items() if fm.get("statement") != "found"}
    expect("statements list (%s): every record not found in full, and no other" % kind,
           set(listed) == want, "differ by %s" % sorted(set(listed) ^ want)[:5])
    for cid, r in sorted(listed.items()):
        fm, body = claims[cid]
        expect("statements list: state of %s" % cid, r[1] == fm.get("statement"),
               "rendered %r, record %r" % (r[1], fm.get("statement")))
        expect("statements list: %s says what was compared" % cid,
               r[2] == atoms.section(body, "Against the source") and r[2] != "")


def test_statements_of_the_register():
    test_statements(kind="record", folder="register")
    test_statements(kind="entity", folder="entities")


def test_numbers():
    """The two tables of Section 19.2c against NUMBERS.json, counted here again."""
    nums = {n["id"]: n for n in atoms.load_numbers()}
    tally, listing = assemble.render_numbers().split("\n\n")
    rows = rows_of(tally)
    expect("numbers table: counts add up to the numbers", sum(int(r[1]) for r in rows) == len(nums))
    for r, state in zip(rows, atoms.STATEMENT):
        expect("numbers table: %s recounted" % state,
               int(r[1]) == sum(1 for n in nums.values() if n["state"] == state),
               "rendered %s" % r[1])
    listed = {r[0].split(" ")[0]: r for r in rows_of(listing)}
    expect("numbers list: every number, and no other", set(listed) == set(nums),
           "differ by %s" % sorted(set(listed) ^ set(nums))[:5])
    for nid, r in sorted(listed.items()):
        n = nums.get(nid)
        if not n:
            continue
        expect("numbers list: state of %s" % nid, r[3] == n["state"],
               "rendered %r, record %r" % (r[3], n["state"]))
        expect("numbers list: %s says what the paper says" % nid, r[1] == n["text"])
        expect("numbers list: %s says what it was compared with" % nid, r[4] == n["note"] and r[4] != "")
        # The reader is the end of the cell. Until version 5.203 this looked for "by the audit" anywhere in it,
        # and the label of an origin, "derived by the audit", holds those words whoever read the source: the
        # case passed for N-01 only while the audit was its reader.
        expect("numbers list: %s says who read it" % nid,
               r[2].endswith("read by the audit" if n["read_by"] == "audit" else "read here"),
               "rendered %r, record %r" % (r[2][-24:], n["read_by"]))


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


def test_tasks_file(text=None):
    """TODO.md against the task records, read by a path of its own: the links to the files."""
    tasks = records("tasks")
    text = text if text is not None else atoms.read_text(os.path.join(ROOT, "TODO.md"))
    listed = re.findall(r"^- \[\*\*(T-\d{4})\*\*\]\(tasks/(T-\d{4})\.md\) \[([a-z, ]+)\] (.*)$", text, re.M)
    live = {i: fm for i, (fm, _) in tasks.items() if fm["status"] == "open"}
    expect("TODO.md: one line for every open task and for no other", sorted(i for i, _, _, _ in listed) == sorted(live))
    expect("TODO.md: each line links to the file of its own task", all(a == b for a, b, _, _ in listed))
    expect("TODO.md: each line gives the needs and the title of its record",
           all(i in live and n == ", ".join(atoms.aslist(live[i], "needs")) and ti == live[i]["title"]
               for i, _, n, ti in listed))
    closed = {s: sum(1 for fm, _ in tasks.values() if fm["status"] == s) for s in ("done", "dropped", "superseded")}
    expect("TODO.md: the closing line counts the tasks it does not list",
           ("Not listed: %d done, %d dropped, %d superseded." % (closed["done"], closed["dropped"], closed["superseded"]))
           in text)
    expect("TODO.md: says it is generated", text.startswith("<!-- Generated from tasks/ by tools/tasks.py"))


def test_gaps(text=None):
    """EVIDENCE_GAPS.md against the records it is rendered from (D-0036)."""
    import gaps
    import questions
    if text is None:
        text = atoms.read_text(os.path.join(ROOT, "EVIDENCE_GAPS.md"))
    live = [q for q in questions.load() if q["status"] in ("open", "proposed")]
    expect("EVIDENCE_GAPS.md: every open question once",
           sorted(re.findall(r"^\*\*(Q-\d{3})\. ", text, re.M)) == sorted(q["id"] for q in live))
    work = text[text.index("## 3. "):text.index("## 4. ")]
    expect("EVIDENCE_GAPS.md: every step not done listed",
           len(re.findall(r"^  - ", work, re.M)) == sum(1 for q in live for done, _ in q["steps"] if not done))
    marks = text[text.index("## 5. "):text.index("## 6. ")]
    owed = 0
    for kind in ("clue", "record", "entity"):
        every, _ = atoms.statement_tally(kind)
        n = sum(v for state, v in every.items() if state != "found")
        owed += n
        m = re.search(r"^### The (\d+) %s not found whole$" % re.escape(gaps.KIND_WORDS[kind][1]), marks, re.M)
        expect("EVIDENCE_GAPS.md: the %s not found whole are counted" % gaps.KIND_WORDS[kind][1],
               bool(m) and int(m.group(1)) == n)
    expect("EVIDENCE_GAPS.md: every statement not found whole listed",
           len(re.findall(r"^- \*\*[^*]+\*\* \(", marks, re.M)) == owed)
    prec = atoms.load_precision()
    expect("EVIDENCE_GAPS.md: every way a result can be inexact once, in the order of its stages",
           re.findall(r"^\*\*\d+\. .+\*\* · `([a-z0-9-]+)`$", text, re.M)
           == [r["key"] for stage, _ in atoms.PRECISION_STAGE for r in prec if r["stage"] == stage])
    ways = text[text.index("## 9. "):text.index("## 10. ")]
    expect("EVIDENCE_GAPS.md: every case on record quoted with its file",
           len(re.findall(r'^  - .+ `[^`]+`: "', ways, re.M)) == sum(len(r["seen"]) for r in prec))
    expect("EVIDENCE_GAPS.md: every entry says whether it was looked for",
           len(re.findall(r"^- Looked for across the sources: (never|in part|throughout)\.", ways, re.M)) == len(prec))


def test_record_tables():
    """Every table a document takes from a question record is that record's table, line for line."""
    taken = 0
    for folder, built in (("manuscript", "build/paper.md"), ("manuscript/supplements", "build/supplements.md"),
                          ("manuscript/companion", "build/companion.md")):
        out = atoms.read_text(os.path.join(ROOT, *built.split("/")))
        for name in assemble.read_order(folder):
            source = atoms.read_text(os.path.join(ROOT, *folder.split("/"), name))
            for qid, number, heading in assemble.TABLE_MARKER.findall(source):
                taken += 1
                _, body = atoms.frontmatter(os.path.join(ROOT, "questions", qid + ".md"))
                found = assemble.tables_under(body, heading)
                expect("%s: table %s of %s under %r is the record's" % (built, number, qid, heading[:50]),
                       len(found) >= int(number) and found[int(number) - 1] in out)
    expect("the article takes its tables from the record", taken > 0)


def test_questions_entries(render=assemble.render_questions):
    """Section 22 gives each question its opening and the three sections that say where it stands.

    Until version 5.32 an entry that had a `## Discussion` gave that and nothing else, so the
    `Where it stands`, `What would close it` and `Caveat` of those twelve questions, among them
    the central one, reached no output; and the seventeen questions written under `## The question`
    gave their opening to no output at all. The opening is looked up here by its two spellings
    and not by the renderer's own helper, so that this is not the renderer agreeing with itself.
    """
    rendered = render()
    for qid, (fm, body) in sorted(records("questions").items()):
        number = int(qid.split("-")[1])
        expect("Section 22: %s has an entry" % qid, ("**Q%d. " % number) in rendered)
        lead = assemble.raw_section(body, "Discussion") or assemble.raw_section(body, "The question")
        for block in assemble.paragraphs(lead):
            expect("Section 22: %s renders its opening, block by block" % qid,
                   block in rendered, block[:60])
        for name in ("Where it stands", "What would close it", "Caveat"):
            text = atoms.section(body, name)
            expect("Section 22: %s renders '%s'" % (qid, name),
                   not text or text in rendered, text[:60])


def test_questions_full(render=assemble.render_questions_full):
    """Supplement L carries every `## ` section of every question, block by block.

    The headings are read here by a pattern of this function's own and not by atoms.section_names,
    so that a renderer and the validator cannot agree about a section neither of them reads.
    """
    rendered = render()
    for qid, (fm, body) in sorted(records("questions").items()):
        expect("Supplement L: %s has its heading" % qid, ("### %s " % qid) in rendered)
        for name in re.findall(r"^## (.+?)[ \t]*$", body, re.M):
            expect("Supplement L: %s names '%s'" % (qid, name), ("#### " + name) in rendered)
            for block in assemble.paragraphs(assemble.raw_section(body, name)):
                expect("Supplement L: %s, '%s' is rendered whole" % (qid, name),
                       block in rendered, block[:60])


def test_references_file():
    bib = refs.load_bib()
    text = atoms.read_text(os.path.join(ROOT, "build", "references.md"))
    keys = re.findall(r"^- \*\*`([^`]+)`\*\*", text, re.M)
    expect("build/references.md: one line per entry", sorted(keys) == sorted(bib))
    # Each line carries the entry's note where it has one: the note is the full citation.
    lines = dict(re.findall(r"^- \*\*`([^`]+)`\*\* — (.*)$", text, re.M))
    for key, rec in sorted(bib.items()):
        if rec.get("note"):
            expect("build/references.md: %s carries its note" % key,
                   lines.get(key, "").startswith(rec["note"][:60]))


def test_bibliography_fields():
    """Every field written in references.bib comes back from the parser.

    Until version 5.28 the parser dropped the last field of every entry: the annotation of 187
    entries and the note of 49, so the rendered bibliography gave those 49 by title alone. The
    names are counted here from the file by a pattern of their own, not by the parser.
    """
    text = atoms.read_text(os.path.join(ROOT, "references.bib"))
    bib = refs.load_bib()
    dropped = []
    for m in re.finditer(r"^@\w+\{([^,\n]+),\n(.*?)^\}", text, re.S | re.M):
        for name in re.findall(r"^  (\w+)\s*=", m.group(2), re.M):
            if name not in bib.get(m.group(1), {}):
                dropped.append("%s.%s" % (m.group(1), name))
    expect("references.bib: every field written is parsed", not dropped,
           "%d fields dropped, among them %s" % (len(dropped), ", ".join(dropped[:4])))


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


def readme_state_numbers(text):
    """The numbers of the README's state table, read back from the text."""
    def cell(label):
        m = re.search(r"^\| %s \| (.+) \|$" % re.escape(label), text, re.M)
        return m.group(1) if m else ""
    got = {}
    m = re.match(r"(\d+), of which (\d+) at the top", cell("Records in the register"))
    got["records"], got["level4"] = (int(m.group(1)), int(m.group(2))) if m else (None, None)
    m = re.match(r"(\d+): (\d+) discriminate fully, (\d+) partly, (\d+) not", cell("Graded clues"))
    got["clues"], got["power"] = (int(m.group(1)), tuple(int(m.group(i)) for i in (2, 3, 4))) if m else (None, None)
    m = re.match(r"(\d+) of (\d+)", cell("Open or proposed questions"))
    got["questions"] = (int(m.group(1)), int(m.group(2))) if m else None
    m = re.match(r"(\d+) in force, (\d+) superseded", cell("Decisions"))
    got["decisions"] = (int(m.group(1)), int(m.group(2))) if m else None
    m = re.search(r"of (\d+) \|$", cell("Changes in the revision history, by the direction each cut") + " |")
    got["history"] = int(m.group(1)) if m else None
    return got


def test_readme(text=None):
    if text is None:
        text = atoms.read_text(os.path.join(ROOT, "README.md"))
    got = readme_state_numbers(text)
    recs, clues = records("register"), records("claims")
    expect("readme: register count", got["records"] == len(recs))
    expect("readme: records at level 4",
           got["level4"] == sum(1 for fm, _ in recs.values() if str(fm.get("level")) == "4"))
    expect("readme: clue count", got["clues"] == len(clues))
    power = tuple(sum(1 for fm, _ in clues.values() if str(fm.get("discriminates")) == k) for k in "210")
    expect("readme: discriminating fully / partly / not", got["power"] == power)
    qs = records("questions")
    expect("readme: open questions",
           got["questions"] == (sum(1 for fm, _ in qs.values() if fm.get("status") in ("open", "proposed")), len(qs)))
    ds = records("decisions")
    sup = sum(1 for fm, _ in ds.values() if fm.get("status") == "superseded")
    expect("readme: decisions", got["decisions"] == (len(ds) - sup, sup))
    expect("readme: history total", got["history"] == len(brief.read_history_rows()))
    front = atoms.read_text(os.path.join(ROOT, "manuscript", "00-front.md"))
    version = re.search(r"Version ([\d.]+)\. Hypothesis paper", front).group(1)
    expect("readme: names the version of the front matter", ("Version **%s**" % version) in text)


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


def test_editions():
    """The reading edition, the cut of Supplement H, and the clue cards."""
    paper = atoms.read_text(os.path.join(ROOT, "build", "paper.md"))
    sups = atoms.read_text(os.path.join(ROOT, "build", "supplements.md"))
    reading = atoms.read_text(os.path.join(ROOT, "build", "paper-reading.md"))
    sups_main, history = assemble.split_supplement(sups, "H")

    expect("reading edition: no struck passage is left", "~~" not in reading)
    expect("reading edition: the banner opens it", reading.startswith(assemble.READING_BANNER))
    kept = set(reading.split("\n"))
    lost = [l for l in (paper + "\n" + sups_main).split("\n")
            if l.strip() and "~~" not in l and l not in kept]
    expect("reading edition: every line with no struck passage is carried unchanged",
           not lost, "first lost: %r" % (lost[0][:70] if lost else ""))
    rows = lambda t: len(re.findall(r"^\| ", t, re.M))
    expect("reading edition: no table row is dropped",
           rows(reading) == rows(paper) + rows(sups_main),
           "%d rows against %d" % (rows(reading), rows(paper) + rows(sups_main)))
    for source, wanted in (("a ~~b~~ c.", "a c."), ("x ~~y~~.", "x."),
                           ("| a | ~~b~~ | c |", "| a | | c |"), ("- ~~only~~", ""),
                           ("### ~~Title~~", ""), ("keep **~~gone~~** this", "keep this")):
        got = assemble.strike_out(source)
        expect("strike_out of %r" % source, got == wanted, "gave %r" % got)

    lines = lambda t: sorted(l for l in t.split("\n") if l.strip())
    expect("Supplement H is cut out whole and nothing else is lost",
           history.startswith("## Supplement H.") and "## Supplement H." not in sups_main
           and lines(sups_main + "\n" + history) == lines(sups))

    page = atoms.read_text(os.path.join(ROOT, "build", "paper.html"))
    claims = records("claims")
    expect("claim cards: one per clue", page.count('<article class="clue"') == len(claims),
           "%d cards, %d clues" % (page.count('<article class="clue"'), len(claims)))
    expect("claim cards: every clue has its anchor",
           all('id="clue-%s"' % cid in page for cid in claims))


def test_figures():
    """Figures 3, 6 and 7 against the sentences they are drawn from, read here independently."""
    sys.path.insert(0, os.path.join(ROOT, "analysis"))
    import make_figures

    def manuscript(prefix):
        name = next(n for n in sorted(os.listdir(os.path.join(ROOT, "manuscript")))
                    if n.startswith(prefix))
        return atoms.read_text(os.path.join(ROOT, "manuscript", name))

    def drawing(name):
        return atoms.read_text(os.path.join(ROOT, "figures", name))

    text = manuscript("08-")
    total = int(re.search(r"amounts to ([\d,]+) litre-years", text).group(1).replace(",", ""))
    inputs = make_figures.effort_inputs()
    expect("Figure 3: the laboratory total is the one Section 8.1 states",
           round(inputs["laboratory"]) == total, "%s against %s" % (inputs["laboratory"], total))
    expect("Figure 3: the crust is the volume Section 8.1 gives",
           inputs["crust"] == 2.7e19, "%r" % inputs["crust"])
    expect("Figure 3: it names the total it draws", "{:,}".format(total) in drawing("figure-03-effort.svg"))

    text = manuscript("16-")
    headings = re.findall(r"^### (16\.[1-5]) (.+?)\s*$", text, re.M)
    expect("Figure 6: five fates", len(headings) == 5)
    svg = drawing("figure-06-fates.svg")
    for number, heading in headings:
        expect("Figure 6: the heading %s is drawn" % number, make_figures.esc(heading) in svg)

    text = manuscript("18-")
    numbers = [int(n) for n in re.findall(r"^\| (\d+) \| ", text, re.M)]
    programme = make_figures.programme()
    expect("Figure 7: the steps are the table's", [s[0] for s in programme["steps"]] == numbers)
    spec = re.search(r"Those needing only public data are steps ([^;]+);", text).group(1)
    wanted = set()
    for a, b in re.findall(r"(\d+)(?: to (\d+))?", spec):
        wanted.update(range(int(a), int(b) + 1) if b else [int(a)])
    expect("Figure 7: the public-data steps are the caption's",
           programme["public"] == wanted, "%s against %s" % (sorted(programme["public"]), sorted(wanted)))
    svg = drawing("figure-07-programme.svg")
    for number, label, serves in programme["steps"]:
        expect("Figure 7: step %d is drawn with its name" % number,
               make_figures.esc(label[:24]) in svg, label[:24])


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

    # The README's numbers must be the records': a stale count in it must be noticed.
    before = len(problems)
    real_readme = atoms.read_text(os.path.join(ROOT, "README.md"))
    test_readme(text=re.sub(r"^\| Graded clues \| \d+:", "| Graded clues | 999:", real_readme, count=1, flags=re.M))
    caught = len(problems) - before
    del problems[before:]
    expect("the comparison notices a README whose clue count is not the records'", caught > 0)

    # D-0032: a renderer that leaves the mark off the source must be noticed too.
    before = len(problems)

    def unmarked(tid):
        return re.sub(r" · \*[a-z ]+\* \|$", " |", assemble.render_claims(tid), flags=re.M)

    test_claims(render=unmarked)
    caught = len(problems) - before
    del problems[before:]
    expect("the comparison notices a renderer that drops the mark from the source", caught > 0)

    # Version 5.32: a renderer that stops at the first dated section, and an entry without what
    # would close it, must both be noticed. The second is the renderer as it stood in version 5.31.
    before = len(problems)

    def dropped():
        text = assemble.render_questions_full()
        return text[:text.find("#### Version")]

    test_questions_full(render=dropped)
    caught = len(problems) - before
    del problems[before:]
    expect("the comparison notices a supplement that drops a dated section", caught > 0)

    before = len(problems)

    def without_closing():
        return re.sub(r" \*What would close it:\*[^\n]*", "", assemble.render_questions())

    test_questions_entries(render=without_closing)
    caught = len(problems) - before
    del problems[before:]
    expect("the comparison notices an entry that gave what would close it up", caught > 0)

    # Version 5.33: the register carries the mark as the clues do. A renderer that leaves it off
    # the Level cell, and a listing that loses a record, must both be noticed.
    before = len(problems)
    keep = assemble.render_register
    assemble.render_register = lambda: re.sub(r" · \*[a-z ]+\*", "", keep())
    try:
        test_register()
    finally:
        assemble.render_register = keep
    caught = len(problems) - before
    del problems[before:]
    expect("the comparison notices a register that drops the mark from the Level cell", caught > 0)

    before = len(problems)
    keep = assemble.render_statements

    def short(kind="clue"):
        lines = keep(kind).split("\n")
        return "\n".join(lines[:-1])

    test_statements(kind="record", folder="register", render=short)
    caught = len(problems) - before
    del problems[before:]
    expect("the comparison notices a listing that loses a record", caught > 0)

    # Version 5.34: the index of objects carries the mark on its Step cell.
    before = len(problems)
    keep = assemble.render_entities
    assemble.render_entities = lambda: re.sub(r" · \*[a-z ]+\*", "", keep())
    try:
        test_entities()
    finally:
        assemble.render_entities = keep
    caught = len(problems) - before
    del problems[before:]
    expect("the comparison notices an index that drops the mark from the Step cell", caught > 0)

    # Version 5.35: the numbers. A listing that loses a number, and one that shows the wrong state.
    before = len(problems)
    keep = assemble.render_numbers
    assemble.render_numbers = lambda: "\n".join(keep().split("\n")[:-1])
    try:
        test_numbers()
    finally:
        assemble.render_numbers = keep
    caught = len(problems) - before
    del problems[before:]
    expect("the comparison notices a listing that loses a number", caught > 0)

    before = len(problems)
    def wrong_number_state():
        tally, listing = keep().split("\n\n")
        changed = re.sub(r"\| (found|found in part|differs|not found|not compared) \|",
                         lambda m: "| differs |" if m[1] == "found" else "| found |",
                         listing, count=1)
        return tally + "\n\n" + changed

    assemble.render_numbers = wrong_number_state
    try:
        test_numbers()
    finally:
        assemble.render_numbers = keep
    caught = len(problems) - before
    del problems[before:]
    expect("the comparison notices a listing that shows a different state", caught > 0)

    # Version 5.203: who read the source. A listing that gives every number to the audit must be noticed,
    # and so must one that gives every number to this project, whatever the origin's label says.
    for wrong, right, said in ((", read by the audit |", ", read here |", "gives every number to the audit"),
                               (", read here |", ", read by the audit |", "gives every number to this project")):
        before = len(problems)
        assemble.render_numbers = lambda wrong=wrong, right=right: keep().replace(right, wrong)
        try:
            test_numbers()
        finally:
            assemble.render_numbers = keep
        caught = len(problems) - before
        del problems[before:]
        expect("the comparison notices a listing that %s" % said, caught > 0)

    before = len(problems)
    real = atoms.read_text(os.path.join(ROOT, "EVIDENCE_GAPS.md"))
    test_gaps(text=re.sub(r"^\*\*Q-001\. ", "**Q-999. ", real, count=1, flags=re.M))
    caught = len(problems) - before
    del problems[before:]
    expect("the comparison notices a question missing from EVIDENCE_GAPS.md", caught > 0)
    before = len(problems)
    keep_tables = assemble.tables_under
    assemble.tables_under = lambda body, heading: [t + " |" for t in keep_tables(body, heading)]
    try:
        test_record_tables()
    finally:
        assemble.tables_under = keep_tables
    caught = len(problems) - before
    del problems[before:]
    expect("the comparison notices a table in the article that is not the record's", caught > 0)
    # TODO.md: a line dropped from the list, and a count of what is not listed that is not the records'.
    before = len(problems)
    real_todo = atoms.read_text(os.path.join(ROOT, "TODO.md"))
    first = re.search(r"^- \[\*\*T-\d{4}\*\*\].*\n", real_todo, re.M).group(0)
    test_tasks_file(text=real_todo.replace(first, "", 1))
    caught = len(problems) - before
    del problems[before:]
    expect("the comparison notices an open task missing from TODO.md", caught > 0)
    before = len(problems)
    test_tasks_file(text=re.sub(r"Not listed: \d+ done", "Not listed: 999 done", real_todo))
    caught = len(problems) - before
    del problems[before:]
    expect("the comparison notices a count of closed tasks that is not the records'", caught > 0)
    before = len(problems)
    test_gaps(text=real.replace("- Looked for across the sources: never.", "- Looked for across the sources: surely.", 1))
    caught = len(problems) - before
    del problems[before:]
    expect("the comparison notices an entry of EVIDENCE_GAPS.md that does not say whether it was looked for",
           caught > 0)


def main():
    for test in (test_claims, test_register, test_conjectures, test_entities, test_novelty,
                 test_provenance, test_statements, test_statements_of_the_register, test_numbers,
                 test_physical,
                 test_questions_file, test_tasks_file, test_gaps, test_record_tables,
                 test_questions_entries, test_questions_full, test_references_file,
                 test_bibliography_fields,
                 test_brief, test_readme, test_tables_are_whole, test_editions, test_figures,
                 test_the_tests_can_fail):
        test()
    for p in problems:
        print("  FAIL  %s" % p)
    print("%d comparisons passed, %d failed." % (len(passed), len(problems)))
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
