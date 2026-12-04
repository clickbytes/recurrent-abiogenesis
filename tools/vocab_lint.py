#!/usr/bin/env python3
"""Warn where a general word is used without saying which sense it carries.

The paper uses words such as *origin*, *independent*, *heredity*, *lineage*,
*alive*, *new*, *arise* and *twin* in several senses, and a reader cannot tell
which one a sentence means unless the record says. docs/VOCABULARY.md Section 4
lists the senses as IDs of the form `word:sense`. A record that uses one of these
words is expected to carry a `*Sense note` line or to cite a sense ID.

This tool does not block anything. It prints a WARNING for each record that
uses a general word and carries no annotation, and an ERROR for each sense-like
token (`word:xxx`) that is not one of the IDs in the vocabulary. Struck text is
ignored, because a struck passage is what the record no longer says.

Standard library only; reads through tools/atoms.py.

    python3 tools/vocab_lint.py                       every record in claims/,
                                                      questions/, conjectures/, register/
    python3 tools/vocab_lint.py --files PATH ...      only the given files
    python3 tools/vocab_lint.py --summary             totals only
    python3 tools/vocab_lint.py --strict              exit 1 if an invalid sense ID is found

Exit code is 0 unless --strict is given and an invalid sense ID is found.
"""

import argparse
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import atoms  # noqa: E402

ROOT = atoms.ROOT

WORDS = ("origin", "independent", "heredity", "lineage", "alive", "new", "arise", "twin")
FOLDERS = ("claims", "questions", "conjectures", "register")
VOCABULARY = os.path.join("docs", "VOCABULARY.md")

# A sense ID as the vocabulary writes it: a backticked `word:sense`.
ID_IN_VOCABULARY = re.compile(r"`((?:%s):[a-z0-9][a-z0-9-]*)`" % "|".join(WORDS))
# A sense-like token anywhere in a record: the word, a colon, no space. Lower case only.
SENSE_LIKE = re.compile(r"(?<![\w-])(?:%s):[a-z0-9][a-z0-9-]*" % "|".join(WORDS))
# The general words, whole-word and case-insensitive.
GENERAL = re.compile(
    r"\b(origins?|independent(?:ly)?|heredity|hereditary|inherit\w*|heritab\w*|"
    r"lineages?|alive|living|new|arise[s]?|arose|arising|twins?)\b",
    re.IGNORECASE)
NOTE_PREFIX = "*Sense note"


def valid_ids(root=ROOT):
    """The sense IDs the vocabulary defines, as a set. Empty if the file is missing."""
    path = os.path.join(root, VOCABULARY)
    if not os.path.isfile(path):
        return set()
    return set(ID_IN_VOCABULARY.findall(atoms.read_text(path)))


def record_paths(root=ROOT):
    """Every *.md record in the folders this tool reads, sorted by folder and name."""
    out = []
    for folder in FOLDERS:
        d = os.path.join(root, folder)
        if not os.path.isdir(d):
            continue
        for name in sorted(os.listdir(d)):
            path = os.path.join(d, name)
            if name.endswith(".md") and os.path.isfile(path):
                out.append(path)
    return out


def body_of(path):
    """(first line number of the body, body with struck text removed).

    Struck text is removed within a line, so line numbers are preserved.
    """
    raw = atoms.read_text(path)
    _, body = atoms.frontmatter(path)
    start = raw[:len(raw) - len(body)].count("\n") + 1
    return start, atoms.without_struck(body)


def check_file(path, valid):
    """What one record uses and what it declares: general-word counts, annotation, invalid IDs."""
    start, text = body_of(path)
    uses = {}
    for m in GENERAL.finditer(text):
        key = m.group(0).lower()
        uses[key] = uses.get(key, 0) + 1
    annotated, invalid = False, []
    for line_no, line in enumerate(text.split("\n"), start):
        if line.startswith(NOTE_PREFIX):
            annotated = True
        for m in SENSE_LIKE.finditer(line):
            if m.group(0) in valid:
                annotated = True
            else:
                invalid.append((line_no, m.group(0)))
    return {"uses": uses, "annotated": annotated, "invalid": invalid}


def lint(root=ROOT, files=None):
    """Check the given files, or every record under root. Returns a dict of results.

    Keys: vocabulary (bool, the file was found), files (count checked), with_uses (count
    using a general word), warnings [(rel, {word: n})], errors [(rel, line, token)],
    missing [rel].
    """
    valid = valid_ids(root)
    result = {"vocabulary": os.path.isfile(os.path.join(root, VOCABULARY)),
              "files": 0, "with_uses": 0, "warnings": [], "errors": [], "missing": []}
    paths = [os.path.abspath(f) for f in files] if files else record_paths(root)
    for path in paths:
        rel = os.path.relpath(path, root)
        if not os.path.isfile(path):
            result["missing"].append(rel)
            continue
        info = check_file(path, valid)
        result["files"] += 1
        if info["uses"]:
            result["with_uses"] += 1
            if not info["annotated"]:
                result["warnings"].append((rel, info["uses"]))
        for line_no, token in info["invalid"]:
            result["errors"].append((rel, line_no, token))
    return result


def report(result, summary=False):
    """The lines to print for a result of lint()."""
    lines = []
    if not summary:
        if not result["vocabulary"]:
            lines.append("ERROR   %s not found; no sense ID is valid" % VOCABULARY)
        for rel in result["missing"]:
            lines.append("ERROR   %s: no such file" % rel)
        for rel, uses in result["warnings"]:
            counts = ", ".join("%s %d" % (w, n) for w, n in sorted(uses.items()))
            lines.append("WARNING %s: general words without a sense note: %s" % (rel, counts))
        for rel, line_no, token in result["errors"]:
            lines.append("ERROR   %s:%d: %s is not a valid sense ID" % (rel, line_no, token))
    lines.append("vocab_lint: %d files checked, %d use a general word, %d without a sense note "
                 "(warnings), %d invalid sense IDs (errors)"
                 % (result["files"], result["with_uses"], len(result["warnings"]),
                    len(result["errors"])))
    return lines


def main(argv=None, root=ROOT):
    parser = argparse.ArgumentParser(
        description="Warn about general words used without a sense note; report invalid sense IDs.")
    parser.add_argument("--files", nargs="+", metavar="PATH",
                        help="check only these files")
    parser.add_argument("--summary", action="store_true", help="print totals only")
    parser.add_argument("--strict", action="store_true",
                        help="exit 1 if any invalid sense ID is found")
    args = parser.parse_args(argv)
    result = lint(root, args.files)
    for line in report(result, args.summary):
        print(line)
    if args.strict and result["errors"]:
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
