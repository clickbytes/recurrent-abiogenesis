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
