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

Standard library only. Reads the abstracts kept under sources/abstracts/, the full texts kept under
sources/fulltext/ (from version 5.203, task T-0342: until then a figure that stood in a full text held
here was reported as held nowhere) and the reading levels and annotations of references.bib, through
the same parsers the build uses.
"""
import html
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
# the number of a question, a decision or a task, and the small integers of ordinary prose. The task
# was added in version 5.203: tasks became records in version 5.200, clues began to name them, and
# five clues were listed for a figure that was the number of a task.
SKIP_BEFORE = re.compile(r"(?:clue|section|supplement|version|figure|line|q-|w|d-|t-|step)\s*$", re.I)
SMALL = 12


def squash(text):
    return " ".join(re.sub(r"<[^>]+>", "", text or "").split())


def plain_of_fulltext(raw):
    """A full text as it is kept, XML or plain, made into running text. A tag becomes a space and is not
    simply dropped: two cells of a table that stand side by side must not read as one figure."""
    return " ".join(html.unescape(re.sub(r"<[^>]+>", " ", raw or "")).split())


def full_texts(root, keys):
    """The files of sources/fulltext/, by the bibliography key their name begins with: KEY-anything.xml or
    KEY-anything.txt. A file whose name begins with no key of the bibliography is not taken for a source."""
    out, folder = {}, os.path.join(root, "sources", "fulltext")
    if not os.path.isdir(folder):
        return out
    for name in sorted(os.listdir(folder)):
        key = name.split("-", 1)[0]
        if "-" not in name or not name.lower().endswith((".xml", ".txt")) or key not in keys:
            continue
        with io.open(os.path.join(folder, name), encoding="utf-8", errors="replace") as fh:
            out.setdefault(key, []).append(plain_of_fulltext(fh.read()))
    return out


def abstracts_in(node, bib, out):
    """Every abstract a saved file holds under a key of the bibliography, at whatever depth the file puts it.

    Until version 5.203 only a file whose top level was keyed by the bibliography was read, so an abstract saved
    one level down, under the name of the service it came from, was held and not seen: clue 1.2 was listed for a
    figure that stands in such an abstract."""
    if isinstance(node, dict):
        for key, v in node.items():
            if key in bib and isinstance(v, dict) and isinstance(v.get("abstract"), str) and v["abstract"]:
                title = v.get("title") if isinstance(v.get("title"), str) else ""
                out.setdefault(key, []).append(squash(v["abstract"] + " " + title))
            else:
                abstracts_in(v, bib, out)
    elif isinstance(node, list):
        for v in node:
            abstracts_in(v, bib, out)


def held_texts(root=ROOT, bib=None, fulltext=True):
    """Every text of a source this repository holds, by bibliography key."""
    out = {}
    bib = refs.load_bib() if bib is None else bib
    folder = os.path.join(root, "sources", "abstracts")
    for name in sorted(os.listdir(folder)):
        if not name.endswith(".json"):
            continue
        abstracts_in(json.load(io.open(os.path.join(folder, name), encoding="utf-8")), bib, out)
    # what the bibliography records as read, in its annotation, is also text this repository holds
    for key, rec in bib.items():
        if rec.get("annotation"):
            out.setdefault(key, []).append(squash(rec["annotation"]))
    if fulltext:
        for key, texts in full_texts(root, bib).items():
            out.setdefault(key, []).extend(texts)
    return {k: " ".join(v) for k, v in out.items()}


def numbers_of(text):
    """The figures a clue states, as they are written, with the trivial ones left out."""
    out = []
    for m in NUMBER.finditer(text):
        before = text[max(0, m.start() - 12):m.start()]
        if SKIP_BEFORE.search(before):
            continue
        raw = m.group(1).rstrip(",")  # a comma that ends a clause is not part of the figure
        plain = raw.replace(",", "")
        try:
            if "." not in plain and int(plain) <= SMALL and not m.group(2):
                continue
        except ValueError:
            continue
        out.append(raw + (" " + m.group(2) if m.group(2) else ""))
    return out


def present(number, text):
    """Is this figure in that text, written with group separators, without them, or with a space between the
    groups, as some journals print 60 000? The texts are squashed, so any space of the source is one plain space."""
    raw = number.split()[0]
    grouped = "{:,}".format(int(raw.replace(",", ""))) if raw.replace(",", "").isdigit() else raw
    forms = {raw, raw.replace(",", ""), grouped}
    if "," in grouped and "." not in grouped:
        forms.add(grouped.replace(",", " "))
    for form in forms:
        if form and form in text:
            return True
    return False


def report():
    bib = refs.load_bib()
    held = held_texts(bib=bib)
    in_full = full_texts(ROOT, bib)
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
    print("%d of those %d quote at least one figure that is in no text held" % (offenders, with_text))
    print("Texts held: of %d sources with any text, %d have a full text under sources/fulltext/, which is read "
          "from version 5.203\n" % (len(held), len(in_full)))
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
          "present may still be wrong. **A full text is held here as a file only where its licence "
          "lets it be kept** (sources/fulltext/, which this pass reads from version 5.203). One that "
          "was read and not kept, because it is closed or under a licence for reading only, is "
          "outside this pass, so a figure this project read there and quoted into the clue shows up "
          "as missing unless the annotation happens to quote it too. The annotations of "
          "references.bib count as text held, because they quote what was read. A figure the source "
          "writes as a power of ten is not matched; one it writes with a space between its groups of "
          "digits is, from version 5.203. A figure is matched wherever its digits stand, also inside a "
          "longer number, so a short figure can be found where the source does not state it (task T-0352). "
          "Only the clue's `What was observed` section is scanned, so a figure stated elsewhere in a "
          "clue is not seen; and a figure this paper computed itself counts as missing, correctly, "
          "because it is in no source.")
    return 0


def _constructed_folder():
    """A source whose abstract lacks a figure that its full text holds, in a folder of its own. Returns what
    held_texts gives with the full texts read and without them, and what a file of no known key gives."""
    import tempfile
    with tempfile.TemporaryDirectory() as root:
        os.makedirs(os.path.join(root, "sources", "abstracts"))
        os.makedirs(os.path.join(root, "sources", "fulltext"))
        with io.open(os.path.join(root, "sources", "abstracts", "made-up.json"), "w", encoding="utf-8") as fh:
            json.dump({"madeup2001": {"title": "A constructed title", "abstract": "Many species were found."}}, fh)
        with io.open(os.path.join(root, "sources", "abstracts", "made-up-nested.json"), "w", encoding="utf-8") as fh:
            json.dump({"a service": {"madeup2001": {"title": "A constructed title", "abstract": "Of 4,321 cells."},
                                     "nokey1999": {"abstract": "9,876 of another work."}}}, fh)
        with io.open(os.path.join(root, "sources", "fulltext", "madeup2001-PMC0.xml"), "w", encoding="utf-8") as fh:
            fh.write("<article><p>We identified <b>161,979</b> species.</p>"
                     "<table><tr><td>12</td><td>34</td></tr></table></article>")
        with io.open(os.path.join(root, "sources", "fulltext", "stranger-PMC1.xml"), "w", encoding="utf-8") as fh:
            fh.write("<article><p>777,777 of another work.</p></article>")
        bib = {"madeup2001": {}}
        return held_texts(root, bib), held_texts(root, bib, fulltext=False)


def self_test():
    """Constructed cases, labelled as such."""
    with_full, without_full = _constructed_folder()
    checks = [
        ("a figure that stands only in a full text held is found there",
         present("161,979", with_full.get("madeup2001", ""))),
        ("the same figure is not found when the full texts are left unread, so the case above tests that reading",
         not present("161,979", without_full.get("madeup2001", ""))),
        ("two cells of a table side by side are not read as one figure",
         not present("1234", with_full.get("madeup2001", ""))),
        ("a file whose name begins with no key of the bibliography is not taken for a source",
         "stranger" not in with_full and not any("777,777" in t for t in with_full.values())),
        ("a plain figure is found", numbers_of("about 161,979 species") == ["161,979"]),
        ("a percentage keeps its sign", numbers_of("in 7% of samples") == ["7 %"]),
        ("a small integer is left out", numbers_of("three segments and 4 parts") == []),
        ("a section number is left out", numbers_of("Section 25.2 and version 5.31") == []),
        ("the number of a task, a question or a decision is left out",
         numbers_of("owed as task T-0336, see Q-045 and D-0032") == []),
        ("a comma that ends a clause is not part of the figure", numbers_of("of 60,000, as said") == ["60,000"]),
        ("a decimal is kept", numbers_of("at 0.48 micromolar") == ["0.48"]),
        ("a figure written with separators is found without them",
         present("161,979", "we identified 161979 potential species")),
        ("a figure written without separators is found with them",
         present("161979", "we identified 161,979 potential species")),
        ("a figure that is absent is reported absent",
         not present("180,571", "we identified 161,979 potential species")),
        ("an abstract saved one level down in its file, under a key of the bibliography, is read",
         present("4,321", without_full.get("madeup2001", ""))),
        ("an abstract under a name that is no key of the bibliography is not taken for a source",
         "nokey1999" not in with_full and not any("9,876" in t for t in with_full.values())),
        ("a figure the source prints with a space between its groups of digits is found",
         present("60,000", "samples from 40 000, 50 000 and 60 000 generations")),
        ("two numbers that merely stand near each other are not read as one figure with a space in it",
         not present("60,000", "of 60 and 000 more")),
    ]
    bad = [name for name, ok in checks if not ok]
    for name, ok in checks:
        print("%-5s synthetic: %s" % ("ok" if ok else "FAIL", name))
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(self_test() if "--self-test" in sys.argv else report())
