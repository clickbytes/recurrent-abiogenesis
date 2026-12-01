"""Shared reading of atom files. Standard library only.

An atom is a Markdown file with a small frontmatter block: `key: value`
lines between two `---` fences, lists written inline as `[a, b]` or as
indented `- "item"` lines. That subset is all this repository uses, and
parsing it here keeps the build free of any YAML dependency.
"""

import io
import os
import re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def read_text(path):
    return io.open(path, encoding="utf-8").read()


def write_text(path, text):
    io.open(path, "w", encoding="utf-8", newline="\n").write(text)


def frontmatter(path):
    """Return (fields, body). fields is None when the file has no frontmatter.

    Scalar values come back as strings with surrounding quotes removed.
    Inline lists `[a, b]` and block lists both come back as Python lists.
    """
    text = read_text(path)
    if not text.startswith("---\n"):
        return None, text
    end = text.find("\n---\n", 4)
    if end < 0:
        return None, text
    fields, current = {}, None
    for line in text[4:end].split("\n"):
        m = re.match(r"^([a-z_]+):\s*(.*)$", line)
        if m:
            key, raw = m.group(1), m.group(2).strip()
            if raw.startswith("[") and raw.endswith("]"):
                fields[key] = [x.strip().strip('"') for x in raw[1:-1].split(",") if x.strip()]
                current = None
            elif raw == "":
                fields[key] = []
                current = key
            else:
                fields[key] = raw.strip('"')
                current = None
            continue
        m = re.match(r'^\s+-\s+"?(.*?)"?\s*$', line)
        if m and current:
            fields[current].append(m.group(1))
    return fields, text[end + 5:]


def aslist(fields, key):
    value = fields.get(key, [])
    if isinstance(value, list):
        return value
    return [value] if value else []


def section(body, name):
    """Text under a `## name` heading, whitespace collapsed."""
    m = re.search(r"^## %s\s*\n(.*?)(?=^## |\Z)" % re.escape(name), body, re.S | re.M)
    return " ".join(m.group(1).split()) if m else ""


def load(folder):
    """All atoms in a folder, as (relative_path, fields, body), sorted by name."""
    d = os.path.join(ROOT, folder)
    out = []
    if not os.path.isdir(d):
        return out
    for name in sorted(os.listdir(d)):
        if name.endswith(".md"):
            fields, body = frontmatter(os.path.join(d, name))
            out.append((folder + "/" + name, fields, body))
    return out


def one_line(text, limit=240):
    text = " ".join(text.split())
    if len(text) <= limit:
        return text
    return text[:limit - 1].rsplit(" ", 1)[0] + "…"


def manuscript_text():
    """Every section and supplement, concatenated."""
    out = []
    base = os.path.join(ROOT, "manuscript")
    for folder, _, files in os.walk(base):
        for name in sorted(files):
            if name.endswith(".md"):
                out.append(read_text(os.path.join(folder, name)))
    return "\n".join(out)


def bib_keys():
    path = os.path.join(ROOT, "references.bib")
    if not os.path.exists(path):
        return set()
    return set(re.findall(r"^@\w+\{([^,]+),", read_text(path), re.M))


# How a clue's statement stands against what was read of its sources (D-0032).
# One list and one tally, because the validator, the tables, the brief and `life`
# all count these strings, and two parsers of one fact is the defect.
STATEMENT = ("found", "found in part", "differs", "not found", "not compared")
# What a reader sees after the source of a clue; nothing where the statement was found.
STATEMENT_MARK = {
    "found": "",
    "found in part": "found in part",
    "differs": "differs from the source",
    "not found": "not found in the source",
    "not compared": "not compared with the source",
}
STATEMENT_SECTION = "Against the source"


def statement_tally():
    """Clues by how their statement stands against the source: (all, those of power 2)."""
    every, disc = {}, {}
    for _, fm, _ in load("claims"):
        if not fm:
            continue
        state = fm.get("statement", "")
        every[state] = every.get(state, 0) + 1
        if str(fm.get("discriminates")) == "2":
            disc[state] = disc.get(state, 0) + 1
    return every, disc


KINDS = {
    "claims": "clue",
    "threads": "thread",
    "decisions": "decision",
    "questions": "question",
    "conjectures": "conjecture",
    "register": "record",
    "entities": "entity",
}


FM_QUESTIONS = "research/functional-memory/questions"
FM_KINDS = {FM_QUESTIONS: "question"}


def load_all(kinds=KINDS):
    """Every atom of every kind, as a dict keyed by id.

    Each value is {"id", "kind", "folder", "path", "fields", "body"}. Every
    tool that needs more than one kind at once assembled this itself; it is
    one function now.
    """
    out = {}
    for folder in kinds:
        for path, fields, body in load(folder):
            if not fields:
                continue
            out[fields["id"]] = {
                "id": fields["id"], "kind": fields.get("kind", kinds[folder]),
                "folder": folder, "path": path, "fields": fields, "body": body,
            }
    return out


def back_references(index=None):
    """For each atom id, which other atoms point at it.

    Returns {id: [(referring_id, field_name), ...]}. The reference fields are
    the ones tools/check.py validates, so the two cannot drift apart.
    """
    index = index or load_all()
    refs = {}
    fields_by_kind = {
        "clue": ["thread"],
        "thread": ["claims"],
        "question": ["threads", "blocks", "blocked_by"],
        "decision": ["supersedes", "superseded_by"],
        "conjecture": ["clues"],
    }
    for atom in index.values():
        for field in fields_by_kind.get(atom["kind"], []):
            for target in aslist(atom["fields"], field):
                refs.setdefault(target, []).append((atom["id"], field))
    return refs
