#!/usr/bin/env python3
"""Which numbers in a clue are absent from the text this repository holds of its sources?

A pass of this kind was run in version 5.11 and found that of 22 clues quoting numbers whose
abstracts were held, 15 quoted at least one number not in the abstract. Its output stayed in a
scratch directory and was never saved, so the result could not be acted on and the pass had to be
run again. This is that pass, written down.

It is a generator of corrections owed, not a judgement. A number absent from an abstract may stand
in the full text; a number present may still be wrong. What the pass gives is the list to read.

    python analysis/clue_numbers.py              the report
    python analysis/clue_numbers.py --self-test  constructed cases, labelled as such

Standard library only. Reads the abstracts kept under sources/abstracts/ and the reading levels and
annotations of references.bib, through the same parsers the build uses.
"""
import io
import json
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "tools"))
import atoms  # noqa: E402
import refs  # noqa: E402

# A numeral as a reader meets it: digits, with group separators, a decimal point, a percent sign or
# a power of ten. Years are left in, because a year is a figure a clue can get wrong.
NUMBER = re.compile(r"(?<![\w.])(\d[\d,]*(?:\.\d+)?)\s*(%|percent|per cent)?")
# What is not a figure taken from a source: the clue's own identifier, section and version numbers,
# and the small integers of ordinary prose.
SKIP_BEFORE = re.compile(r"(?:clue|section|supplement|version|figure|line|q-|w|d-|step)\s*$", re.I)
SMALL = 12


def squash(text):
    return " ".join(re.sub(r"<[^>]+>", "", text or "").split())


def held_texts():
    """Every text of a source this repository holds, by bibliography key."""
    out = {}
    folder = os.path.join(ROOT, "sources", "abstracts")
    for name in sorted(os.listdir(folder)):
        if not name.endswith(".json"):
            continue
        for key, v in json.load(io.open(os.path.join(folder, name), encoding="utf-8")).items():
            if isinstance(v, dict) and v.get("abstract"):
                out.setdefault(key, []).append(squash(v["abstract"] + " " + (v.get("title") or "")))
    # what the bibliography records as read, in its annotation, is also text this repository holds
    for key, rec in refs.load_bib().items():
        if rec.get("annotation"):
            out.setdefault(key, []).append(squash(rec["annotation"]))
    return {k: " ".join(v) for k, v in out.items()}


def numbers_of(text):
    """The figures a clue states, as they are written, with the trivial ones left out."""
    out = []
    for m in NUMBER.finditer(text):
        before = text[max(0, m.start() - 12):m.start()]
        if SKIP_BEFORE.search(before):
            continue
        raw = m.group(1)
        plain = raw.replace(",", "")
        try:
            if "." not in plain and int(plain) <= SMALL and not m.group(2):
                continue
        except ValueError:
            continue
        out.append(raw + (" " + m.group(2) if m.group(2) else ""))
    return out


def present(number, text):
    """Is this figure in that text, written either with group separators or without?"""
    raw = number.split()[0]
    for form in {raw, raw.replace(",", ""), "{:,}".format(int(raw.replace(",", "")))
                 if raw.replace(",", "").isdigit() else raw}:
        if form and form in text:
            return True
    return False


def report():
    held = held_texts()
    bib = refs.load_bib()
    rows, quoting, with_text, offenders = [], 0, 0, 0
    for path, fm, body in atoms.load("claims"):
        if not fm:
            continue
        said = atoms.section(body, "What was observed")
        figures = numbers_of(said)
        if not figures:
            continue
        quoting += 1
        keys = atoms.aslist(fm, "cites")
        texts = " ".join(held.get(k, "") for k in keys)
        if not texts:
            rows.append((fm["id"], fm["certainty"] + fm["discriminates"], fm.get("statement", ""),
                         figures, [], "no text of any source is held"))
            continue
        with_text += 1
        missing = [n for n in figures if not present(n, texts)]
        if missing:
            offenders += 1
        rows.append((fm["id"], fm["certainty"] + fm["discriminates"], fm.get("statement", ""),
                     figures, missing, ", ".join(
                         "%s [%s]" % (k, (bib.get(k) or {}).get("readinglevel", "unstated"))
                         for k in keys)))
    rows.sort(key=lambda r: [int(x) for x in r[0].split(".")])
    print("%d of 81 clues quote a figure in what they say was observed; for %d of those, a text of "
          "at least one source is held" % (quoting, with_text))
    print("%d of those %d quote at least one figure that is in no text held\n" % (offenders, with_text))
    print("%-6s %-4s %-14s %s" % ("clue", "", "statement", "figures not in any text held"))
    for cid, grade, state, figures, missing, where in rows:
        if missing:
            print("%-6s %-4s %-14s %s" % (cid, grade, state, ", ".join(missing)))
            print("%-27s of %s | %s" % ("", ", ".join(figures), where))
    print("\nClues quoting a figure for which no text of any source is held:")
    for cid, grade, state, figures, missing, where in rows:
        if where == "no text of any source is held":
            print("  %-6s %-4s %-14s %s" % (cid, grade, state, ", ".join(figures)))
    print("\nWhat this does not say, and one false positive it cannot avoid. A figure absent from "
          "an abstract may stand in the full text, which is what most of these are; a figure "
          "present may still be wrong. **A source read in full is not held here as a file**, by the "
          "rule that paywalled texts do not enter the repository and by the practice of quoting "
          "what was read into the annotation instead, so a figure this project read in a full text "
          "and quoted into the clue shows up as missing unless the annotation happens to quote it "
          "too. Clues 3.3, 3.4, 6.2 and 6.6 are that case. The annotations of references.bib count "
          "as text held, because they quote what was read. Only the clue's `What was observed` "
          "section is scanned, so a figure stated elsewhere in a clue is not seen; and a figure "
          "this paper computed itself counts as missing, correctly, because it is in no source.")
    return 0


def self_test():
    """Constructed cases, labelled as such."""
    checks = [
        ("a plain figure is found", numbers_of("about 161,979 species") == ["161,979"]),
        ("a percentage keeps its sign", numbers_of("in 7% of samples") == ["7 %"]),
        ("a small integer is left out", numbers_of("three segments and 4 parts") == []),
        ("a section number is left out", numbers_of("Section 25.2 and version 5.31") == []),
        ("a decimal is kept", numbers_of("at 0.48 micromolar") == ["0.48"]),
        ("a figure written with separators is found without them",
         present("161,979", "we identified 161979 potential species")),
        ("a figure written without separators is found with them",
         present("161979", "we identified 161,979 potential species")),
        ("a figure that is absent is reported absent",
         not present("180,571", "we identified 161,979 potential species")),
    ]
    bad = [name for name, ok in checks if not ok]
    for name, ok in checks:
        print("%-5s synthetic: %s" % ("ok" if ok else "FAIL", name))
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(self_test() if "--self-test" in sys.argv else report())
