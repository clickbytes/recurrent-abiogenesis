#!/usr/bin/env python3
"""Migrate references.md to references.bib, and render it back.

The hand-maintained Markdown bibliography produced one dangling citation
already: a paper cited twice in the manuscript, including as a register
record, with no entry in the list. A single machine-readable source fixes
that class of error, and the Markdown becomes output rather than input.

The reading level each entry carries — full text, abstract, search
extract, secondary — is a statement about *our* work rather than about the
publication, so it goes in a non-standard `readinglevel` field and is
rendered as a parenthetical note.

Usage:
    python tools/refs.py --migrate   # references.md  -> references.bib
    python tools/refs.py --render    # references.bib -> build/references.md
    python tools/refs.py --check     # every \\cite key in the manuscript resolves
"""

import io
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

READING = [
    (r"\(full text", "full-text"),
    (r"\(abstract only", "abstract"),
    (r"\(abstract and extract", "abstract"),
    (r"\(abstract\b", "abstract"),
    (r"\(extract", "search-extract"),
    (r"secondary", "secondary"),
    (r"titles and extracts", "search-extract"),
]


def slug(text):
    text = re.sub(r"[^A-Za-z0-9]+", "", text)
    return text[:28] or "anon"


def parse_entries(md):
    """Pull one record per bullet from the Markdown bibliography."""
    out = []
    for raw in re.findall(r"^- (.+?)(?=\n- |\n#|\n\Z)", md, re.S | re.M):
        line = " ".join(raw.split())
        if not line or line.startswith("~~"):
            continue
        # A bullet with no year is a note about another entry or about this
        # repository, not a publication. Eight of those were once parsed as
        # sources; they belong in an annotation field instead.
        if not re.search(r"\((\d{4})[a-z]?\)", line):
            continue
        year = None
        m = re.search(r"\((\d{4})[a-z]?\)", line)
        if m:
            year = m.group(1)
        authors = line.split("(")[0].strip().rstrip(".").strip()
        doi = None
        m = re.search(r"(?:DOI|doi)\s*:?\s*(10\.\S+?)(?:[.,)\]]\s|\s|$)", line + " ")
        if m:
            doi = m.group(1).rstrip(".,);")
        pmid = None
        m = re.search(r"PMID\s*(\d+)", line)
        if m:
            pmid = m.group(1)
        title = None
        if year:
            rest = line.split("(%s)" % year, 1)[-1].lstrip(". ")
            title = rest.split(".")[0].strip() if rest else None
        reading = None
        low = line.lower()
        for pattern, label in READING:
            if re.search(pattern, low):
                reading = label
                break
        out.append({
            "authors": authors, "year": year, "title": title,
            "doi": doi, "pmid": pmid, "reading": reading, "raw": line,
        })
    return out


def bibkey(entry, taken):
    first = re.split(r",| and |&", entry["authors"])[0]
    first = re.sub(r"\b[A-Z]\.", "", first).strip()
    base = "%s%s" % (slug(first).lower() or "anon", entry["year"] or "nd")
    key, n = base, 1
    while key in taken:
        n += 1
        key = "%s%s" % (base, chr(ord("a") + n - 2))
    taken.add(key)
    return key


def migrate():
    md = io.open(os.path.join(ROOT, "references.md"), encoding="utf-8").read()
    entries = parse_entries(md)
    taken = set()
    lines = [
        "% references.bib — the single source of truth for this repository.",
        "% Generated once from references.md by tools/refs.py --migrate, and",
        "% maintained here since. The DOI is the key wherever one exists.",
        "%",
        "% readinglevel is a non-standard field: it records how far WE read the",
        "% source, not a property of the publication. full text | abstract |",
        "% search extract | secondary.",
        "",
    ]
    for e in entries:
        key = bibkey(e, taken)
        kind = "article" if (e["doi"] or e["year"]) else "misc"
        lines.append("@%s{%s," % (kind, key))
        if e["authors"]:
            lines.append("  author       = {%s}," % e["authors"])
        if e["title"]:
            lines.append("  title        = {%s}," % e["title"])
        if e["year"]:
            lines.append("  year         = {%s}," % e["year"])
        if e["doi"]:
            lines.append("  doi          = {%s}," % e["doi"])
        if e["pmid"]:
            lines.append("  pmid         = {%s}," % e["pmid"])
        if e["reading"]:
            lines.append("  readinglevel = {%s}," % e["reading"])
        lines.append("  note         = {%s}," % e["raw"].replace("{", "(").replace("}", ")"))
        lines.append("}")
        lines.append("")
    path = os.path.join(ROOT, "references.bib")
    io.open(path, "w", encoding="utf-8", newline="\n").write("\n".join(lines))
    have_doi = sum(1 for e in entries if e["doi"])
    have_read = sum(1 for e in entries if e["reading"])
    print("wrote references.bib: %d entries, %d with a DOI, %d with a reading level"
          % (len(entries), have_doi, have_read))
    return entries


def load_bib():
    path = os.path.join(ROOT, "references.bib")
    if not os.path.exists(path):
        return {}
    text = io.open(path, encoding="utf-8").read()
    out = {}
    for m in re.finditer(r"@\w+\{([^,]+),(.*?)\n\}", text, re.S):
        # The entry pattern consumes the newline before the closing brace, and the field
        # pattern needs one after each field, so until version 5.28 the last field of every
        # entry was dropped: 187 annotations and 49 notes. The newline is given back here.
        key, fields = m.group(1), m.group(2) + "\n"
        rec = {}
        for fm in re.finditer(r"(\w+)\s*=\s*\{(.*?)\},?\s*\n", fields, re.S):
            rec[fm.group(1)] = " ".join(fm.group(2).split())
        out[key] = rec
    return out


def render():
    bib = load_bib()
    rows = sorted(bib.items(), key=lambda kv: (kv[1].get("author", ""), kv[1].get("year", "")))
    out = ["# References", "",
           "**Generated from `references.bib` by `tools/refs.py --render`. "
           "Do not edit by hand.**", "",
           "Reading level is how far this work read the source, not a property of the "
           "publication. It is recorded for %d of the %d entries."
           % (sum(1 for _, r in rows if r.get("readinglevel")), len(rows)), ""]
    by_level = {}
    for key, rec in rows:
        by_level.setdefault(rec.get("readinglevel", "unstated"), []).append((key, rec))
    out.append("| Reading level | Entries |")
    out.append("| --- | --- |")
    # the vocabulary of tools/check.py; until version 5.21 this list spelt two
    # levels with a hyphen and 27 entries spelt without one fell out of the table
    known = ("full text", "abstract", "search extract", "secondary", "unstated")
    for level in known + tuple(sorted(set(by_level) - set(known))):
        if level in by_level:
            out.append("| `%s` | %d |" % (level, len(by_level[level])))
    out += ["", "## Entries", ""]
    for key, rec in rows:
        bits = [rec.get("note") or rec.get("title", "")]
        line = "- **`%s`** — %s" % (key, bits[0])
        if rec.get("readinglevel"):
            line += " `[%s]`" % rec["readinglevel"]
        out.append(line)
    path = os.path.join(ROOT, "build", "references.md")
    os.makedirs(os.path.dirname(path), exist_ok=True)
    io.open(path, "w", encoding="utf-8", newline="\n").write("\n".join(out) + "\n")
    with_doi = sum(1 for _, r in rows if r.get("doi"))
    with_level = sum(1 for _, r in rows if r.get("readinglevel"))
    print("wrote build/references.md: %d entries, %d with a DOI, %d with a reading level"
          % (len(rows), with_doi, with_level))


def check():
    bib = load_bib()
    man = ""
    for folder in ("manuscript", os.path.join("manuscript", "supplements")):
        d = os.path.join(ROOT, folder)
        for name in sorted(os.listdir(d)):
            if name.endswith(".md"):
                man += io.open(os.path.join(d, name), encoding="utf-8").read()
    keys = set(re.findall(r"\[@([A-Za-z0-9]+)\]", man))
    missing = sorted(k for k in keys if k not in bib)
    print("%d citation keys used, %d in the bibliography, %d missing"
          % (len(keys), len(keys) - len(missing), len(missing)))
    for k in missing:
        print("  missing:", k)
    return 1 if missing else 0


if __name__ == "__main__":
    if "--migrate" in sys.argv:
        migrate()
    elif "--render" in sys.argv:
        render()
    elif "--check" in sys.argv:
        sys.exit(check())
    else:
        print(__doc__)
