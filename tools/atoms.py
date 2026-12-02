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


def section_names(body):
    """The `## ` headings of a record, in the order they stand in it."""
    return [m.group(1).strip() for m in re.finditer(r"^## (.+?)[ \t]*$", body, re.M)]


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
# What a statement is a statement OF, per kind. The field and its five words are one vocabulary
# (D-0032 point 6); what is compared differs, and the section says what was.
STATEMENT_OF = {
    "clue": "its statement",
    "record": "its level and its signatures",
    "entity": "its placement on the axis of D-0030",
}
STATEMENT_FOLDER = {"clue": "claims", "record": "register", "entity": "entities"}
# The second column of the tally of each kind: the part that carries the argument.
STATEMENT_SUBSET = {
    "clue": ("discriminate", lambda fm: str(fm.get("discriminates")) == "2"),
    "record": ("are at level 3", lambda fm: str(fm.get("level")) == "3"),
    "entity": ("are placed on a step",
               lambda fm: fm.get("stage") in ("formation", "maintenance", "heredity", "lineage")),
}


def statement_tally(kind="clue"):
    """Records of one kind by how their statement stands: (all, the part that carries the argument).

    The second column is the clues of power 2, the records at level 3, or the entries placed on a
    step. Called with no argument it means the clues, as it did before version 5.33.
    """
    every, part = {}, {}
    select = STATEMENT_SUBSET[kind][1]
    for _, fm, _ in load(STATEMENT_FOLDER[kind]):
        if not fm:
            continue
        state = fm.get("statement", "")
        every[state] = every.get(state, 0) + 1
        if select(fm):
            part[state] = part.get(state, 0) + 1
    return every, part


# The numbers this paper states in its own sentences (D-0032 point 6, the third place). A sentence in a
# section is no record, so no field reached them; manuscript/NUMBERS.json lists them for the sections it names.
NUMBERS_PATH = os.path.join(ROOT, "manuscript", "NUMBERS.json")
NUMBER_FIELDS = ("id", "file", "section", "text", "origin", "source", "read_by", "level", "state",
                 "compared_with", "note")
NUMBER_ORIGIN = ("source", "audit", "audit-derived")
NUMBER_READ_BY = ("here", "audit")
NUMBER_LEVEL = ("full text", "abstract", "search extract", "secondary", "not read")


def load_numbers():
    import json
    with io.open(NUMBERS_PATH, encoding="utf-8") as fh:
        return json.load(fh)


def squash_md(text):
    """White space made single and bold markers taken out, so that a phrase can be found in prose."""
    return " ".join(text.replace("**", "").split())


def section_slice(body, number):
    """The text of `### N.M ...` up to the next heading of any level, or None if there is no such heading."""
    m = re.search(r"^### %s .*$" % re.escape(number), body, re.M)
    if not m:
        return None
    nxt = re.search(r"^#{1,6} ", body[m.end():], re.M)
    return body[m.start(): m.end() + (nxt.start() if nxt else len(body))]


# Where each `## ` section of a record comes out, and nothing else does. One table, because
# the renderers and the validator ask the same question of it, and two parsers of one fact is
# the defect. A heading this table does not name reaches no reader at all: it stays in the
# record and never reaches the manuscript, which CLAUDE.md calls a silent loss. In version 5.31
# 25 of 45 question files held 103,322 characters under such headings, and nothing could see it.
REST = "*"                  # every other heading of this kind, rendered whole
FIELD = "its fields"        # restates what the table already renders from the fields
NOWHERE = "nothing"         # a declared gap: no renderer reads it (TODO.md says so)
LEAD = ("Discussion", "The question")   # a question's own opening, in either spelling

SECTIONS = {
    "clue": {
        "What was observed": "render_claims",
        "How it reads under the hypothesis": "render_claims",
        "The standard explanation": "render_claims",
        "Grade": FIELD,         # 81 sections, 9 distinct texts, restating certainty and power
        STATEMENT_SECTION: "render_statements",
        # Added in version 5.136 (D-0041): what would end the clue as a clue. Counted by the view of
        # what is lacking (tools/gaps.py) and rendered by nothing yet: a declared gap, listed in TODO.md.
        "What would end it": NOWHERE,
    },
    "question": {
        "Discussion": "render_questions", "The question": "render_questions",
        "Where it stands": "render_questions", "What would close it": "render_questions",
        "Caveat": "render_questions",
        REST: "render_questions_full",   # Supplement L: every section of every question, whole
    },
    "record": {
        "Entity": "render_register", "Size": "render_register", "Signatures": "render_register",
        "Level": "render_register", "Kill criterion": "render_register",
        STATEMENT_SECTION: "render_statements",
        # 18 notes, 7,741 characters, rendered by nothing: the sources of a record's assignment
        # and the queries that failed to find one. A declared gap, listed in TODO.md.
        "Note": NOWHERE,
    },
    "conjecture": {
        "What if": "render_conjectures", "Rests on": "render_conjectures",
        "Test": "render_conjectures", "Standing today": "render_conjectures",
        "Note": NOWHERE,        # W21 only
    },
    "decision": {REST: NOWHERE},        # 97 headings, 55 KB, rendered by nothing: see TODO.md
    "thread": {REST: NOWHERE},
    "entity": {STATEMENT_SECTION: "render_statements", REST: NOWHERE},
    # A task is outstanding work. It is listed in TODO.md by tools/tasks.py and reaches neither the
    # paper, the supplements nor the companion: no renderer of those reads it.
    "task": {REST: NOWHERE},
}


def unread_sections(kind, body):
    """Headings of this record that SECTIONS names no reader for."""
    known = SECTIONS.get(kind)
    if known is None or REST in known:
        return []
    return [h for h in section_names(body) if h not in known]


KINDS = {
    "claims": "clue",
    "threads": "thread",
    "decisions": "decision",
    "questions": "question",
    "conjectures": "conjecture",
    "register": "record",
    "entities": "entity",
    "tasks": "task",     # tasks/T-NNNN.md; the subfolder tasks/archive/ is never read (load lists *.md of one folder)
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


def question_prerequisites(fms):
    """{question id: the ids that must come first}, from both ways of saying it.

    `blocked_by: [A]` on B and `blocks: [B]` on A are one edge. This function reads them for the validator and
    for `life blocked`, because two parsers of one fact is the defect: the cycle of Q-001 and Q-017 was one
    command's output and nothing's error.
    """
    ids = {fm["id"] for fm in fms if fm}
    pre = {i: set() for i in ids}
    for fm in fms:
        if not fm:
            continue
        for b in aslist(fm, "blocked_by"):
            if b in ids:
                pre[fm["id"]].add(b)
        for t in aslist(fm, "blocks"):
            if t in ids:
                pre[t].add(fm["id"])
    return pre


def find_cycle(pre):
    """One cycle of a prerequisites map as a list of ids, the first repeated at the end, or None."""
    state = {}

    def visit(node, path):
        state[node] = 1
        path.append(node)
        for p in sorted(pre[node]):
            if state.get(p) == 1:
                return path[path.index(p):] + [p]
            if p not in state:
                found = visit(p, path)
                if found:
                    return found
        path.pop()
        state[node] = 2
        return None

    for n in sorted(pre):
        if n not in state:
            found = visit(n, [])
            if found:
                return found
    return None


# What a question, or a check that was never made, needs before it can be done at all. `data` is the
# only value that means this project can do it unaided. One list, with its glosses, for the validator,
# for `life work` and for EVIDENCE_GAPS.md.
NEEDS_GLOSS = (
    ("data", "public data, published literature, or this repository itself"),
    ("access", "a full text, dataset or credential not open from here"),
    ("laboratory", "bench work: enzymes, read-outs, controls"),
    ("field", "travel and a season"),
    ("author", "a decision about scope, or contact with other people"),
    ("person", "a second assessor; self-assessment cannot close it"),
)
NEEDS = tuple(k for k, _ in NEEDS_GLOSS)

# The ways a result can be inexact, and whether each was looked for (D-0036): the one list in
# EVIDENCE_GAPS.md that no record holds. It is bound to the records in one direction only: every case
# it says was met here quotes a phrase that must stand in the file it names.
TASK_STATUS = ("open", "done", "dropped", "superseded")
TASK_SORT = ("work", "decide", "blocked")     # the three markers of the TODO.md written by hand
TASK_CHECKED = ("yes", "no")
TASK_TITLE_MAX = 120


def tasks():
    """Every task record as its fields, in the order of their ids. One reader for the validator,
    `life`, the generator of TODO.md and the brief, because two parsers of one fact is the defect."""
    return [fm for _, fm, _ in load("tasks") if fm]


PRECISION_PATH = os.path.join(ROOT, "manuscript", "PRECISION.json")
PRECISION_FIELDS = ("key", "title", "stage", "what", "misleads", "seen", "looked_for", "how", "would_check", "needs")
PRECISION_SEEN_FIELDS = ("file", "phrase", "says")
PRECISION_STAGE = (
    ("sample", "In the sample: what was collected, where, when and by whom"),
    ("bench", "At the bench: conditions, materials and hands"),
    ("method", "In the method: what an instrument or a procedure can and cannot see"),
    ("computation", "In the computation of the original study"),
    ("report", "In the report: what was written, shown and deposited"),
    ("archive", "In archives and catalogues"),
    ("reading", "In this project's reading of its sources"),
    ("analysis", "In this project's own analyses and programs"),
    ("reasoning", "In this project's reasoning and its record"),
    ("reach", "In what can be tested at all"),
)
PRECISION_MISLEADS = (
    ("towards", "towards the hypothesis"),
    ("away", "away from it"),
    ("either", "either way"),
)
PRECISION_LOOKED = ("never", "in part", "throughout")
PRECISION_PHRASE_MIN = 12
# A case met here is quoted from a source of this repository, never from something a generator writes.
PRECISION_NOT_A_SOURCE = ("build/", "EVIDENCE_GAPS.md", "OPEN_QUESTIONS.md", "figures/")
# A file a case quotes that has since been replaced by a generated one: the case is read in what it was written
# against. TODO.md was written by hand until version 5.200 and is now generated from tasks/; manuscript/PRECISION.json
# still names it, and is changed in a pass of its own.
PRECISION_MOVED = {"TODO.md": "tasks/archive/TODO-through-5.200.md"}


def load_precision():
    import json
    with io.open(PRECISION_PATH, encoding="utf-8") as fh:
        return json.load(fh)


def precision_problems(rows):
    """Everything wrong with the list of manuscript/PRECISION.json, as messages. Empty when it is sound.

    Used by the validator and by the generator, which refuses to render a list that is not sound.
    """
    out = []
    if not isinstance(rows, list):
        return ["the file does not hold a list"]
    stages = tuple(k for k, _ in PRECISION_STAGE)
    misleads = tuple(k for k, _ in PRECISION_MISLEADS)
    keys, texts = set(), {}
    for i, r in enumerate(rows):
        if not isinstance(r, dict):
            out.append("entry %d is not an object" % (i + 1))
            continue
        key = r.get("key") or "(entry %d, no key)" % (i + 1)
        absent = [f for f in PRECISION_FIELDS if f not in r]
        extra = [f for f in r if f not in PRECISION_FIELDS]
        if absent or extra:
            out.append("%s lacks %s" % (key, ", ".join(absent)) if absent
                       else "%s has a field nothing reads: %s" % (key, ", ".join(extra)))
            continue
        if not re.match(r"^[a-z0-9]+(-[a-z0-9]+)*$", str(key)):
            out.append("%s is not a key of lower-case words joined by hyphens" % key)
        if key in keys:
            out.append("%s is used twice" % key)
        keys.add(key)
        for field, vocab in (("stage", stages), ("misleads", misleads), ("looked_for", PRECISION_LOOKED)):
            if r[field] not in vocab:
                out.append("%s has %s %r; the values are %s" % (key, field, r[field], ", ".join(vocab)))
        for field in ("title", "what", "would_check"):
            if not str(r[field]).strip():
                out.append("%s says nothing under %s" % (key, field))
        if r["looked_for"] == "never" and str(r["how"]).strip():
            out.append("%s says it was never looked for and then says how it was" % key)
        if r["looked_for"] in ("in part", "throughout") and not str(r["how"]).strip():
            out.append("%s says it was looked for %s and does not say how" % (key, r["looked_for"]))
        if not isinstance(r["needs"], list) or not r["needs"] or any(n not in NEEDS for n in r["needs"]):
            out.append("%s has needs %r; the values are %s" % (key, r["needs"], ", ".join(NEEDS)))
        if not isinstance(r["seen"], list):
            out.append("%s gives its cases as something other than a list" % key)
            continue
        for s in r["seen"]:
            if not isinstance(s, dict) or sorted(s) != sorted(PRECISION_SEEN_FIELDS):
                out.append("%s has a case without exactly %s" % (key, ", ".join(PRECISION_SEEN_FIELDS)))
                continue
            rel = s["file"]
            if rel.startswith(PRECISION_NOT_A_SOURCE) or ".." in rel:
                out.append("%s quotes %s, which is not a source of this repository" % (key, rel))
                continue
            if rel not in texts:
                p = os.path.join(ROOT, *PRECISION_MOVED.get(rel, rel).split("/"))
                texts[rel] = " ".join(read_text(p).split()) if os.path.isfile(p) else None
            if texts[rel] is None:
                out.append("%s names %s, which does not exist" % (key, rel))
            elif len(s["phrase"]) < PRECISION_PHRASE_MIN:
                out.append("%s quotes fewer than %d characters of %s" % (key, PRECISION_PHRASE_MIN, rel))
            elif " ".join(s["phrase"].split()) not in texts[rel]:
                out.append("%s quotes words that are not in %s: %r" % (key, rel, s["phrase"]))
            if not str(s["says"]).strip():
                out.append("%s does not say what its case in %s is" % (key, rel))
    return out
