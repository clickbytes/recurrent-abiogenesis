"""A blind sheet for a second reader of the register (version 5.67).

The register has been graded by one party, the authors, since version 1.7, which recommended an independent second grading and never got
one (decision 9 of the author's list). Every count derived from the register, and Figure 8, is therefore self-assessment. This module
writes the sheet a second reader would fill in, from the records and from nothing else, so that it cannot drift from them.

**Blind means the sheet does not carry the records' own level, novelty or statement mark,** and a test fails if it does. `key()` writes
the authors' own grading beside the same ids, to be read only after the sheet has come back.

The definitions are read from the manuscript where they are made, not copied: the four claims of Section 1.4, the four meanings of new
in the same section, and the signature table of Supplement D.1. If a definition cannot be found the module raises, rather than print a
sheet with a hole in it.
"""
import glob
import hashlib
import os
import re

import atoms
import refs

ROOT = atoms.ROOT
NOVELTY = ("science", "state", "unit", "strong", "undetermined")


def _manuscript(prefix):
    return atoms.read_text(glob.glob(os.path.join(ROOT, "manuscript", prefix + "*.md"))[0])


def _supplement(prefix):
    return atoms.read_text(glob.glob(os.path.join(ROOT, "manuscript", "supplements", prefix + "*.md"))[0])


def levels():
    """The four claims of Section 1.4, as (number, name, sentence)."""
    text = _manuscript("01-")
    start = text.index("**Four claims, four standards.**")
    found = re.findall(r"^([1-4])\. \*\*(.+?)\*\* (.+)$", text[start:start + 2500], re.M)
    if len(found) != 4:
        raise SystemExit("grader: found %d of the four levels in Section 1.4" % len(found))
    return found


def meanings():
    """The four meanings of new in Section 1.4, as (name, sentence-of-definition)."""
    text = _manuscript("01-")
    para = [p for p in text.split("\n") if p.startswith("A second distinction cuts across this one")][0]
    out = []
    for name in ("New to science", "A new heritable state or variant", "A new unit of propagation or integration", "Abiogenesis in the strong sense"):
        m = re.search(r"\*\*%s:\*\* (.+?)(?= \*\*|\Z)" % re.escape(name), para)
        if not m:
            raise SystemExit("grader: the meaning %r is not in Section 1.4" % name)
        sentence = re.split(r" Conflating these four", m.group(1))[0].strip()
        out.append((name, sentence[0].upper() + sentence[1:]))
    return out


def signatures():
    """The signature table of Supplement D.1, as {code: (name, what counts)}."""
    text = _supplement("D-")
    found = re.findall(r"^\| ([A-Z]{2}) \| ([^|]+?) \| ([^|]+?) \|$", text, re.M)
    if len(found) < 8:
        raise SystemExit("grader: found %d signatures in Supplement D.1" % len(found))
    return {c: (n, w) for c, n, w in found}


def _sections(body):
    return {name: atoms.section(body, name) for name in atoms.section_names(body)}


def sheet(records=None, bib=None):
    records = records if records is not None else atoms.load("register")
    bib = bib if bib is not None else refs.load_bib()
    sig = signatures()
    out = ["# A second reading of the register", ""]
    out += ["You are asked to read %d entries that the authors of this paper graded themselves, and to grade them again without seeing the grade. "
            "Please judge **only from the sources named under each entry**, and write down where a source does not say what the entry needs. "
            "*Not stated in the source* is a good answer and is more useful than a guess." % len(records), ""]
    out += ["## The four levels, from Section 1.4", ""]
    for n, name, sentence in levels():
        out.append("- **%s. %s** %s" % (n, name, sentence))
    out += ["- **2-3** if you cannot tell the second from the third.", "- **N** if the sources do not let you decide.", ""]
    out += ["## The four meanings of *new*, from Section 1.4", ""]
    for name, sentence in meanings():
        out.append("- **%s.** %s" % (name, sentence))
    out += ["", "Write one of: `science`, `state`, `unit`, `strong`, or `undetermined` if the sources do not let you say which of the four an entry reaches.", ""]
    out += ["## The signatures, from Supplement D.1", ""]
    for code, (name, what) in sig.items():
        out.append("- **%s** %s: %s" % (code, name, what))
    out.append("")
    for path, fm, body in sorted(records, key=lambda r: r[1]["id"]):
        secs = _sections(body)
        out += ["## %s: %s" % (fm["id"], fm["entity"]), ""]
        out.append("- **Size:** %s" % (atoms.one_line(secs.get("Size", ""), 200) or "not stated"))
        out.append("- **Found:** %s" % fm.get("origin", "not stated"))
        sigs = atoms.aslist(fm, "signatures")
        out.append("- **Signatures the authors claim:** %s" % (", ".join(sigs) if sigs else "none"))
        out.append("- **Sources named, and how far the authors read each:**")
        cited = atoms.aslist(fm, "cites")
        if not cited:
            out.append("  - none: **the authors cite nothing for this entry.**")
        for key in cited:
            rec = bib.get(key, {})
            ident = ("doi:" + rec["doi"]) if rec.get("doi") else (("PMID " + rec["pmid"]) if rec.get("pmid") else "no identifier")
            out.append("  - `%s`: %s (%s), %s, read as **%s**" % (key, rec.get("title", "no title held"), rec.get("year", "?"), ident, rec.get("readinglevel", "not recorded")))
        out += ["- **Your level (1, 2, 2-3, 3, 4 or N):** ________",
                "- **Your meaning of *new*:** ________",
                "- **Which signatures the sources support:** ________",
                "- **What the sources do not say that the entry needs:** ________", ""]
    return "\n".join(out) + "\n"


def key(records=None):
    """The authors' own grading, to be read after the sheet has come back."""
    records = records if records is not None else atoms.load("register")
    out = ["# The authors' own grading of the register (do not show before the sheet is back)", "",
           "| Id | Entity | Level | Meaning of new | Signatures |", "| --- | --- | --- | --- | --- |"]
    for path, fm, body in sorted(records, key=lambda r: r[1]["id"]):
        out.append("| %s | %s | %s | %s | %s |" % (fm["id"], fm["entity"], fm["level"], fm["novelty"], ", ".join(atoms.aslist(fm, "signatures"))))
    return "\n".join(out) + "\n"


WORKSHEET_PATH = os.path.join("review", "steps", "worksheet.md")
STEPS_KEY_PATH = os.path.join("review", "steps-author-key.md")


def _table_rows(table, columns):
    """Split the repository's Q-036 tables, omitting blank group-heading rows."""
    for line in table.splitlines()[2:]:
        cells = tuple(cell.strip() for cell in line.strip("|").split("|"))
        if len(cells) != columns:
            raise SystemExit("steps grader: malformed table row: " + line)
        if any(cells[1:]):
            yield cells


def steps_cases():
    """Use the exact table rendered in the article. Join Q-036's source and key inputs by name."""
    from assemble import TABLE_MARKER, render_record_table

    section = atoms.read_text(os.path.join(ROOT, "manuscript", "companion", "02-the-candidates.md"))
    markers = TABLE_MARKER.findall(section)
    if len(markers) != 1 or markers[0][0] != "Q-036":
        raise SystemExit("steps grader: expected one Q-036 table in the article's case section")
    qid, number, heading = markers[0]
    article_rows = list(_table_rows(render_record_table(qid, int(number), heading), 7))
    inputs = list(_table_rows(render_record_table(qid, 1, "Blind review inputs"), 6))
    names = [row[0] for row in article_rows]
    by_name = {row[0]: row[1:] for row in inputs}
    if len(names) != 16 or len(set(names)) != 16:
        raise SystemExit("steps grader: expected exactly 16 unique cases in the article table")
    if len(inputs) != len(by_name) or set(by_name) != set(names):
        raise SystemExit("steps grader: review inputs do not match the article's case list")

    out = []
    for name, *_, entry, _refs in article_rows:
        sources, unit, stage, evidence, missing = by_name[name]
        if not re.fullmatch(r"\[[^\]\n]+\]\(https?://[^)\s]+\)(?:, \[[^\]\n]+\]\(https?://[^)\s]+\))*", sources):
            raise SystemExit("steps grader: expected primary-source links for " + name)
        if not all((unit, stage, entry, evidence, missing)):
            raise SystemExit("steps grader: incomplete author key for " + name)
        out.append((name, sources, unit, stage, entry, evidence, missing))
    return out


def steps_revision():
    """Identify the exact assembled manuscript independently of checkout or line endings."""
    from assemble import assemble

    article, _, _ = assemble(os.path.join("manuscript", "companion"))
    return "Article SHA-256: " + hashlib.sha256(article.encode("utf-8")).hexdigest()


def steps_sheet(cases=None):
    """Return a standalone reviewer copy. Only case names and source links are carried over."""
    cases = steps_cases() if cases is None else cases
    out = [
        "# Independent review worksheet · Steps towards life",
        "",
        steps_revision(), "",
        "Read the primary sources listed for each of the 16 cases and complete the four fields. "
        "Cite the figure, table or passage that supports your judgement. If you cannot access a source, "
        "or a measurement is not reported, say so. Distinguish an unmeasured result from a measured negative.",
        "",
        "## Definitions",
        "",
        "- **Formation** means a structure forms without a parent of its kind. Note whether it formed in "
        "nature, was made by an experimenter, or was produced by known life.",
        "- **Maintenance** means a property persists through measured replacement of the material of the unit. "
        "Compare how long the property lasts with how long the material stays. A value near one is retention, "
        "not evidence that the property outlasts the material.",
        "- **Heredity** means a difference is rebuilt in new material in descendants. Compare resemblance "
        "with distance back to a shared ancestor and test what persists beyond what was physically carried over. "
        "A single division or resemblance immediately after a transfer does not distinguish carriage from heredity.",
        "- **Lineage** means repeated reproduction with descent. Note whose lineage it is if the state or "
        "structure belongs to an existing organism.",
        "",
        "State what was actually observed (for example one tracked object, a population in a vial, or a well). "
        "Do not give an individual object credit for a vessel-level result. An object qualifies for listing by "
        "parent-free formation. A unit, including a population, may qualify as a candidate by quantified "
        "maintenance or heredity. A candidate for a beginning requires both strong forms in one experiment on "
        "the same object, with its own boundary and division. That classification alone does not establish an "
        "origin independent of life.",
        "",
    ]
    for i, (name, sources, *_author_key) in enumerate(cases, 1):
        out += [
            "## %02d. %s" % (i, name), "",
            "Sources: " + sources, "",
            "- Observation unit: ____________________",
            "- Stage assessment (including weak form or not demonstrated where appropriate): ____________________",
            "- Justification and source location: ____________________",
            "- Missing measurement for the next step: ____________________", "",
        ]
    return "\n".join(out).rstrip() + "\n"


def steps_key(cases=None):
    """Return the author-only comparison. Never include it in the reviewer handoff."""
    cases = steps_cases() if cases is None else cases
    out = [
        "# Author key · Steps towards life",
        "",
        steps_revision(), "",
        "Keep separate from the independent worksheet until the reviewer has returned their assessment. "
        "These are the authors' readings of Q-036, not independent review results.",
        "",
        "| ID | Case | Observation unit | Stage assessment | By the article's entry rule | Justification and source location | Missing measurement for the next step |",
        "| --- | --- | --- | --- | --- | --- | --- |",
    ]
    for i, (name, _sources, unit, stage, entry, evidence, missing) in enumerate(cases, 1):
        out.append("| %02d | %s | %s | %s | %s | %s | %s |" % (i, name, unit, stage, entry, evidence, missing))
    return "\n".join(out) + "\n"


def write_steps():
    cases = steps_cases()
    for rel, content in ((WORKSHEET_PATH, steps_sheet(cases)), (STEPS_KEY_PATH, steps_key(cases))):
        path = os.path.join(ROOT, rel)
        os.makedirs(os.path.dirname(path), exist_ok=True)
        atoms.write_text(path, content)
