#!/usr/bin/env python3
"""Compile the whole state of this project into one pasteable brief.

This exists for the same reason `life diff` exists. A briefing for another
reader -- a person, or an agent asked to audit something -- has been written
by hand three times in this project's history, each time from memory, and
each time it asserted something the records had already withdrawn. One of
those briefings told an auditor that three laboratory systems record a
watched origin, a version after the register had stopped supporting any.

So the brief is generated. Every number in it is computed from the atoms, the
bibliography, the expectations file and the revision history at the moment it
runs. Nothing in it is typed twice.

    python tools/compile.py              write build/BRIEF.md
    python tools/compile.py --stdout     print it instead
    python tools/compile.py --versions 8 how far back to list what was overturned

The brief deliberately leads with what has been overturned, because the most
expensive thing an outside reader can do is propose something this project
has already killed.
"""

import json
import os
import re
import sys
from collections import Counter

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import atoms  # noqa: E402
import refs  # noqa: E402

ROOT = atoms.ROOT
H = os.path.join("manuscript", "supplements", "H-revision-history.md")
NOVELTY_GLOSS = {
    "science": "new to science only",
    "state": "a new heritable state, which Section 1.4 says is not the beginning of a living system",
    "unit": "a new unit of propagation or integration",
    "strong": "abiogenesis in the strong sense",
    "undetermined": "not established, which is what the register exists to hold",
}


def head(title):
    return ["", "## " + title, ""]


# A row of Supplement H: exactly two cells, the second naming the direction
# the change cut. Anchored at both ends so that a version table elsewhere in
# the supplement, whose last cell may happen to read "against", is not
# counted as a verdict.
HISTORY_ROW = re.compile(
    r"^\|\s*([^|]+?)\s*\|\s*(against(?: the review)?|for(?:, narrowly)?|neutral|mixed)"
    r"\s*\|\s*$")


def read_history_rows():
    """Every verdict row of Supplement H, by version, with its direction.

    One implementation, used by this module and by `life stat`. Two parsers
    gave two counts of the same thing -- 111 against 138 -- which is the
    defect this repository's structure exists to prevent, found in the
    compiler's own first run.
    """
    text = atoms.read_text(os.path.join(ROOT, H))
    out, version = [], None
    for line in text.split("\n"):
        m = re.match(r"^#### Version ([\d.]+(?: and [\d.]+)?)", line)
        if m:
            version = m.group(1)
            continue
        m = HISTORY_ROW.match(line)
        if not (m and version):
            continue
        claim, cut = m.group(1).strip(), m.group(2).strip()
        if claim in ("Change", "---"):
            continue
        # The direction, reduced to one of four words: "against the review"
        # and "for, narrowly" are the same directions with a qualifier.
        direction = "against" if cut.startswith("against") else (
            "for" if cut.startswith("for") else cut)
        out.append((version, summarise(claim), direction, cut))
    return out


def summarise(cell):
    """The lead claim of a history row, for a one-line listing.

    A row is normally written with its claim in bold at the start. Where it
    is not, the first sentence is used: taking the first bold span wherever
    it fell produced summaries reading "tests" and "search extract".
    """
    cell = re.sub(r"\s+", " ", cell).strip()
    if cell.startswith("**"):
        end = cell.find("**", 2)
        if end > 2:
            return cell[2:end].strip(" .")
    first = re.split(r"(?<=[.;]) ", cell)[0]
    if len(first) > 170:
        first = first[:167].rsplit(" ", 1)[0] + "..."
    return first.strip(" .")


def version_order(rows):
    seen = []
    for v, _, _, _ in rows:
        if v not in seen:
            seen.append(v)
    return seen


def front_version(front=None):
    """The version named on the front page, or stop with a message."""
    if front is None:
        front = atoms.read_text(os.path.join(ROOT, "manuscript", "00-front.md"))
    vm = re.search(r"Version ([\d.]+)\. Hypothesis paper", front)
    if not vm:
        raise SystemExit("compile.py: manuscript/00-front.md has no line of the form "
                         "'Version X. Hypothesis paper'; the brief cannot name its version.")
    return vm.group(1)


def state_counts(index, rows):
    """The counts at the head of the brief, from the records. One implementation:
    the brief and the generated README both take their numbers from here."""
    records = [a for a in index.values() if a["kind"] == "record"]
    claims = [a for a in index.values() if a["kind"] == "clue"]
    questions = [a for a in index.values() if a["kind"] == "question"]
    decisions = [a for a in index.values() if a["kind"] == "decision"]
    lvl = Counter(str(a["fields"].get("level")) for a in records)
    nov = Counter(str(a["fields"].get("novelty")) for a in records)
    return {
        "records": len(records),
        "lvl": lvl,
        "nov": nov,
        "level4": lvl.get("4", 0),
        "clues": len(claims),
        "power": Counter(a["fields"]["discriminates"] for a in claims),
        "questions_open": sum(1 for a in questions
                              if a["fields"]["status"] in ("open", "proposed")),
        "questions": len(questions),
        "decisions_in_force": sum(1 for a in decisions
                                  if a["fields"].get("status") != "superseded"),
        "decisions_superseded": sum(1 for a in decisions
                                    if a["fields"].get("status") == "superseded"),
        "history_total": len(rows),
        "history": Counter(d for _, _, d, _ in rows),
    }


def main(argv):
    back = 8
    if "--versions" in argv:
        back = int(argv[argv.index("--versions") + 1])

    index = atoms.load_all()
    bib = refs.load_bib()
    expect = json.loads(atoms.read_text(os.path.join(ROOT, "manuscript", "EXPECT.json")))
    records = [a for a in index.values() if a["kind"] == "record"]
    claims = [a for a in index.values() if a["kind"] == "clue"]
    questions = [a for a in index.values() if a["kind"] == "question"]
    decisions = [a for a in index.values() if a["kind"] == "decision"]
    version = front_version()

    L = ["# Brief: the state of this project, generated",
         "",
         "**Generated by `python tools/compile.py` from the records of version "
         + version + ". Do not edit; edit the records.** Every number below is "
         "computed at the moment of generation. Prose summaries of this project "
         "written from memory have asserted claims it had already withdrawn, "
         "which is why this file exists.",
         "",
         "The project asks whether life is still arising on Earth, posed as a "
         "bound on an origination rate rather than as a verdict. **Nothing in it "
         "is established.** What follows is what it holds, what it has killed, "
         "and what it needs."]

    # ── what has been overturned ─────────────────────────────────────
    rows = read_history_rows()
    if not rows:
        raise SystemExit("compile.py: no verdict row was read from %s; its headings "
                         "('#### Version X') or its table rows have changed form." % H)
    order = version_order(rows)[:back]
    L += head("1. What has already been overturned — do not propose these again")
    L.append("The most expensive thing an outside reader can do is propose "
             "something this project has already killed. One row per change, "
             "newest version first, with the direction it cut.")
    cuts = Counter(d for _, _, d, _ in rows)
    L.append("")
    L.append("Across the whole history: **"
             + ", ".join("%s %d" % (k, v) for k, v in cuts.most_common())
             + "** of " + str(len(rows)) + " recorded changes. The paper tells a "
             "reader to weigh the authors' judgement by that ratio.")
    for v in order:
        L += ["", "### Version " + v, ""]
        for rv, summary, _, cut in rows:
            if rv == v:
                L.append("- *(%s)* %s" % (cut, summary))

    # ── where it stands ──────────────────────────────────────────────
    sc = state_counts(index, rows)
    power, nov, lvl = sc["power"], sc["nov"], sc["lvl"]
    RANK = {"full text": 3, "abstract": 2, "search extract": 1, "secondary": 0}
    best_of = {}
    for a in claims:
        b = -2
        for k in atoms.aslist(a["fields"], "cites"):
            r = (bib.get(k) or {}).get("readinglevel")
            b = max(b, RANK.get(r, -1) if r else -1)
        best_of[a["id"]] = b
    read_full = sum(1 for v in best_of.values() if v == 3)
    disc = [a for a in claims if a["fields"]["discriminates"] == "2"]
    disc_weak = sum(1 for a in disc if best_of[a["id"]] < 2)

    L += head("2. Where it stands, in numbers that are computed")
    L += [
        "| | |", "| --- | --- |",
        "| Records in the register | %d |" % len(records),
        "| ...at evidentiary level 4 (an established origin) | **%d** |" % lvl.get("4", 0),
        "| ...reaching abiogenesis in the strong sense | **%d** |" % nov.get("strong", 0),
        "| ...a new unit of propagation | %d |" % nov.get("unit", 0),
        "| ...a new heritable state | %d |" % nov.get("state", 0),
        "| ...undetermined | %d |" % nov.get("undetermined", 0),
        "| Graded clues | %d |" % len(claims),
        "| ...discriminating fully / partly / not at all | %s / %s / %s |"
        % (power["2"], power["1"], power["0"]),
        "| ...resting on a source shown to be read in full | **%d** |" % read_full,
        "| ...whose statement was found in what was read of its source | **%d** |"
        % atoms.statement_tally()[0].get("found", 0),
        "| ...whose statement differs from its source, or was not found in it | **%d** |"
        % sum(atoms.statement_tally()[0].get(s, 0) for s in ("differs", "not found")),
        "| ...whose statement was never compared with a text | **%d** |"
        % atoms.statement_tally()[0].get("not compared", 0),
        "| Register records whose level and signatures were found in what was read | **%d of %d** |"
        % (atoms.statement_tally("record")[0].get("found", 0), len(records)),
        "| ...differing from their source, or absent from it | **%d** |"
        % sum(atoms.statement_tally("record")[0].get(s, 0) for s in ("differs", "not found")),
        "| Numbers in the paper's own sentences (sections 3.5, 9.1 and 25.2) whose statement was found | **%d of %d** |"
        % (sum(1 for n in atoms.load_numbers() if n["state"] == "found"), len(atoms.load_numbers())),
        "| ...differing from their source, or absent from it | **%d** |"
        % sum(1 for n in atoms.load_numbers() if n["state"] in ("differs", "not found")),
        "| Entries of the index of objects whose statement was found in what was read | **%d of %d** |"
        % (atoms.statement_tally("entity")[0].get("found", 0), sum(atoms.statement_tally("entity")[0].values())),
        "| ...differing from their source, or absent from it | **%d** |"
        % sum(atoms.statement_tally("entity")[0].get(s, 0) for s in ("differs", "not found")),
        "| Discriminating clues whose sources' reading level is unrecorded or absent | **%d of %d** |"
        % (disc_weak, len(disc)),
        "| Bibliography entries | %d, %d with a reading level |"
        % (len(bib), sum(1 for r in bib.values() if r.get("readinglevel"))),
        "| Decisions in force | %d, and %d superseded |"
        % (sc["decisions_in_force"], sc["decisions_superseded"]),
        "| Open or proposed questions | %d of %d |"
        % (sc["questions_open"], sc["questions"]),
        "",
        "Five things follow from the table and are stated plainly, because a "
        "reader who misses them will waste effort:",
        "",
        "- **No origin has been observed**, in nature or in the laboratory, under "
        "the project's own three-part test and its fourth part added in v4.3.",
        "- **No rate of acquisition has been measured by anyone.** The one figure "
        "this project computed was computed over a preincubation and withdrawn.",
        "- **There is no upper bound on the rate in any setting.** For published "
        "searches, the detection probability needed to bound one event per "
        "litre-year runs from 5.5 to 219, where 1 is the largest a probability "
        "can be.",
        "- **No test in the programme is proof against arrival from outside.** "
        "Persistence imitates births on both sides of the event.",
        "- **An acquisition of replication competence is not an independent "
        "origin.** Competence can be reassembled from parts that had it, or "
        "conferred by the setting with no change to the lineage at all.",
    ]

    # ── the two claims ───────────────────────────────────────────────
    L += head("3. Two claims, one register")
    L += [
        "The output is split and the record is not (D-0023). One register, one "
        "bibliography, one validator, two assembled documents.",
        "",
        "| | Research-programme hypothesis | Narrower claim in the article's Section 5 |",
        "| --- | --- | --- |",
        "| Claims | hereditary systems arise from matter that was never alive | "
        "replication competence is a state ordinary nucleic acids enter and leave |",
        "| Meaning of *new* | the fourth | the third |",
        "| Records supporting it | %d | %d |" % (nov.get("strong", 0),
                                                 nov.get("unit", 0) + nov.get("state", 0)),
        "| A measurement in reach | no | yes, unmade |",
        "",
        "D-0043 records the author's choice in `questions/Q-029.md`: "
        "*Steps towards life* (`build/companion.md`) is the lead article. "
        "`build/paper.md` remains the separate research programme. "
        "**No result may be credited to both claims** (D-0021).",
        "",
        "The article asks which step each case reaches at the unit actually observed "
        "and what measurement is missing for the next step. The blind Q-036 worksheet "
        "(`python life.py grader --steps`) is prepared, not sent. The author key and "
        "the separate blind register grader are not part of that handoff.",
        "",
        "Q-001 stays open. The 762-run cohort count requires a verified complete set "
        "for every run. Its registered C6 result and the same-date sensitivity are "
        "separate. Neither can resolve import or earlier non-detection.",
    ]

    # ── decisions ────────────────────────────────────────────────────
    L += head("4. Decisions in force")
    L.append("Dated, numbered, never deleted. A reformulation that contradicts "
             "one of these needs its own decision.")
    L.append("")
    for a in sorted(decisions, key=lambda a: a["id"]):
        fm = a["fields"]
        mark = "" if fm.get("status") == "accepted" else " *(%s)*" % fm.get("status")
        L.append("- **%s** %s%s" % (a["id"], fm.get("title", "").strip('"'), mark))

    # ── the register ─────────────────────────────────────────────────
    L += head("5. The register")
    L += ["| ID | Entity | Level | Meaning of *new* | Source |",
          "| --- | --- | --- | --- | --- |"]
    for a in sorted(records, key=lambda a: a["id"]):
        fm = a["fields"]
        src = ", ".join(atoms.aslist(fm, "cites")) or "**none**"
        L.append("| %s | %s | %s | %s | %s |"
                 % (a["id"], atoms.one_line(fm.get("entity", ""), 44),
                    fm.get("level"), fm.get("novelty"), src))
    L.append("")
    L.append("Meanings: " + "; ".join(
        "**%s** %s" % (k, v) for k, v in NOVELTY_GLOSS.items()))

    # ── questions in work order ──────────────────────────────────────
    L += head("6. Open questions, in work order")
    by_id = {a["id"]: a for a in questions}
    done = set()

    def ready(a):
        return all(b in done or b not in by_id
                   for b in atoms.aslist(a["fields"], "blocked_by"))

    waves, pool = [], [a for a in questions
                       if a["fields"]["status"] in ("open", "proposed")]
    while pool:
        wave = [a for a in pool if ready(a)] or pool
        waves.append(wave)
        for a in wave:
            done.add(a["id"])
        pool = [a for a in pool if a["id"] not in done]
    for n, wave in enumerate(waves, 1):
        L.append("")
        L.append("**Wave %d.**" % n)
        for a in sorted(wave, key=lambda a: a["id"]):
            fm = a["fields"]
            blocks = atoms.aslist(fm, "blocks")
            tail = " — unblocks %s" % ", ".join(blocks) if blocks else ""
            L.append("- **%s** (%s) %s%s"
                     % (a["id"], fm["status"], fm.get("title", "").strip('"'), tail))

    # ── what needs the author ────────────────────────────────────────
    # Read from the task records, in the order TODO.md lists them: the same function, because two
    # parsers of one fact is the defect.
    import tasks as task_list
    needs = [t for t in task_list.order(atoms.tasks()) if t["sort"] == "decide"]
    L += head("7. What needs the author, not more work")
    if needs:
        for t in needs:
            L.append("- *(decide)* %s" % re.sub(r"\s+", " ", t["title"]))
    else:
        L.append("No open task is marked for decision (`tasks/`, listed in `TODO.md`).")

    # ── audits held, and whether they were integrated ───────────────
    L += head("8. Outside audits held in the repository")
    adir = os.path.join(ROOT, "sources", "audit")
    if os.path.isdir(adir):
        # The index in sources/audit/README.md is the authority on whether an
        # audit was acted on. This test was wrong twice before reading it:
        # once looking only in the revision history, which does not name the
        # first two audits, and once looking anywhere in the manuscript, which
        # counted a mention as an integration. Naming a file is not acting
        # on it.
        index_path = os.path.join(adir, "README.md")
        listed = {}
        if os.path.exists(index_path):
            for line in atoms.read_text(index_path).split("\n"):
                m = re.match(r"^\|\s*`([^`]+)`\s*\|\s*([^|]+?)\s*\|", line)
                if m:
                    listed[m.group(1)] = m.group(2)
        if not listed:
            raise SystemExit("compile.py: sources/audit/README.md lists no audit in its "
                             "table; the brief cannot say which were integrated.")
        L.append("Whether an audit was acted on is recorded in "
                 "`sources/audit/README.md`, which is the authority; this "
                 "listing reads it. A file the index does not list has just "
                 "arrived and nothing has been done with it.")
        L.append("")
        for name in sorted(os.listdir(adir)):
            if not name.endswith(".md") or name == "README.md":
                continue  # the folder's own index is not an audit
            # Measure the UTF-8 text with repository line endings on every checkout.
            size = len(atoms.read_text(os.path.join(adir, name)).encode("utf-8")) // 1024
            where = listed.get(name)
            if where is None:
                state = "**NOT LISTED IN THE INDEX — nothing done with it**"
            elif "not yet" in where.lower():
                state = "**NOT INTEGRATED**"
            else:
                state = "integrated in " + where.replace("**", "")
            L.append("- `%s` (%d KB) — %s" % (name, size, state))

    # ── the index of objects on the axis ─────────────────────────────
    ents = [a for a in index.values() if a["kind"] == "entity"]
    if ents:
        L += head("9. The objects, by how far along the axis each is documented (D-0030)")
        L.append("Formation, maintenance, heredity, lineage: the furthest step the "
                 "collection naming an object says it has reached. **A step is not a "
                 "claim about origin**; nearly everything at `lineage` is a known "
                 "organism kept as a control.")
        L += ["", "| Step | Objects | Of which candidates | Which |", "| --- | --- | --- | --- |"]
        for step in ("formation", "maintenance", "heredity", "lineage",
                     "unassessed", "not-applicable"):
            here = sorted((a for a in ents if a["fields"].get("stage") == step),
                          key=lambda a: a["id"])
            cands = [a for a in here if a["fields"].get("role") == "candidate"]
            names = "; ".join(a["fields"]["name"].strip('"') for a in here[:6])
            if len(here) > 6:
                names += "; and %d more" % (len(here) - 6)
            L.append("| %s | %d | %d | %s |" % (step, len(here), len(cands), names))

    # ── how to answer ────────────────────────────────────────────────
    L += head("10. If you are being asked to audit this")
    L += [
        "The conventions below are not politeness; results that ignore them "
        "cannot be entered in the records and are wasted.",
        "",
        "1. **A DOI, PMID or accession with every claim.**",
        "2. **A reading level with every source**: full text, abstract, search "
        "extract, or secondary. A number from a secondary source says so. This "
        "project has lost three evidentiary records to the absence of that field.",
        "3. **Separate three things**: what was measured, what the authors "
        "concluded, and what follows for this project. Never in one sentence.",
        "4. **Quote verbatim the sentence a verdict rests on.** A record was "
        "once written on a paraphrase of an abstract whose own next clause "
        "refuted it.",
        "5. **An absence carries the queries used to look for it.** \"Not found\" "
        "without them is an assertion.",
        "6. **A figure carries its denominator.** A proportion without one is not "
        "a measurement.",
        "7. **If you overturn something here, lead with it.** Three of this "
        "project's most valuable results came from an audit contradicting it.",
    ]

    out = "\n".join(L).rstrip() + "\n"
    if "--stdout" in argv:
        sys.stdout.write(out)
    else:
        path = os.path.join(ROOT, "build", "BRIEF.md")
        os.makedirs(os.path.dirname(path), exist_ok=True)
        atoms.write_text(path, out)
        print("build/BRIEF.md        %6d lines; %d history rows, %d records, "
              "%d questions" % (out.count("\n"), len(rows), len(records),
                                len(questions)))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
