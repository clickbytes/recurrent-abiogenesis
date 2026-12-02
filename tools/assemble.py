#!/usr/bin/env python3
"""Assemble the manuscript from its sections and atoms.

There is no pandoc, LaTeX, quarto or make on this machine, and the build
does not need them. Sections are read in the order given by
`manuscript/ORDER.txt`. Four markers are rendered from the atoms:

    <!-- claims: thread=T-NN -->   the clue table of one thread
    <!-- questions -->             the open questions, from questions/
    <!-- conjectures -->           the what-if register, from conjectures/
    <!-- register -->              the register of entities, from register/
    <!-- novelty -->               the register by which meaning of new it
                                   reaches, from the novelty field
    <!-- physical -->              the questions needing a laboratory, a season
                                   or access, from the needs field
    <!-- numbers -->               the numbers in the paper's own sentences listed in
                                   manuscript/NUMBERS.json, and whether each is in its source
    <!-- statements: kind=K -->    how the statement of each clue, record or entry stands
                                   against what was read of its sources (K is clue,
                                   record or entity), from the statement field
    <!-- questions-full -->        every question record whole, section by section
                                   (Supplement L)
    <!-- table: Q-NNN #n @ H -->   the nth table under the heading H of one question record,
                                   as it stands there (the article takes its tables this way)

Output:

    build/paper.md          the assembled manuscript
    build/supplements.md    the assembled supplements
    build/companion.md      the article on the classification of candidates (D-0035), which
                            holds the third-meaning claim as its Section 5; from the same records
    build/paper.html        the paper and supplements, in one page

Tables are generated, not stored: editing an atom changes the manuscript
on the next build, and tools/check.py fails when the two disagree.

Usage:
    python tools/assemble.py [--no-html]
"""

import html
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import atoms  # noqa: E402

ROOT = atoms.ROOT
CLAIMS_MARKER = re.compile(r"^<!-- claims: thread=(T-\d+) -->$", re.M)
STATEMENTS_MARKER = re.compile(r"^<!-- statements: kind=(clue|record|entity) -->$", re.M)
# A marker occupies a line of its own. Anything else that looks like one --
# a mention of it in prose, inside backticks, in a history row -- is prose.
# Version 4.4 learned this by rendering a table into the middle of Supplement
# H, because four of the five markers were matched by plain string
# replacement while the claims marker had always been anchored.
def marker_re(name):
    return re.compile(r"^<!-- %s -->$" % re.escape(name), re.M)


ANY_MARKER = re.compile(r"^<!--.*-->$", re.M)
# A table that stands in a question record, set into a document as it stands there: the nth table
# under one `## ` heading of the record (D-0035, the article). The heading is given in full, so that a
# table cannot be taken from a section that was renamed or lost without the build saying so.
TABLE_MARKER = re.compile(r"^<!-- table: (Q-\d{3}) #(\d+) @ (.+?) -->$", re.M)

# The header of the clue tables, and so the one table that is set as cards.
CLAIM_HEAD = ["No.", "Clue", "Reading under the hypothesis", "Standard explanation",
              "Grade", "Tag", "Source"]
STRUCK = re.compile(r"~~(.+?)~~")

READING_BANNER = (
    "**Reading edition.** This is the paper and its supplements, generated from the same "
    "sources as the binding edition and differing from it in two ways only: passages struck "
    "through there are left out here, and Supplement H, the revision history, is not "
    "included. Corrections are still announced where they were made. The binding edition is "
    "`build/paper.md`, and `build/paper.html`, which also carries the bibliography. In it "
    "every wrong claim stays visible and dated, because the record of what this paper got "
    "wrong is the main reason to believe what it now says. Cite the binding edition, or "
    "the tag you read. Where a passage is mostly about its own correction, what is left of "
    "it here can read as a fragment; the binding edition has it whole.")
STATUS_WORD = {"open": "open", "proposed": "proposed", "answered": "answered",
               "closed": "closed"}


def natural(key):
    return [int(x) if x.isdigit() else x for x in re.split(r"(\d+)", key)]


def raw_section(body, name):
    """Section text with its line structure kept, for multi-paragraph prose."""
    m = re.search(r"^## %s\s*\n(.*?)(?=^## |\Z)" % re.escape(name), body, re.S | re.M)
    return m.group(1).strip() if m else ""


def tables_under(body, heading):
    """The tables of one `## ` section of a record, each as its lines, in the order they stand."""
    out, run = [], []
    for line in raw_section(body, heading).split("\n") + [""]:
        if line.startswith("|"):
            run.append(line)
        elif run:
            out.append("\n".join(run))
            run = []
    return out


def render_record_table(qid, number, heading):
    """One table of a question record, for the marker `<!-- table: Q-NNN #n @ heading -->`."""
    path = os.path.join(ROOT, "questions", qid + ".md")
    if not os.path.isfile(path):
        raise SystemExit("a table marker names %s, which is not a question record" % qid)
    found = tables_under(atoms.frontmatter(path)[1], heading)
    if not 1 <= number <= len(found):
        raise SystemExit("a table marker asks for table %d under the heading %r of %s, which holds %d"
                         % (number, heading, qid, len(found)))
    return found[number - 1]


def render_claims(thread):
    rows = [(fm, body) for _, fm, body in atoms.load("claims") if fm["thread"] == thread]
    rows.sort(key=lambda r: natural(r[0]["id"]))
    if not rows:
        return "*No numbered clues in this thread.*"
    out = ["| No. | Clue | Reading under the hypothesis | Standard explanation | Grade | Tag | Source |",
           "| --- | --- | --- | --- | --- | --- | --- |"]
    for fm, body in rows:
        # The source carries a mark wherever the statement was not found, in full, in what
        # was read of it (D-0032). A row without a mark was compared and found.
        source = "; ".join(atoms.aslist(fm, "sources"))
        mark = atoms.STATEMENT_MARK.get(fm.get("statement"), "")
        if mark:
            source = (source + " · " if source else "") + "*" + mark + "*"
        out.append("| %s | %s | %s | %s | %s%s | %s | %s |" % (
            fm["id"], atoms.section(body, "What was observed"),
            atoms.section(body, "How it reads under the hypothesis"),
            atoms.section(body, "The standard explanation"),
            fm["certainty"], fm["discriminates"], fm["strength"], source))
    return "\n".join(out)


def render_statements(kind="clue"):
    """How each record's statement stands against what was read of its sources (D-0032).

    Two tables: the tally, and every record of that kind whose statement was not found in
    full, with what was compared and what was missing. A reading level says how far a source
    was read; it never said whether the clue's own words were in it, and clue 11.6 carried a
    figure its source's abstract does not hold for as long as the clue has existed. What a
    statement is *of* depends on the kind (atoms.STATEMENT_OF): a clue's observation, a
    register record's level and signatures.
    """
    every, part = atoms.statement_tally(kind)
    noun = {"clue": "clues", "record": "records", "entity": "entries"}[kind]
    what = atoms.STATEMENT_SUBSET[kind][0]
    label = {"found": "found in what was read of its source",
             "found in part": "found in part",
             "differs": "different from what the source says",
             "not found": "not found in what was read",
             "not compared": "not compared with any text"}
    out = ["| Of %d %s, the statement is | Count | Of the %d that %s |"
           % (sum(every.values()), noun, sum(part.values()), what), "| --- | --- | --- |"]
    for state in atoms.STATEMENT:
        out.append("| %s | %d | %d |" % (label[state], every.get(state, 0), part.get(state, 0)))
    rows = [(fm, body) for _, fm, body in atoms.load(atoms.STATEMENT_FOLDER[kind])
            if fm and fm.get("statement") != "found"]
    rows.sort(key=lambda r: (REGISTER_ORDER.index(r[0]["id"][0]) if kind == "record" else 0,
                             natural(r[0]["id"])))
    # The first cell names the kind: a row beginning with a bare clue number or a register
    # letter is what the assembler counts to check that every record was rendered once in
    # its own table, and this listing must not be counted as another.
    out += ["", "| %s | Statement | What it was compared with, and what was not found |"
            % kind.capitalize(), "| --- | --- | --- |"]
    for fm, body in rows:
        out.append("| %s %s | %s | %s |" % (kind, fm["id"], fm.get("statement", ""),
                                            atoms.section(body, atoms.STATEMENT_SECTION)))
    return "\n".join(out)


def render_numbers():
    """The numbers in this paper's own sentences, and whether each is in its source (D-0032).

    A sentence in a section is no record, so no field reached the figures it states. Two tables:
    the tally, and every listed number with where it comes from, how far it was read and by whom,
    and what it was compared with. Covers the sections of manuscript/NUMBERS.json and says so.
    """
    nums = atoms.load_numbers()
    label = {"found": "found in what was read of its source",
             "found in part": "found in part",
             "differs": "different from what the source says",
             "not found": "not found in what was read",
             "not compared": "not compared with any text"}
    secs = sorted({n["section"] for n in nums}, key=natural)
    out = ["| Of %d numbers in sections %s, the statement is | Count |" % (len(nums), ", ".join(secs)),
           "| --- | --- |"]
    for state in atoms.STATEMENT:
        out.append("| %s | %d |" % (label[state], sum(1 for n in nums if n["state"] == state)))
    origin = {"source": "the cited source", "audit": "the audit of version 2.6",
              "audit-derived": "derived by the audit"}
    out += ["", "| Number | As the paper says it | Where it comes from, and how it was read | Statement "
            "| What it was compared with, and what was not found |", "| --- | --- | --- | --- | --- |"]
    for n in sorted(nums, key=lambda n: natural(n["id"])):
        out.append("| %s (%s) | %s | %s: %s; %s, read %s | %s | %s |" % (
            n["id"], n["section"], n["text"], origin[n["origin"]], n["source"], n["level"],
            "here" if n["read_by"] == "here" else "by the audit", n["state"], n["note"]))
    return "\n".join(out)


def render_conjectures():
    rows = [(fm, body) for _, fm, body in atoms.load("conjectures")]
    rows.sort(key=lambda r: natural(r[0]["id"]))
    out = ["| ID | What if | Clues | Test | Standing today |",
           "| --- | --- | --- | --- | --- |"]
    for fm, body in rows:
        out.append("| %s | %s | %s | %s | %s |" % (
            fm["id"], atoms.section(body, "What if"), atoms.section(body, "Rests on"),
            atoms.section(body, "Test"), atoms.section(body, "Standing today")))
    return "\n".join(out)


# M motif, R non-coding replicon, P protein-coding replicon, C cell-like,
# X non-nucleic carrier, G giant element, L laboratory origin, K laboratory
# control. Any id whose first letter is missing here would raise on sort.
REGISTER_ORDER = "MRPCXGLK"


def render_register():
    rows = [(fm, body) for _, fm, body in atoms.load("register")]
    rows.sort(key=lambda r: (REGISTER_ORDER.index(r[0]["id"][0]), natural(r[0]["id"])))
    out = ["| ID | Entity | Size | Signatures | Level | Kill criterion |",
           "| --- | --- | --- | --- | --- | --- |"]
    # A cell holds the first paragraph of its section, which is the statement.
    # Whatever follows it in the record is set out below the table, where a
    # table inside it can be a table. Until version 5.19 the whole section was
    # poured into the cell, and the two records whose Level section holds a
    # table of its own broke the row into 18 and 26 cells in every output.
    continued = []
    for fm, body in rows:
        cells = []
        for name in ("Entity", "Size", "Signatures", "Level", "Kill criterion"):
            blocks = paragraphs(raw_section(body, name))
            first = blocks[0] if blocks else ""
            if len(blocks) > 1:
                first += " *Continued below the table.*"
                continued.append((fm["id"], name, blocks[1:]))
            cells.append(first)
        # The mark follows the Level cell wherever the statement was not found in full
        # (D-0032): it is the cell the statement is about, and a seventh column would
        # widen the widest table of the paper, which is what broke the first print.
        mark = atoms.STATEMENT_MARK.get(fm.get("statement"), "")
        if mark:
            cells[3] += " · *%s*" % mark
        out.append("| %s | %s |" % (fm["id"], " | ".join(cells)))
    text = "\n".join(out)
    for rid, name, blocks in continued:
        text += "\n\n**%s, %s, continued.**\n\n%s" % (rid, name.lower(), "\n\n".join(blocks))
    return text


def paragraphs(raw):
    """The blocks of a section, each ready to stand in the assembled text.

    Prose wrapped over several lines becomes one line, because the page is
    built a line at a time. A table keeps its lines. In a list, a wrapped item
    is joined to the line that opens it.
    """
    out = []
    for block in re.split(r"\n\s*\n", raw.strip()):
        lines = [l.rstrip() for l in block.split("\n") if l.strip()]
        if not lines:
            continue
        if all(l.startswith("|") for l in lines):
            out.append("\n".join(lines))
        elif re.match(r"^([-*]|\d+\.) ", lines[0]):
            items = []
            for l in lines:
                if re.match(r"^([-*]|\d+\.) ", l) or not items:
                    items.append(l.strip())
                else:
                    items[-1] += " " + l.strip()
            out.append("\n".join(items))
        else:
            out.append(" ".join(" ".join(lines).split()))
    return out


def ragged_tables(text):
    """Tables in assembled text with a row whose cells do not match its header.

    Returns one sentence per table. A pipe inside a cell is the usual cause,
    and every reader of the file then sees a different table.
    """
    found, heading, lines = [], "(the start)", text.split("\n")
    i = 0
    while i < len(lines):
        line = lines[i]
        if line.startswith("#"):
            heading = line.lstrip("# ").strip()
        if line.startswith("|") and i + 1 < len(lines) and lines[i + 1].startswith("| ---"):
            want = len(line.strip().strip("|").split("|"))
            j, odd = i + 2, []
            while j < len(lines) and lines[j].startswith("|"):
                have = len(lines[j].strip().strip("|").split("|"))
                if have != want:
                    odd.append(have)
                j += 1
            if odd:
                found.append("the table under '%s' has %d row(s) of %s cells below a header of %d"
                             % (heading[:60], len(odd),
                                " and ".join(str(n) for n in sorted(set(odd))), want))
            i = j
            continue
        i += 1
    return found


def render_novelty():
    """The register by which of Section 1.4's four meanings of *new* it reaches.

    This is a summary, one row per meaning rather than per record, so it does
    not collide with the row count that verifies the register table. The
    counts are computed, so the sentence that quotes them cannot drift from
    the records. `strong` is listed even at zero, because zero is the point.
    """
    rows = [fm for _, fm, _ in atoms.load("register") if fm]
    labels = [
        ("science", "New to science", "previously undescribed; says nothing about origin"),
        ("state", "A new heritable state", "Section 1.4: not the beginning of a living system"),
        ("unit", "A new unit of propagation", "pre-existing material transmitting its variants a different way, or partners forming one reproducing organisation"),
        ("strong", "Abiogenesis in the strong sense", "a hereditary system from non-living chemistry, inheriting from no existing lineage"),
        ("undetermined", "Undetermined", "what this register exists to hold"),
    ]
    out = ["| Meaning of *new* | Records | What it asserts |",
           "| --- | --- | --- |"]
    for key, name, gloss in labels:
        n = sum(1 for fm in rows if str(fm.get("novelty")) == key)
        out.append("| %s | **%d** | %s |" % (name, n, gloss))
    out.append("| | **%d** | |" % len(rows))
    return "\n".join(out)


def render_entities():
    """The index of objects, by step of the axis (D-0028, D-0030). Rendered, so
    the supplement cannot drift from the entries."""
    rows = [fm for _, fm, _ in atoms.load("entities") if fm]
    out = ["| ID | Object | Named in | Role | Step |", "| --- | --- | --- | --- | --- |"]
    order = {s: n for n, s in enumerate(
        ("lineage", "heredity", "maintenance", "formation", "unassessed", "not-applicable"))}
    for fm in sorted(rows, key=lambda f: (order.get(f["stage"], 9), f["id"])):
        # D-0032: the mark follows the step wherever the statement it rests on was not found
        # in full, which is what the step is about
        mark = atoms.STATEMENT_MARK.get(fm.get("statement"), "")
        out.append("| %s | %s | %s | %s | %s |" % (
            fm["id"], fm["name"].strip('"'), ", ".join(atoms.aslist(fm, "aliases")),
            fm["role"], fm["stage"] + (" · *%s*" % mark if mark else "")))
    return "\n".join(out)


def render_provenance():
    """How far the best source under each clue was read, from the records.

    Section 19.2a carried this table typed by hand as of version 3.8 and it
    stayed at "read in full: 0" for forty versions after that stopped being
    true. Same ranking as `life provenance`.
    """
    import refs
    bib = refs.load_bib()
    rank = {"full text": 3, "abstract": 2, "search extract": 1, "secondary": 0}
    name = {3: "read in full", 2: "an abstract", 1: "a search extract", 0: "secondary",
            -1: "cited, but with no reading level recorded",
            -2: "not cited at all, with the reason given in the clue"}
    tally, disc = {}, {}
    for _, fm, _ in atoms.load("claims"):
        if not fm:
            continue
        best = -2
        for key in atoms.aslist(fm, "cites"):
            level = (bib.get(key) or {}).get("readinglevel")
            best = max(best, rank.get(level, -1) if level else -1)
        tally[best] = tally.get(best, 0) + 1
        if str(fm.get("discriminates")) == "2":
            disc[best] = disc.get(best, 0) + 1
    total = sum(tally.values())
    out = ["| Of %d clues, the best source is | Count | Of the %d that discriminate |"
           % (total, sum(disc.values())), "| --- | --- | --- |"]
    for level in sorted(name, reverse=True):
        out.append("| %s | %d | %d |" % (name[level], tally.get(level, 0), disc.get(level, 0)))
    return "\n".join(out)


def render_physical():
    """The questions that cannot be answered out of data alone.

    Rendered rather than written, so that a handover list cannot drift from
    the questions it hands over. Ordered by what it needs, then by id.
    """
    rows = [fm for _, fm, _ in atoms.load("questions")
            if fm and fm["status"] in ("open", "proposed")]
    ORDER = ("laboratory", "field", "access", "person")
    LABEL = {"laboratory": "Bench", "field": "Field", "access": "Access",
             "person": "A second person"}
    out = ["| Needs | Question | Also needs |", "| --- | --- | --- |"]
    seen = set()
    for key in ORDER:
        for fm in sorted((f for f in rows if key in atoms.aslist(f, "needs")),
                         key=lambda f: f["id"]):
            if fm["id"] in seen:
                continue
            seen.add(fm["id"])
            others = [w for w in atoms.aslist(fm, "needs") if w != key]
            out.append("| %s | **%s** %s | %s |"
                       % (LABEL[key], fm["id"], fm["title"].strip('"'),
                          ", ".join(others) or "--"))
    out.append("")
    # The count has to match the rows rendered, not the complement of
    # data-only: a question needing `author` is neither, and the first version
    # of this sentence said twelve above a table of ten.
    data_only = [f for f in rows if atoms.aslist(f, "needs") == ["data"]]
    waiting = [f for f in rows
               if f["id"] not in seen and atoms.aslist(f, "needs") != ["data"]]
    out.append("%d of the %d live questions need data alone. The %d above need an "
               "instrument, a season or access. A further %d wait on a decision or "
               "on another person, and are in J.4."
               % (len(data_only), len(rows), len(seen), len(waiting)))
    return "\n".join(out)


def question_lead(body):
    """A question's own opening, in whichever of its two spellings: (heading, raw text)."""
    for name in atoms.LEAD:
        raw = raw_section(body, name)
        if raw:
            return name, raw
    return "", ""


def render_questions():
    """Section 22: one entry per question, from its opening and the sections that say where it stands.

    Until version 5.32 an entry that had a `## Discussion` gave that and nothing else, so the
    `Where it stands`, `What would close it` and `Caveat` of twelve questions, the central one
    among them, reached no output; and a question written under `## The question` gave its
    opening to none. The record in full, every section in the order it stands, is Supplement L.
    """
    out = []
    for _, fm, body in atoms.load("questions"):
        number = int(fm["id"].split("-")[1])
        head = "**Q%d. %s** *Status: %s.*" % (
            number, fm["title"], STATUS_WORD.get(fm["status"], fm["status"]))
        blocks = paragraphs(question_lead(body)[1])
        if blocks and not re.match(r"^(\||[-*] |\d+\. )", blocks[0]):
            out.append("%s %s" % (head, blocks.pop(0)))
        else:
            out.append(head)
        for block in blocks:
            out += ["", block]
        tail = []
        for label, name in (("Where it stands", "Where it stands"),
                            ("What would close it", "What would close it"),
                            ("Caveat", "Caveat")):
            text = atoms.section(body, name)
            if text:
                tail.append("*%s:* %s" % (label, text))
        tail.append("*Full record: Supplement L.*")
        out += ["", " ".join(tail), ""]
    return "\n".join(out).rstrip()


def render_questions_full():
    """Supplement L: every question record whole, each `## ` section in the order it stands.

    Section 22 gives one entry per question. This is the record itself, and it exists because
    25 of 45 question files held sections that reached no output at all: the dated measurement
    sections of Q-001, the openings of the seventeen questions written as `## The question`,
    and the notes.
    """
    out = []
    for _, fm, body in atoms.load("questions"):
        out += ["### %s · %s" % (fm["id"], fm["title"]), "",
                "**Status:** %s · **Needs:** %s · **Threads:** %s"
                % (fm["status"], ", ".join(atoms.aslist(fm, "needs")),
                   ", ".join(atoms.aslist(fm, "threads"))), ""]
        for name in atoms.section_names(body):
            out += ["#### %s" % name, ""]
            for block in paragraphs(raw_section(body, name)):
                out += [block, ""]
    return "\n".join(out).rstrip()


def read_order(folder):
    names = []
    for line in atoms.read_text(os.path.join(ROOT, folder, "ORDER.txt")).split("\n"):
        line = line.strip()
        if line and not line.startswith("#"):
            names.append(line)
    return names


# The two markers whose rendering is the text of the question records, which may carry tables
# of their own. Rows are counted with these left out.
QUESTION_MARKERS = ("questions", "questions-full")


def assemble(folder):
    parts, bare_parts, counts = [], [], {
        "claims": 0, "questions": 0, "questions_full": 0, "conjectures": 0,
        "register": 0, "novelty": 0, "physical": 0,
        "entities": 0, "provenance": 0, "statements": 0, "numbers": 0, "tables": 0}
    for name in read_order(folder):
        path = os.path.join(ROOT, folder, name)
        if not os.path.exists(path):
            raise SystemExit("ORDER.txt names a section that does not exist: %s/%s"
                             % (folder, name))
        text = atoms.read_text(path)

        def claims_sub(m):
            counts["claims"] += 1
            return render_claims(m.group(1))

        text = CLAIMS_MARKER.sub(claims_sub, text)

        def statements_sub(m):
            counts["statements"] += 1
            return render_statements(m.group(1))

        text = STATEMENTS_MARKER.sub(statements_sub, text)
        bare = text

        def table_sub(m):
            counts["tables"] += 1
            return render_record_table(m.group(1), int(m.group(2)), m.group(3))

        # A table taken from a question may hold rows that look like a record's, so it is left out
        # of the text in which rows are counted, as the question markers are.
        text = TABLE_MARKER.sub(table_sub, text)
        bare = TABLE_MARKER.sub("", bare)
        for name, key, fn in (("questions", "questions", render_questions),
                              ("questions-full", "questions_full", render_questions_full),
                              ("conjectures", "conjectures", render_conjectures),
                              ("register", "register", render_register),
                              ("novelty", "novelty", render_novelty),
                              ("physical", "physical", render_physical),
                              ("entities", "entities", render_entities),
                              ("provenance", "provenance", render_provenance),
                              ("numbers", "numbers", render_numbers)):
            pattern = marker_re(name)
            hits = len(pattern.findall(text))
            if hits:
                counts[key] += hits
                text = pattern.sub(lambda m, fn=fn: fn(), text)
                bare = pattern.sub(
                    lambda m, fn=fn, name=name: "" if name in QUESTION_MARKERS else fn(), bare)
        parts.append(text.rstrip())
        bare_parts.append(bare.rstrip())
    return "\n\n".join(parts) + "\n", counts, "\n\n".join(bare_parts) + "\n"


def strike_out(text):
    """The reading edition of a document: struck passages left out and nothing else changed.

    A line that was only a struck passage goes, and so does a list item or a heading
    left empty. A table row stays whatever happens to its cells, because a row dropped
    would change what the table says.
    """
    out = []
    for line in text.split("\n"):
        if "~~" not in line:
            out.append(line)
            continue
        new = STRUCK.sub("", line)
        new = re.sub(r"\*\*\s*\*\*|\(\s*\)", "", new)
        new = re.sub(r"(?<=\S) {2,}", " ", new)
        new = re.sub(r" +([.,;:)\]])", r"\1", new)
        if line.strip() and not new.strip():
            continue
        if re.match(r"^\s*(#{1,6}|[-*]|\d+\.)\s*$", new):
            continue
        out.append(new.rstrip())
    return re.sub(r"\n{3,}", "\n\n", "\n".join(out))


def split_supplement(text, letter):
    """(the supplements without one, that one), cut at its `## Supplement X.` heading."""
    start = re.search(r"^## Supplement %s\. .*$" % re.escape(letter), text, re.M)
    if not start:
        raise SystemExit("assemble: no heading for Supplement %s" % letter)
    nxt = re.search(r"^## Supplement [A-Z]\. ", text[start.end():], re.M)
    end = start.end() + nxt.start() if nxt else len(text)
    rest = text[:start.start()].rstrip() + "\n\n" + text[end:].lstrip()
    return rest.rstrip() + "\n", text[start.start():end].rstrip() + "\n"


def to_html(title, *docs):
    def inline(t):
        t = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", t)
        t = re.sub(r"(?<!\*)\*([^*\n]+)\*(?!\*)", r"<em>\1</em>", t)
        t = re.sub(r"~~(.+?)~~", r"<s>\1</s>", t)
        t = re.sub(r"`([^`]+)`", r"<code>\1</code>", t)
        def image(m):
            # A figure of this repository is set into the page itself. A page
            # that points at a file beside it shows no figure once it is sent.
            path = os.path.join(ROOT, *m.group(2).split("/"))
            if m.group(2).endswith(".svg") and os.path.isfile(path):
                drawn = atoms.read_text(path)
                return drawn[drawn.find("<svg"):].strip()
            return '<img alt="%s" src="../%s">' % (m.group(1), m.group(2))

        t = re.sub(r"!\[([^\]]*)\]\(([^)]+)\)", image, t)
        t = re.sub(r"\[([^\]]+)\]\(([^)]+)\)", r'<a href="\2">\1</a>', t)
        # A bracket written so that Markdown leaves it alone, as a numbered
        # entity or behind a backslash, is a bracket on the page. Until version
        # 5.19 six placeholders for figures not yet drawn printed their markup.
        t = re.sub(r"&amp;(#\d+;)", r"&\1", t)
        t = re.sub(r"\\([\[\]])", r"\1", t)
        return t

    used = {}

    def anchor(text):
        """A stable name for a heading, so that a list of contents can point at it."""
        base = re.sub(r"[^a-z0-9]+", "-", re.sub(r"[*`~]", "", text).lower()).strip("-")[:60]
        base = base.rstrip("-") or "section"
        used[base] = used.get(base, 0) + 1
        return base if used[base] == 1 else "%s-%d" % (base, used[base])

    body = []
    contents = []       # (level, anchor, text) for the two top levels
    first_section = None
    for doc in docs:
        lines = doc.split("\n")
        i = 0
        while i < len(lines):
            line = lines[i]
            if line.startswith("|") and i + 1 < len(lines) and lines[i + 1].startswith("| ---"):
                head = [c.strip() for c in line.strip("|").split("|")]
                if head == CLAIM_HEAD:
                    # A clue is three paragraphs and a source. Seven columns of them
                    # printed as a strip of cells no one reads, so each clue is a card.
                    i += 2
                    cards = []
                    while i < len(lines) and lines[i].startswith("|"):
                        raw = [c.strip() for c in lines[i].strip().strip("|").split("|")]
                        i += 1
                        if len(raw) != len(CLAIM_HEAD):
                            raise SystemExit("assemble: a clue row has %d cells, not %d: %s"
                                             % (len(raw), len(CLAIM_HEAD), raw[0]))
                        no, clue, reading, standard, grade, tag, source = [
                            inline(html.escape(c)) for c in raw]
                        cards.append(
                            '<article class="clue" id="clue-%s"><header><span class="no">%s</span>'
                            "<span>Grade %s</span><span>Tag %s</span></header><dl>"
                            "<dt>Clue</dt><dd>%s</dd>"
                            "<dt>Reading under the hypothesis</dt><dd>%s</dd>"
                            "<dt>Standard explanation</dt><dd>%s</dd></dl>"
                            '<p class="src">Source: %s</p></article>'
                            % (re.sub(r"[^0-9.]", "", raw[0]), no, grade, tag, clue, reading,
                               standard, source))
                    body.append('<div class="clues">' + "".join(cards) + "</div>")
                    continue
                body.append("<table><thead><tr>" +
                            "".join("<th>%s</th>" % inline(html.escape(c)) for c in head) +
                            "</tr></thead><tbody>")
                i += 2
                while i < len(lines) and lines[i].startswith("|"):
                    cells = [c.strip() for c in lines[i].strip("|").split("|")]
                    body.append("<tr>" + "".join("<td>%s</td>" % inline(html.escape(c))
                                                 for c in cells) + "</tr>")
                    i += 1
                body.append("</tbody></table>")
                continue
            m = re.match(r"^(#{1,4}) (.+)$", line)
            if m:
                lvl = len(m.group(1))
                name = anchor(m.group(2))
                if lvl == 2 and first_section is None:
                    first_section = len(body)
                if lvl <= 2 and first_section is not None:
                    contents.append((lvl, name, m.group(2)))
                body.append('<h%d id="%s">%s</h%d>'
                            % (lvl, name, inline(html.escape(m.group(2))), lvl))
            elif re.match(r"^[-*] ", line):
                items = []
                while i < len(lines) and re.match(r"^[-*] ", lines[i]):
                    items.append("<li>%s</li>" % inline(html.escape(lines[i][2:])))
                    i += 1
                body.append("<ul>" + "".join(items) + "</ul>")
                continue
            elif re.match(r"^\d+\. ", line):
                items = []
                while i < len(lines) and re.match(r"^\d+\. ", lines[i]):
                    items.append("<li>%s</li>" % inline(html.escape(
                        re.sub(r"^\d+\. ", "", lines[i]))))
                    i += 1
                body.append("<ol>" + "".join(items) + "</ol>")
                continue
            elif line.strip() == "---":
                body.append("<hr>")
            elif line.strip():
                body.append("<p>%s</p>" % inline(html.escape(line)))
            i += 1

    # A list of contents before the first section. The page is one long file
    # and the print of it runs past a hundred pages; without this neither can
    # be found one's way around.
    if first_section is not None and len(contents) > 3:
        items = "".join('<li class="l%d"><a href="#%s">%s</a></li>'
                        % (lvl, name, inline(html.escape(text)))
                        for lvl, name, text in contents)
        body.insert(first_section, '<nav class="contents"><p class="label">Contents</p>'
                                   '<ul>%s</ul></nav>' % items)

    style = """
    :root { color-scheme: light dark }
    body { max-width: 46rem; margin: 3rem auto; padding: 0 1.2rem;
           font: 16px/1.65 ui-serif, Georgia, serif; }
    h1,h2,h3,h4 { font-family: ui-sans-serif, system-ui, sans-serif; line-height:1.25 }
    h1 { font-size: 1.9rem } h2 { font-size: 1.35rem; margin-top: 2.4rem }
    h3 { font-size: 1.07rem } h4 { font-size: .97rem }
    table { border-collapse: collapse; width: 100%; margin: 1.2rem 0; font-size: .82rem;
            font-family: ui-sans-serif, system-ui, sans-serif; display: block;
            overflow-x: auto }
    th,td { border: 1px solid #d1d9e0; padding: .35rem .5rem; text-align: left;
            vertical-align: top }
    th { background: #f6f8fa }
    code { font-size: .86em; background: #f6f8fa; padding: .1em .3em; border-radius: 3px }
    img, svg { max-width: 100%; height: auto }
    hr { border: 0; border-top: 1px solid #d1d9e0; margin: 2.5rem 0 }
    .clues { margin: 1rem 0 }
    article.clue { border: 1px solid #d1d9e0; border-radius: 6px; margin: .8rem 0;
                   padding: 0 .9rem .3rem; font-family: ui-sans-serif, system-ui, sans-serif;
                   font-size: .88rem; line-height: 1.5 }
    article.clue header { display: flex; gap: .9rem; margin: 0 -.9rem .45rem;
                          padding: .3rem .9rem; background: #f6f8fa; font-size: .8rem;
                          color: #59636e; border-radius: 6px 6px 0 0;
                          print-color-adjust: exact; -webkit-print-color-adjust: exact }
    article.clue header .no { font-weight: 700 }
    article.clue dt { font-size: .7rem; text-transform: uppercase; letter-spacing: .04em;
                      color: #59636e; margin-top: .45rem }
    article.clue dd { margin: .1rem 0 0; overflow-wrap: break-word }
    article.clue p.src { margin: .5rem 0 .3rem; font-size: .8rem; color: #59636e }
    @media screen and (prefers-color-scheme: dark) {
      article.clue { border-color: #2f3742 }
      article.clue header { background: #161b22; color: #9198a1 }
      article.clue dt, article.clue p.src { color: #9198a1 }
      body { background:#0d1117; color:#e6edf3 }
      th { background:#161b22 } th,td { border-color:#2f3742 }
      code { background:#161b22 }
      hr { border-color:#2f3742 }
      a { color:#58a6ff }
    }
    /* Paper. On a screen a wide table scrolls sideways; on paper there is
       nothing to scroll, and the same rule cut the right-hand columns off.
       So in print a table is a table again and long tokens may break. */
    @page { size: A4; margin: 18mm 16mm 20mm;
            @bottom-center { content: counter(page) " / " counter(pages);
                             font: 8pt ui-sans-serif, system-ui, sans-serif; color: #59636e }
            @top-right { content: "RUNNING-TITLE";
                         font: 8pt ui-sans-serif, system-ui, sans-serif; color: #59636e } }
    @page :first { @top-right { content: none } }
    @media print {
      :root { color-scheme: light }
      body { max-width: none; margin: 0; padding: 0; font-size: 10.5pt; line-height: 1.5 }
      table { display: table; overflow: visible; font-size: 7.6pt }
      /* break-word and not anywhere: a word is broken only when it cannot fit
         its column. With anywhere a narrow column was set one letter to a line. */
      th,td { overflow-wrap: break-word; padding: .2rem .35rem }
      code, a { overflow-wrap: break-word }
      pre { white-space: pre-wrap }
      tr, img, svg, pre, article.clue { break-inside: avoid }
      /* a row that only names a group of rows stays with the first of them: the
         print of version 5.120 left one alone at the foot of a page */
      tr:has(> td:first-child > strong:only-child):has(> td:nth-child(2):empty) { break-after: avoid }
      article.clue { font-size: 9pt; margin: .5rem 0 }
      h1,h2,h3,h4 { break-after: avoid }
      a { color: inherit; text-decoration: none }
      nav.contents { break-after: page; columns: 2; font-size: 9pt }
    }
    nav.contents { margin: 2rem 0; font-family: ui-sans-serif, system-ui, sans-serif;
                   font-size: .9rem; columns: 2; column-gap: 2rem }
    nav.contents .label { column-span: all; font-weight: 600; margin: 0 0 .4rem }
    nav.contents ul { list-style: none; margin: 0; padding: 0 }
    nav.contents li { margin: .12rem 0; break-inside: avoid }
    nav.contents li.l1 { font-weight: 600; margin-top: .7rem }
    nav.contents a { text-decoration: none }
    """.replace("RUNNING-TITLE", re.sub(r'[\\\\"]', "", title))
    return ("<!doctype html>\n<html lang=\"en\"><head><meta charset=\"utf-8\">\n"
            "<meta name=\"viewport\" content=\"width=device-width,initial-scale=1\">\n"
            "<title>%s</title>\n<style>%s</style></head><body>\n%s\n</body></html>\n"
            % (html.escape(title), style, "\n".join(body)))


def main():
    os.makedirs(os.path.join(ROOT, "build"), exist_ok=True)
    paper, c1, paper_bare = assemble("manuscript")
    sups, c2, sups_bare = assemble(os.path.join("manuscript", "supplements"))
    comp, c3, _ = assemble(os.path.join("manuscript", "companion"))
    atoms.write_text(os.path.join(ROOT, "build", "paper.md"), paper)
    atoms.write_text(os.path.join(ROOT, "build", "supplements.md"), sups)
    atoms.write_text(os.path.join(ROOT, "build", "companion.md"), comp)
    # The reading edition: the same text with the struck passages left out, and without
    # Supplement H, which is the record of those passages. Not a second version of the paper.
    sups_main, _history = split_supplement(sups, "H")
    reading = (READING_BANNER + "\n\n" + strike_out(paper) + "\n\n" + strike_out(sups_main))
    atoms.write_text(os.path.join(ROOT, "build", "paper-reading.md"), reading)

    def describe(c):
        return ", ".join("%d %s" % (v, k) for k, v in c.items() if v) or "no markers"

    print("build/paper.md        %6d lines; rendered: %s" % (paper.count("\n"), describe(c1)))
    print("build/supplements.md  %6d lines; rendered: %s" % (sups.count("\n"), describe(c2)))
    print("build/companion.md    %6d lines; rendered: %s" % (comp.count("\n"), describe(c3)))
    print("build/paper-reading.md%6d lines" % reading.count("\n"))

    if "--no-html" not in sys.argv:
        # the bibliography is part of the page: 224 keys cited in it resolved
        # nowhere a reader of the page could reach
        listed = os.path.join(ROOT, "build", "references.md")
        refs = atoms.read_text(listed) if os.path.isfile(listed) else ""
        page = to_html("Recurrent Abiogenesis on Earth", paper, "\n---\n", sups, "\n---\n", refs)
        atoms.write_text(os.path.join(ROOT, "build", "paper.html"), page)
        print("build/paper.html      %6d bytes" % len(page))
        reading_page = to_html("Recurrent Abiogenesis on Earth: reading edition",
                               READING_BANNER, strike_out(paper), "\n---\n",
                               strike_out(sups_main), "\n---\n", strike_out(refs))
        atoms.write_text(os.path.join(ROOT, "build", "paper-reading.html"), reading_page)
        print("build/paper-reading.html%4d bytes" % len(reading_page))

    both = paper + sups + comp
    problems = []
    # claim and conjecture rows live in the manuscript, register rows in the
    # supplements; the supplements also hold version tables whose first cell
    # looks like a clue number, so each kind is counted where it belongs.
    for label, pattern, folder, where in (
            ("claim", r"^\| \d+\.\d+ \|", "claims", paper_bare),
            ("conjecture", r"^\| W\d+ \|", "conjectures", paper_bare),
            ("register record", r"^\| [%s]\d \|" % REGISTER_ORDER, "register", sups_bare)):
        rendered = len(re.findall(pattern, where, re.M))
        have = len(atoms.load(folder))
        if rendered != have:
            problems.append("%d %s rows rendered from %d atoms" % (rendered, label, have))
    for name, text in (("build/paper.md", paper), ("build/supplements.md", sups),
                       ("build/companion.md", comp), ("build/paper-reading.md", reading)):
        problems.extend("%s: %s" % (name, p) for p in ragged_tables(text))
    left = ANY_MARKER.search(both)
    if left:
        problems.append("an unrendered marker remains in the output: %s"
                        % left.group(0))
    # The novelty table is a summary, so its rows are not counted by the
    # patterns above; its own total is checked against the records instead.
    for m in re.finditer(r"^\| \| \*\*(\d+)\*\* \| \|$", comp, re.M):
        if int(m.group(1)) != len(atoms.load("register")):
            problems.append("the novelty table totals %s against %d records"
                            % (m.group(1), len(atoms.load("register"))))
    if problems:
        print("\nMISMATCH: " + "; ".join(problems))
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
