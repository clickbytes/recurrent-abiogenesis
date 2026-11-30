"""Shared reading of atom files. Standard library only.

An atom is a Markdown file with a small frontmatter block: `key: value`
lines between two `---` fences, lists written inline as `[a, b]` or as
indented `- "item"` lines. That subset is all this repository uses, and
parsing it here keeps the build free of any YAML dependency.
"""

import io
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def read_text(path):
    return io.open(path, encoding="utf-8").read()


def write_text(path, text):
    io.open(path, "w", encoding="utf-8", newline="\n").write(text)


# Komunikaty narzędzi są po polsku (decyzja D-0025), a konsola Windows domyślnie
# koduje wyjście w cp1252 i na pierwszym polskim znaku przerywa program.
# Wszystkie narzędzia importują ten moduł, więc ustawia się to tutaj, raz.
for _stream in (sys.stdout, sys.stderr):
    try:
        _stream.reconfigure(encoding="utf-8", errors="replace")
    except (AttributeError, ValueError):
        pass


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


# Nagłówki sekcji w rekordach: nazwa angielska, pod którą narzędzia o sekcję
# pytają, i jej polski odpowiednik według SLOWNIK.md (decyzja D-0025). Jedna
# mapa dla wszystkich narzędzi. Dopóki trwa tłumaczenie, rekord może mieć
# nagłówek w jednym albo drugim języku i jest czytany tak samo.
HEADINGS = {
    # przesłanki
    "What was observed": "Co zaobserwowano",
    "How it reads under the hypothesis": "Jak to czytać przy hipotezie",
    "The standard explanation": "Wyjaśnienie standardowe",
    "Grade": "Ocena",
    # przypuszczenia
    "What if": "Co jeśli",
    "Rests on": "Opiera się na",
    "Test": "Test",
    "Standing today": "Stan obecny",
    # wpisy rejestru
    "Entity": "Obiekt",
    "Size": "Wielkość",
    "Signatures": "Sygnatury",
    "Level": "Poziom",
    "Kill criterion": "Kryterium odrzucenia",
    # pytania
    "The question": "Pytanie",
    "What would close it": "Co by je zamknęło",
    "Where it stands": "Stan",
    "Steps": "Kroki",
    "Steps remaining": "Pozostałe kroki",
    "Caveat": "Zastrzeżenie",
    "Discussion": "Dyskusja",
    "Unblocks": "Odblokowuje",
    # decyzje
    "Context": "Kontekst",
    "Decision": "Decyzja",
    "Consequence": "Konsekwencja",
    # wspólne
    "Note": "Uwaga",
}


def heading(name):
    """Polska nazwa nagłówka sekcji; nazwa nieznana wraca bez zmiany."""
    return HEADINGS.get(name, name)


def section(body, name):
    """Tekst pod nagłówkiem `## name`, z białymi znakami sprowadzonymi do spacji.

    `name` jest nazwą angielską. Sekcja zostaje znaleziona także wtedy, gdy
    rekord jest już przetłumaczony i nosi nagłówek polski z mapy HEADINGS.
    """
    for candidate in (name, HEADINGS.get(name)):
        if not candidate:
            continue
        m = re.search(r"^## %s\s*\n(.*?)(?=^## |\Z)" % re.escape(candidate),
                      body, re.S | re.M)
        if m:
            return " ".join(m.group(1).split())
    return ""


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


KINDS = {
    "claims": "clue",
    "threads": "thread",
    "decisions": "decision",
    "questions": "question",
    "conjectures": "conjecture",
    "register": "record",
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
