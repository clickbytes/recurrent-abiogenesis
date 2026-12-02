#!/usr/bin/env python3
"""Generate EVIDENCE_GAPS.md: what is missing, and what may be less exact than it looks.

Written on the author's instruction of 2 December 2026 (D-0036): list the evidence and the studies
that are lacking, and every way in which the studies that exist may have been done inexactly.

Nothing in the output is typed here except its headings and the sentences that join its parts. The
parts are computed from the records by the parsers the rest of the build uses:

  the paper's own list of what its case does not show   Section 19.2, its opening sentences
  the rates never measured                              Section 4.2, its table
  work never performed                                  the questions, by their `needs` field
  sources not read in full                              the bibliography and the open-text survey
  statements not confirmed in their source              the `statement` field (D-0032)
  numbers in the paper's own sentences                  manuscript/NUMBERS.json
  what would end a claim                                the sections of each record
  predictions                                           analysis/forecasts

and one list that no record holds: the ways a result can be inexact, manuscript/PRECISION.json,
which is bound to the records by the phrases it quotes from them (the `precision` check).

    python tools/gaps.py            write EVIDENCE_GAPS.md
    python tools/gaps.py --stdout   print it

The file is output. It is never edited by hand, and the validator compares it with what this
program produces now.
"""
import io
import json
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import atoms  # noqa: E402

ROOT = atoms.ROOT
OUT = os.path.join(ROOT, "EVIDENCE_GAPS.md")
LIMITS = "manuscript/19-strength-of-the-case-limitations-and-conclusions.md"
RATES = "manuscript/04-measured-rates-of-birth.md"
# In which order a question is listed when it needs more than one thing: what is furthest from this
# project's reach first.
NEED_ORDER = ("laboratory", "field", "access", "person", "author", "data")
# The headings under which a record says what would end it.
ENDERS = ("Kill criterion", "Test", "Falsifier", "What would end it", "What would refute it")
KIND_WORDS = {"clue": ("clue", "clues"), "record": ("register record", "register records"),
              "entity": ("entry of the index of objects", "entries of the index of objects")}


def natural(s):
    return [int(x) if x.isdigit() else x for x in re.split(r"(\d+)", str(s))]


def plain(text, limit):
    """One line of at most `limit` characters, without the bold marks a cut would leave open."""
    return atoms.one_line(text.replace("**", ""), limit)


def source_text(rel):
    path = os.path.join(ROOT, *rel.split("/"))
    if not os.path.isfile(path):
        raise SystemExit("gaps.py: %s does not exist, and a part of EVIDENCE_GAPS.md is read from it" % rel)
    return atoms.read_text(path)


def not_shown():
    """The opening sentence of each paragraph of Section 19.2, which is the paper's own list."""
    text = source_text(LIMITS)
    a, b = text.find("### 19.2 "), text.find("### 19.2a")
    if a < 0 or b < a:
        raise SystemExit("gaps.py: %s no longer has Section 19.2 followed by 19.2a" % LIMITS)
    leads = []
    for para in text[a:b].split("\n\n")[1:]:
        m = re.match(r"\*\*(.+?)\*\*", para.strip(), re.S)
        if m:
            leads.append(" ".join(m.group(1).split()))
    if len(leads) < 5:
        raise SystemExit("gaps.py: Section 19.2 of %s no longer opens its paragraphs in bold" % LIMITS)
    return leads


def rates_never_measured():
    """The table of Section 4.2, as it stands."""
    text = source_text(RATES)
    a = text.find("### 4.2 ")
    if a < 0:
        raise SystemExit("gaps.py: %s no longer has Section 4.2" % RATES)
    rows = []
    for line in text[a:].split("\n")[1:]:
        if line.startswith("|"):
            rows.append(line)
        elif rows:
            break
    if len(rows) < 3:
        raise SystemExit("gaps.py: Section 4.2 of %s no longer opens with its table" % RATES)
    return rows


def live_questions():
    """The questions still open, each with what it needs, what would close it and its steps."""
    import questions
    needs = {fm["id"]: atoms.aslist(fm, "needs") for _, fm, _ in atoms.load("questions") if fm}
    return sorted((dict(q, needs=needs[q["id"]]) for q in questions.load()
                   if q["status"] in ("open", "proposed")), key=lambda q: natural(q["id"]))


def first_need(q):
    return next((n for n in NEED_ORDER if n in q["needs"]), "data")


def unconfirmed(kind):
    """Records of one kind whose statement was not found whole in what was read: (id, name, mark, note)."""
    rows = []
    for _, fm, body in atoms.load(atoms.STATEMENT_FOLDER[kind]):
        if not fm or fm.get("statement") == "found":
            continue
        if kind == "clue":
            name = atoms.section(body, "What was observed")
        else:
            name = str(fm.get("entity") or fm.get("name") or "")
        rows.append((str(fm["id"]), name, fm.get("statement", ""),
                     atoms.section(body, atoms.STATEMENT_SECTION)))
    return sorted(rows, key=lambda r: natural(r[0]))


def open_texts():
    """Each source cited by a clue or a register record, by whether its full text is open: (date, {state: keys})."""
    sys.path.insert(0, os.path.join(ROOT, "analysis"))
    import open_fulltext_survey as survey
    if not os.path.isfile(survey.ANSWERS):
        raise SystemExit("gaps.py: %s is missing" % os.path.relpath(survey.ANSWERS, ROOT))
    data = json.load(io.open(survey.ANSWERS, encoding="utf-8"))
    tally = {}
    for key in survey.cited():
        tally.setdefault(survey.classify(data["answers"].get(key)), []).append(key)
    return data["asked_on"], {k: sorted(v) for k, v in tally.items()}


def enders():
    """For each kind that carries an argument: how many of its records say what would end them."""
    out = []
    for words, folder in (("clues", "claims"), ("threads", "threads"),
                          ("conjectures", "conjectures"), ("register records", "register")):
        recs = [body for _, fm, body in atoms.load(folder) if fm]
        out.append((words, len(recs),
                    sum(1 for body in recs if any(h in ENDERS for h in atoms.section_names(body)))))
    return out


def forecasts(live):
    sys.path.insert(0, os.path.join(ROOT, "analysis"))
    import forecasts as fc
    table = fc.load()
    ids = [q["id"] for q in live]
    scored = sorted((q for q, (_, branches) in table.items() if any(b[4] for b in branches)), key=natural)
    return ([q for q in ids if q in table], [q for q in ids if q not in table], scored,
            os.path.relpath(os.path.dirname(fc.FILE), ROOT).replace(os.sep, "/") + "/")


def precision():
    rows = atoms.load_precision()
    problems = atoms.precision_problems(rows)
    if problems:
        raise SystemExit("gaps.py: manuscript/PRECISION.json is not sound, and nothing is rendered from it:\n  "
                         + "\n  ".join(problems))
    return rows


def render():
    import assemble
    import refs
    live = live_questions()
    leads = not_shown()
    rates = rates_never_measured()
    marks = {kind: atoms.statement_tally(kind)[0] for kind in ("clue", "record", "entity")}
    lists = {kind: unconfirmed(kind) for kind in ("clue", "record", "entity")}
    asked_on, texts = open_texts()
    cited_n = sum(len(v) for v in texts.values())
    numbers = atoms.load_numbers()
    ends = enders()
    with_fc, without_fc, scored, fc_file = forecasts(live)
    prec = precision()
    bib = refs.load_bib()

    by_need = {n: [q for q in live if first_need(q) == n] for n in NEED_ORDER}
    open_steps = sum(1 for q in live for done, _ in q["steps"] if not done)
    all_steps = sum(len(q["steps"]) for q in live)
    hands = [q for q in live if set(q["needs"]) & {"laboratory", "field"}]
    data_only = [q for q in live if q["needs"] == ["data"]]
    looked = {v: sum(1 for r in prec if r["looked_for"] == v) for v in atoms.PRECISION_LOOKED}
    met = sum(1 for r in prec if r["seen"])
    pushes = {k: sum(1 for r in prec if r["misleads"] == k) for k, _ in atoms.PRECISION_MISLEADS}

    L = ["# Evidence gaps: what is missing, and what may be less exact than it looks", "",
         "**Generated by `tools/gaps.py` from the records. Do not edit by hand; `python build.py` writes it "
         "and the validator compares it with the records.**", "",
         "This file lists what the case for the hypothesis lacks: the evidence that does not exist, the work "
         "that was never done, the sources that were not read far enough, the statements that were not found "
         "in their sources, and every way in which a study this paper leans on, or this project's own work, "
         "may have been done inexactly. It was asked for by the author on 2 December 2026 (decision D-0036).",
         "",
         "Everything here is computed from the records, with one exception that is said where it stands: "
         "the list of ways a result can be inexact (the ninth section) is kept by hand in "
         "`manuscript/PRECISION.json`, and is tied to the records by the words it quotes from them.", "",
         "**A possibility listed here is not a finding.** *Never looked for* means that nobody checked, "
         "not that the fault is there. Nothing in this file corrects anything: a gap named here is closed, "
         "if it is closed, in a pass of its own.", ""]

    # 1
    L += ["## 1. In short", "",
          "- **Nothing has been seen to arise.** Section 19.2 of the paper lists %d things its case does not "
          "show; they are quoted in the second section." % len(leads),
          "- **%d questions are open**, with %d of their %d steps not done. %d of them need a laboratory or "
          "a season in the field, which this project has not got; %d need public data alone."
          % (len(live), open_steps, all_steps, len(hands), len(data_only)),
          "- **Of %d sources cited by a clue or a register record, the full text of %d is open** at "
          "Europe PMC, which is the route this project can use; for the other %d it is not."
          % (cited_n, len(texts.get("open", [])), cited_n - len(texts.get("open", []))),
          "- **The statement was found whole in what was read of its source** for %d of %d clues, %d of %d "
          "register records and %d of %d entries of the index of objects."
          % tuple(x for kind in ("clue", "record", "entity")
                  for x in (marks[kind].get("found", 0), sum(marks[kind].values()))),
          "- **What would end a claim is written down** for "
          + ", ".join("%d of %d %s" % (n, total, words) for words, total, n in ends) + ".",
          "- **%d ways in which a result can be inexact are listed.** Across the sources of this paper, "
          "%d were never looked for, %d were looked for in part and %d throughout. For %d of them a case "
          "is already on record in this repository."
          % (len(prec), looked["never"], looked["in part"], looked["throughout"], met),
          ""]

    # 2
    L += ["## 2. What the paper itself says its case does not show", "",
          "The opening sentence of each paragraph of Section 19.2 (`%s`), as it stands there. The paragraphs "
          "say more." % LIMITS, ""]
    L += ["%d. %s" % (i, lead) for i, lead in enumerate(leads, 1)]
    L += ["", "### How far the register reaches", "",
          "The records of the register of entities of undemonstrated descent, by which meaning of *new* each "
          "reaches. It is the paper's own table, rendered here from the same records.", "",
          assemble.render_novelty(), ""]
    L += ["### The rates that were never measured", "",
          "The table of Section 4.2 (`%s`), as it stands there." % RATES, ""] + rates + [""]

    # 3
    L += ["## 3. Work never performed", "",
          "The %d open questions, by the first thing each needs. A question is listed once, under what is "
          "furthest from this project's reach. For each: what would close it, and the steps not done. "
          "`OPEN_QUESTIONS.md` holds the same questions in the order of their numbers, with the steps done."
          % len(live), "",
          "| Needs | Meaning | Questions | Steps not done |", "| --- | --- | --- | --- |"]
    gloss = dict(atoms.NEEDS_GLOSS)
    for need in NEED_ORDER:
        L.append("| %s | %s | %d | %d |" % (need, gloss[need], len(by_need[need]),
                                            sum(1 for q in by_need[need] for d, _ in q["steps"] if not d)))
    L.append("")
    for need in NEED_ORDER:
        if not by_need[need]:
            continue
        L += ["### Needs %s: %s" % (need, gloss[need]), ""]
        for q in by_need[need]:
            also = [n for n in q["needs"] if n != need]
            L.append("**%s. %s**%s" % (q["id"], q["title"].strip('"'),
                                       " (also needs %s)" % ", ".join(also) if also else ""))
            L.append("")
            if q["closes"]:
                L.append("- Closes when: " + plain(q["closes"], 360))
            todo = [t for done, t in q["steps"] if not done]
            if todo:
                L.append("- Not done:")
                L += ["  - " + plain(t, 260) for t in todo]
            elif q["steps"]:
                L.append("- Every step written for it is done, and it is not closed.")
            else:
                L.append("- No step has been written for it.")
            L.append("")

    # 4
    L += ["## 4. Sources not read in full", "",
          "How far the best source under each clue was read (the table of Section 19.2a):", "",
          assemble.render_provenance(), "",
          "Whether the full text of each of the %d sources cited by a clue or a register record is open, "
          "as Europe PMC answered on %s (`analysis/open_fulltext_survey.py`):" % (cited_n, asked_on), "",
          "| Europe PMC says | Sources |", "| --- | --- |"]
    for state in ("open", "in PMC, not open", "not in PMC", "no record", "not asked", "error"):
        L.append("| %s | %d |" % (state, len(texts.get(state, []))))
    closed = sorted(k for state, keys in texts.items() if state != "open" for k in keys)
    L += ["", "The %d that are not open, by their keys in `references.bib`: %s." % (
        len(closed), ", ".join("`%s`" % k for k in closed)), ""]
    no_level = sorted(k for k, rec in bib.items() if not rec.get("readinglevel"))
    L += ["Of the %d entries of the bibliography, %d say nothing of how far they were read%s" % (
        len(bib), len(no_level),
        ": " + ", ".join("`%s`" % k for k in no_level) + "." if no_level else "."), ""]

    # 5
    L += ["## 5. Statements not confirmed in their source", "",
          "Every clue, register record and entry of the index says whether its statement was found in "
          "what was read of its source (decision D-0032). *Not found* is not *false*, and *found* is not "
          "*true*: the mark says what a reader would meet in the text that was read.", "",
          "| | " + " | ".join(atoms.STATEMENT) + " |", "| --- |" + " --- |" * len(atoms.STATEMENT)]
    for kind in ("clue", "record", "entity"):
        L.append("| %s | %s |" % (KIND_WORDS[kind][1].capitalize(),
                                  " | ".join(str(marks[kind].get(s, 0)) for s in atoms.STATEMENT)))
    L.append("")
    for kind in ("clue", "record", "entity"):
        L += ["### The %d %s not found whole" % (len(lists[kind]), KIND_WORDS[kind][1]), ""]
        for rid, name, mark, note in lists[kind]:
            L.append("- **%s** (%s). %s" % (rid, mark, plain(name, 170)))
            if note:
                L.append("  - Against the source: " + plain(note, 420))
        L.append("")

    # 6
    by_state = {s: [n for n in numbers if n["state"] == s] for s in atoms.STATEMENT}
    sections = sorted({n["section"] for n in numbers}, key=natural)
    L += ["## 6. Numbers in the paper's own sentences", "",
          "A sentence in a section is not a record, so no field reaches the numbers it states. "
          "`manuscript/NUMBERS.json` lists them for %d sections (%s): %d numbers, %s. **The numbers of every "
          "other section were never listed**, and a number added to the prose and left out of that file is "
          "not caught." % (len(sections), ", ".join(sections), len(numbers),
                           ", ".join("%d %s" % (len(by_state[s]), s) for s in atoms.STATEMENT)), ""]
    for n in sorted((n for n in numbers if n["state"] != "found"), key=lambda n: natural(n["id"])):
        L.append("- **%s**, Section %s (%s): %s" % (n["id"], n["section"], n["state"], plain(n["text"], 160)))
        L.append("  - " + plain(n["note"], 420))
    L.append("")

    # 7
    L += ["## 7. What would end a claim", "",
          "A record says what would end it if it has a section headed %s." % " or ".join(
              "*%s*" % h for h in ENDERS), "",
          "| Kind | Records | Say what would end them |", "| --- | --- | --- |"]
    L += ["| %s | %d | %d |" % (words.capitalize(), total, n) for words, total, n in ends]
    L += ["", "The clues carry the argument and the threads are its lines, and neither says what would end "
              "it. Question Q-030 has held this since version 4.6.", ""]

    # 8
    L += ["## 8. Predictions", "",
          "Forecasts were written for %d of the %d open questions (`%s`), by the party that argues the "
          "hypothesis.%s %s"
          % (len(with_fc), len(live), fc_file,
             " The open questions with none: %s." % ", ".join(without_fc) if without_fc else "",
             "An outcome has been recorded against the forecast of %d question%s%s, so how good the "
             "forecasts are is %s."
             % (len(scored), "" if len(scored) == 1 else "s",
                ": " + ", ".join(scored) if scored else "",
                "known for those and no others" if scored else "not yet known for any of them")),
          "",
          "The questions of the functional-memory track are not among them and have no forecast.", ""]

    # 9
    L += ["## 9. Ways a result can be inexact, and whether each was looked for", "",
          "**This list is kept by hand** (`manuscript/PRECISION.json`, %d entries), because no record holds "
          "it. It runs from the taking of a sample to this project's own reasoning. For each way: what can "
          "go wrong; which way it would push this paper's reading if it were there and nobody noticed; the "
          "cases of it already on record in this repository, each quoted from the file named, with the "
          "quotation checked by the build; whether the sources of this paper were ever looked through for "
          "it; and what would check it." % len(prec), "",
          "*Never* means that no pass of this project went through its sources asking that question. It "
          "does not mean the fault is present, and a case on record does not mean it is common.", "",
          "| Where the inexactness enters | Ways | With a case on record here | Never looked for |",
          "| --- | --- | --- | --- |"]
    for stage, label in atoms.PRECISION_STAGE:
        rows = [r for r in prec if r["stage"] == stage]
        L.append("| %s | %d | %d | %d |" % (label, len(rows), sum(1 for r in rows if r["seen"]),
                                            sum(1 for r in rows if r["looked_for"] == "never")))
    L += ["| **All** | **%d** | **%d** | **%d** |" % (len(prec), met, looked["never"]), "",
          "If present and unnoticed, %d of them would push the reading %s, %d %s and %d %s."
          % tuple(x for k, words in atoms.PRECISION_MISLEADS for x in (pushes[k], words)), ""]
    push = dict(atoms.PRECISION_MISLEADS)
    number = 0
    for stage, label in atoms.PRECISION_STAGE:
        rows = [r for r in prec if r["stage"] == stage]
        if not rows:
            continue
        L += ["### %s" % label, ""]
        for r in rows:
            number += 1
            L.append("**%d. %s** · `%s`" % (number, r["title"], r["key"]))
            L += ["", r["what"], ""]
            L.append("- Would push the reading: %s." % push[r["misleads"]])
            if r["seen"]:
                L.append("- On record here:")
                L += ["  - %s `%s`: \"%s\"" % (s["says"], s["file"], s["phrase"]) for s in r["seen"]]
            else:
                L.append("- On record here: no case.")
            L.append("- Looked for across the sources: %s.%s"
                     % (r["looked_for"], " " + r["how"] if r["how"] else ""))
            L.append("- What would check it: %s Needs %s." % (r["would_check"], ", ".join(r["needs"])))
            L.append("")

    # 10
    L += ["## 10. What this file does not hold", "",
          "- **It is a list of what this project knows it lacks.** A gap nobody here has thought of is not "
          "in it, and the ninth section is as complete as its one reader could make it.",
          "- **The ninth section is tied to the records in one direction.** Every case it quotes must stand "
          "in the file it names. A case in the records that the list does not quote is not caught.",
          "- **It does not weigh.** It does not say which gap matters most to the argument; the grades of "
          "the clues and the levels of the register do that, in the paper.",
          "- **It does not hold the functional-memory track**, whose questions are listed by "
          "`python life.py work --fm`.",
          "- **It does not hold the working list.** What is owed pass by pass is the task records in "
          "`tasks/`, listed in `TODO.md` (generated); what was never done is still not a kind of record "
          "in this repository (question Q-030).", ""]
    return "\n".join(L).rstrip() + "\n"


def main():
    text = render()
    if "--stdout" in sys.argv:
        sys.stdout.write(text)
        return 0
    atoms.write_text(OUT, text)
    prec = atoms.load_precision()
    print("wrote EVIDENCE_GAPS.md: %d open questions, %d ways a result can be inexact, %d of them never "
          "looked for" % (len(live_questions()), len(prec),
                          sum(1 for r in prec if r["looked_for"] == "never")))
    return 0


if __name__ == "__main__":
    sys.exit(main())
