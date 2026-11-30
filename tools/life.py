#!/usr/bin/env python3
"""Ask the repository about itself.

173 records in six kinds, and until this existed every question of the form
"what relates to what" needed a script written from scratch. Eleven such
scripts were written in one session; the two findings that mattered most —
that 28 of 81 claims underpin no conjecture, and that only 4 of 20 questions
unblock anything — were invisible until one of them was run.

Reads through tools/atoms.py. No second parser, no dependencies.

    life stat                 one screen: what is here and what state it is in
    life show <id>            a record, with references resolved both ways
    life thread T-11          a thread's claims, questions and conjectures
    life cites <key>          which claims cite a bibliography entry
    life uncited              bibliography entries no record cites
    life orphans              records nothing points at
    life blocked              the question dependency graph, in work order
    life grep <pattern>       search the records, not the assembled text
    life diff <ref> [--fm]    what changed in meaning since a tag or commit
    life work [--fm]          group live questions by their first requirement
"""

import os
import re
import subprocess
import sys
from collections import Counter

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import atoms  # noqa: E402

ROOT = atoms.ROOT

# The Windows console defaults to a legacy code page, which turns any
# non-ASCII character in this output into a replacement glyph. Nothing here
# needs more than UTF-8, so ask for it and degrade rather than fail.
for stream in (sys.stdout, sys.stderr):
    try:
        stream.reconfigure(encoding="utf-8", errors="replace")
    except (AttributeError, ValueError):
        pass

BOLD, DIM, OFF = "\033[1m", "\033[2m", "\033[0m"
if os.environ.get("NO_COLOR") or not sys.stdout.isatty():
    BOLD = DIM = OFF = ""

# Every field that is a statement about a record, so that changing one shows
# up in a version diff. Derived from what the atoms carry rather than listed,
# because `novelty` (v4.3) and `needs` (v4.8) were both added to the schema
# and neither appeared in any diff: the revision-history row would have been
# written without them.
NOT_STATEMENTS = frozenset((
    "id", "kind", "title", "name", "entity", "line", "sources",
    "uncited_because", "threads", "claims",
))


def head(text):
    print("\n%s%s%s" % (BOLD, text, OFF))


def rule():
    print(DIM + "-" * 72 + OFF)


def title_of(atom):
    f = atom["fields"]
    for key in ("title", "name", "entity"):
        if key in f:
            return f[key]
    if atom["kind"] == "clue":
        return atoms.section(atom["body"], "What was observed")
    if atom["kind"] == "conjecture":
        return atoms.section(atom["body"], "What if")
    return ""


# ----------------------------------------------------------------- stat
def cmd_stat(args):
    index = atoms.load_all()
    by_kind = Counter(a["kind"] for a in index.values())
    head("Rekordy")
    for kind, n in sorted(by_kind.items()):
        print("  %-12s %3d" % (kind, n))
    print("  %-12s %3d" % ("razem", len(index)))

    claims = [a for a in index.values() if a["kind"] == "clue"]
    power = Counter(a["fields"]["discriminates"] for a in claims)
    cert2 = Counter(a["fields"]["certainty"] for a in claims
                    if a["fields"]["discriminates"] == "2")
    head("Przesłanki")
    print("  moc rozróżniająca 2 / 1 / 0:     %d / %d / %d"
          % (power["2"], power["1"], power["0"]))
    print("  przy mocy 2, pewność:            %s"
          % ", ".join("%s=%d" % (k, cert2[k]) for k in "ABC" if cert2[k]))
    print("  według siły:                     %s"
          % ", ".join("%s=%d" % kv for kv in sorted(
              Counter(a["fields"]["strength"] for a in claims).items())))

    head("Pytania")
    for status, n in sorted(Counter(
            a["fields"]["status"] for a in index.values()
            if a["kind"] == "question").items()):
        print("  %-10s %2d" % (status, n))
    steps = [(a["body"].count("- [x]"), a["body"].count("- [ ]"))
             for a in index.values() if a["kind"] == "question"]
    done, left = sum(s[0] for s in steps), sum(s[1] for s in steps)
    print("  kroki      %d z %d wykonanych" % (done, done + left))

    records = [a for a in index.values() if a["kind"] == "record"]
    natural = [a for a in records if a["fields"].get("origin") != "laboratory"]
    hu = [a for a in natural if "HU" in atoms.aslist(a["fields"], "signatures")]
    head("Rejestr")
    print("  wpisów %d, naturalnych %d, bez wykazanego gospodarza %d"
          % (len(records), len(natural), len(hu)))

    bib = atoms.read_text(os.path.join(ROOT, "references.bib"))
    entries = re.findall(r"@\w+\{([^,]+),(.*?)\n\}", bib, re.S)
    doi = sum(1 for _, b in entries if "doi" in b)
    lvl = sum(1 for _, b in entries if "readinglevel" in b)
    cited = set()
    for a in index.values():
        cited |= set(atoms.aslist(a["fields"], "cites"))
    head("Bibliografia")
    print("  wpisów %d, z DOI %d, z poziomem odczytu %d, cytowanych przez rekord %d"
          % (len(entries), doi, lvl, len(cited)))

    decisions = [a for a in index.values() if a["kind"] == "decision"]
    sup = sum(1 for a in decisions if a["fields"].get("status") == "superseded")
    head("Decyzje")
    print("  %d, w tym zastąpionych %d" % (len(decisions), sup))

    # Supplement H marks every change with the direction it cut. The paper
    # tells a reader to weigh the authors' judgement by that ratio, so it is
    # counted rather than quoted from memory -- by the parser in compile.py,
    # because this command and that module once gave two different counts of
    # the same rows.
    import compile as brief
    rows = brief.read_history_rows()
    if rows:
        cuts = Counter(d for _, _, d, _ in rows)
        head("Historia, według kierunku każdej zmiany")
        print("  zapisanych zmian %d: %s"
              % (len(rows), ", ".join("%s %d" % (k, cuts[k])
                                      for k in ("against", "for", "neutral", "mixed")
                                      if cuts[k])))
    return 0


# ----------------------------------------------------------------- show
def cmd_show(args):
    if not args:
        print("life show <id>")
        return 2
    index = atoms.load_all()
    wanted = args[0]
    atom = index.get(wanted)
    if not atom:
        close = [k for k in index if wanted.lower() in k.lower()]
        print("Nie ma rekordu %r.%s" % (wanted,
              " Może chodziło o: %s" % ", ".join(sorted(close)[:8]) if close else ""))
        return 1
    refs = atoms.back_references(index)

    head("%s  (%s)" % (atom["id"], atom["kind"]))
    print("  %s" % atoms.one_line(title_of(atom), 200))
    print(DIM + "  " + atom["path"] + OFF)

    head("Pola")
    for key, value in atom["fields"].items():
        if key in ("id", "kind"):
            continue
        shown = ", ".join(value) if isinstance(value, list) else value
        print("  %-18s %s" % (key, atoms.one_line(str(shown), 160)))

    outgoing = []
    for field in ("thread", "claims", "clues", "threads", "blocks",
                  "blocked_by", "supersedes", "superseded_by"):
        for target in atoms.aslist(atom["fields"], field):
            outgoing.append((field, target))
    if outgoing:
        head("Wskazuje")
        for field, target in outgoing:
            other = index.get(target)
            print("  %-12s %-8s %s" % (field, target,
                  atoms.one_line(title_of(other), 90) if other else DIM + "nie ma takiego rekordu" + OFF))

    if refs.get(atom["id"]):
        head("Wskazywany przez")
        for rid, field in sorted(refs[atom["id"]]):
            other = index.get(rid)
            print("  %-12s %-8s %s" % (field, rid,
                  atoms.one_line(title_of(other), 90) if other else ""))

    cites = atoms.aslist(atom["fields"], "cites")
    if cites or atom["fields"].get("uncited_because"):
        head("Cytuje")
        keys = atoms.bib_keys()
        for key in cites:
            print("  %-26s %s" % (key, "" if key in keys else DIM + "NIE MA W references.bib" + OFF))
        if not cites:
            print("  " + DIM + "nic: " + atom["fields"]["uncited_because"] + OFF)

    body = atom["body"].strip()
    if body:
        head("Treść")
        for line in body.split("\n"):
            print("  " + line)
    return 0


# ----------------------------------------------------------------- thread
def cmd_thread(args):
    if not args:
        print("life thread T-NN")
        return 2
    index = atoms.load_all()
    tid = args[0].upper()
    if not tid.startswith("T-"):
        tid = "T-%02d" % int(tid)
    thread = index.get(tid)
    if not thread:
        print("Nie ma wątku %r." % tid)
        return 1
    head("%s  %s" % (tid, thread["fields"].get("name", "")))
    print("  status: %s" % thread["fields"].get("status"))

    claims = [a for a in index.values()
              if a["kind"] == "clue" and a["fields"].get("thread") == tid]
    claims.sort(key=lambda a: [int(x) for x in a["id"].split(".")])
    if claims:
        power = Counter(a["fields"]["discriminates"] for a in claims)
        head("Przesłanki (%d), moc 2/1/0: %d/%d/%d"
             % (len(claims), power["2"], power["1"], power["0"]))
        for a in claims:
            f = a["fields"]
            print("  %-6s %s%s  %-4s %s" % (a["id"], f["certainty"], f["discriminates"],
                  f["strength"], atoms.one_line(title_of(a), 86)))
    else:
        head("Przesłanki")
        print("  " + DIM + "brak: ten wątek jest argumentem, a nie zbiorem obserwacji" + OFF)

    qs = [a for a in index.values() if a["kind"] == "question"
          and tid in atoms.aslist(a["fields"], "threads")]
    if qs:
        head("Pytania (%d)" % len(qs))
        for a in sorted(qs, key=lambda a: a["id"]):
            print("  %-8s %-9s %s" % (a["id"], a["fields"]["status"],
                                      atoms.one_line(title_of(a), 86)))

    claim_ids = {a["id"] for a in claims}
    cj = [a for a in index.values() if a["kind"] == "conjecture"
          and claim_ids & set(atoms.aslist(a["fields"], "clues"))]
    if cj:
        head("Przypuszczenia oparte na tym wątku (%d)" % len(cj))
        for a in sorted(cj, key=lambda a: int(a["id"][1:])):
            shared = sorted(claim_ids & set(atoms.aslist(a["fields"], "clues")))
            print("  %-5s przez %-18s %s" % (a["id"], ",".join(shared)[:18],
                                           atoms.one_line(title_of(a), 72)))
    return 0


# ----------------------------------------------------------------- cites
def cmd_cites(args):
    if not args:
        print("life cites <bibkey>")
        return 2
    key, index = args[0], atoms.load_all()
    hits = [a for a in index.values() if key in atoms.aslist(a["fields"], "cites")]
    if key not in atoms.bib_keys():
        print(DIM + "uwaga: %s nie jest wpisem w references.bib" % key + OFF)
    head("%s: rekordów, które go cytują: %d" % (key, len(hits)))
    for a in sorted(hits, key=lambda a: a["id"]):
        print("  %-8s %s" % (a["id"], atoms.one_line(title_of(a), 94)))
    if not hits:
        print("  " + DIM + "nic go nie cytuje" + OFF)
    return 0


def cmd_uncited(args):
    index = atoms.load_all()
    cited = set()
    for a in index.values():
        cited |= set(atoms.aslist(a["fields"], "cites"))
    keys = atoms.bib_keys()
    unused = sorted(keys - cited)
    head("Wpisy bibliografii niecytowane przez żaden rekord: %d z %d" % (len(unused), len(keys)))
    print("  " + DIM + "Wiele z nich cytuje proza, a nie rekord; to lista kandydatów\n"
          "  do powiązania, a nie martwego balastu." + OFF)
    for key in unused:
        print("  %s" % key)
    return 0


# ----------------------------------------------------------------- orphans
def cmd_orphans(args):
    index = atoms.load_all()
    refs = atoms.back_references(index)

    claims = [a for a in index.values() if a["kind"] == "clue"]
    in_conj = set()
    for a in index.values():
        if a["kind"] == "conjecture":
            in_conj |= set(atoms.aslist(a["fields"], "clues"))
    orphan_claims = sorted((a for a in claims if a["id"] not in in_conj),
                           key=lambda a: [int(x) for x in a["id"].split(".")])
    head("Przesłanki, na których nie opiera się żadne przypuszczenie: %d z %d" % (len(orphan_claims), len(claims)))
    print("  " + DIM + "To samo w sobie nie jest wadą: obserwacja może stać osobno. Znaczy\n"
          "  jednak, że przesłanka nie niesie żadnego zapisanego argumentu." + OFF)
    for a in orphan_claims:
        f = a["fields"]
        print("  %-6s %s%s %-4s %s" % (a["id"], f["certainty"], f["discriminates"],
              f["strength"], atoms.one_line(title_of(a), 80)))

    threads = [a for a in index.values() if a["kind"] == "thread"]
    with_q = set()
    for a in index.values():
        if a["kind"] == "question":
            with_q |= set(atoms.aslist(a["fields"], "threads"))
    bare = sorted(a["id"] for a in threads if a["id"] not in with_q)
    head("Wątki bez żadnego pytania: %d z %d" % (len(bare), len(threads)))
    for tid in bare:
        print("  %-6s %s" % (tid, index[tid]["fields"].get("name", "")))

    qs = [a for a in index.values() if a["kind"] == "question"]
    leaf = [a for a in qs if not atoms.aslist(a["fields"], "blocks")]
    head("Pytania, które niczego nie odblokowują: %d z %d" % (len(leaf), len(qs)))
    print("  " + DIM + "Płytki graf znaczy, że kolejność pracy jest w większości dowolna." + OFF)
    for a in sorted(leaf, key=lambda a: a["id"]):
        print("  %-8s %-9s %s" % (a["id"], a["fields"]["status"],
                                  atoms.one_line(title_of(a), 80)))

    unref = sorted(a["id"] for a in index.values()
                   if a["kind"] in ("record", "decision") and not refs.get(a["id"]))
    if unref:
        head("Wpisy rejestru i decyzje, których nic nie wskazuje: %d" % len(unref))
        print("  " + DIM + "Oczekiwane: odwołuje się do nich proza, a nie rekordy." + OFF)
        print("  " + ", ".join(unref))
    return 0


# ----------------------------------------------------------------- blocked
def cmd_blocked(args):
    index = atoms.load_all()
    qs = {a["id"]: a for a in index.values() if a["kind"] == "question"}
    order, placed = [], set()
    remaining = dict(qs)
    while remaining:
        ready = [q for q in remaining.values()
                 if all(b in placed or b not in qs
                        for b in atoms.aslist(q["fields"], "blocked_by"))]
        if not ready:
            order += [("cycle", q) for q in sorted(remaining, key=str)]
            break
        for q in sorted(ready, key=lambda a: a["id"]):
            order.append(("", q))
            placed.add(q["id"])
            del remaining[q["id"]]

    head("Pytania w kolejności pracy (%d)" % len(qs))
    print("  " + DIM + "Pytanie stoi po wszystkim, co je blokuje." + OFF)
    for marker, q in order:
        if marker == "cycle":
            print("  %sCYKL%s %s" % (BOLD, OFF, q))
            continue
        f = q["fields"]
        left = q["body"].count("- [ ]")
        blocked_by = atoms.aslist(f, "blocked_by")
        blocks = atoms.aslist(f, "blocks")
        bits = []
        if blocked_by:
            bits.append("po " + ",".join(blocked_by))
        if blocks:
            bits.append("odblokowuje " + ",".join(blocks))
        print("  %-8s %-9s %2d otwartych  %-28s %s"
              % (q["id"], f["status"], left, "; ".join(bits),
                 atoms.one_line(title_of(q), 60)))
    return 0


# ----------------------------------------------------------------- grep
def cmd_grep(args):
    if not args:
        print("life grep <pattern>")
        return 2
    pattern = re.compile(args[0], re.I)
    index = atoms.load_all()
    total = 0
    for a in sorted(index.values(), key=lambda a: (a["folder"], a["id"])):
        text = atoms.read_text(os.path.join(ROOT, a["path"]))
        lines = [(n, l.strip()) for n, l in enumerate(text.split("\n"), 1)
                 if pattern.search(l)]
        if lines:
            total += len(lines)
            print("\n%s%s%s  %s %s" % (BOLD, a["id"], OFF, DIM + a["kind"] + OFF,
                                       atoms.one_line(title_of(a), 60)))
            for n, line in lines[:6]:
                print("  %4d  %s" % (n, atoms.one_line(line, 150)))
            if len(lines) > 6:
                print("  " + DIM + "... i %d dalszych w tym rekordzie" % (len(lines) - 6) + OFF)
    print("\nTrafień w rekordach: %d." % total)
    return 0


# ----------------------------------------------------------------- diff
def git_show(ref, path):
    r = subprocess.run(["git", "-c", "safe.directory=" + ROOT.replace(os.sep, "/"),
                        "show", "%s:%s" % (ref, path)],
                       capture_output=True, cwd=ROOT)
    return r.stdout.decode("utf-8", "replace") if r.returncode == 0 else None


def parse_frontmatter_text(text):
    import tempfile
    fd, tmp = tempfile.mkstemp(suffix=".md")
    os.close(fd)
    try:
        atoms.write_text(tmp, text)
        return atoms.frontmatter(tmp)
    finally:
        os.unlink(tmp)


def cmd_diff(args):
    if len(args) not in (1, 2) or (len(args) == 2 and args[1] != "--fm"):
        print("life diff <tag-albo-commit> [--fm]")
        return 2
    ref = args[0]
    if git_show(ref, "README.md") is None and git_show(ref, "build.py") is None:
        print("Nie da się odczytać %r z gita." % ref)
        return 1
    fm = args[1:] == ["--fm"]
    kinds = atoms.FM_KINDS if fm else atoms.KINDS
    index = atoms.load_all(kinds)

    r = subprocess.run(["git", "-c", "safe.directory=" + ROOT.replace(os.sep, "/"),
                        "ls-tree", "-r", "--name-only", ref],
                       capture_output=True, cwd=ROOT)
    old_paths = {p for p in r.stdout.decode("utf-8", "replace").split("\n")
                 if p.rpartition("/")[0] in kinds and p.endswith(".md")}

    old_by_id, changed = {}, []
    for path in sorted(old_paths):
        text = git_show(ref, path)
        if not text:
            continue
        fields, body = parse_frontmatter_text(text)
        if fields and "id" in fields:
            old_by_id[fields["id"]] = (fields, body, path)

    added = sorted(set(index) - set(old_by_id))
    removed = sorted(set(old_by_id) - set(index))

    for aid in sorted(set(index) & set(old_by_id)):
        new, (old, old_body, _) = index[aid]["fields"], old_by_id[aid]
        for field in sorted((old.keys() | new.keys()) - NOT_STATEMENTS):
            a, b = old.get(field), new.get(field)
            if isinstance(a, list) or isinstance(b, list):
                a = ",".join(a or []) if isinstance(a, list) else (a or "")
                b = ",".join(b or []) if isinstance(b, list) else (b or "")
            if (a or "") != (b or ""):
                changed.append((aid, field, a or "-", b or "-"))

    head(("Rekordy toru pamięci funkcjonalnej od %s" if fm else "Zmiany znaczenia od %s") % ref)
    if added:
        print("\n  %sDodane (%d)%s" % (BOLD, len(added), OFF))
        for aid in added:
            print("    %-8s %-11s %s" % (aid, index[aid]["kind"],
                                         atoms.one_line(title_of(index[aid]), 70)))
    if removed:
        print("\n  %sUsunięte (%d)%s" % (BOLD, len(removed), OFF))
        for aid in removed:
            print("    %-8s %s" % (aid, atoms.one_line(
                old_by_id[aid][0].get("title", ""), 70)))
    if changed:
        print("\n  %sZmienione pola (%d)%s" % (BOLD, len(changed), OFF))
        for aid, field, a, b in changed:
            print("    %-8s %-14s %s -> %s" % (aid, field,
                  atoms.one_line(a, 30), atoms.one_line(b, 30)))

    old_expect = git_show(ref, "manuscript/EXPECT.json")
    new_expect = atoms.read_text(os.path.join(ROOT, "manuscript", "EXPECT.json"))
    if not fm and old_expect is not None and old_expect != new_expect:
        import json
        o, n = json.loads(old_expect), json.loads(new_expect)
        print("\n  %sEXPECT.json%s" % (BOLD, OFF))
        for block in sorted(set(o) | set(n)):
            if o.get(block) != n.get(block):
                ov = (o.get(block) or {}).get("total") if isinstance(o.get(block), dict) else None
                nv = (n.get(block) or {}).get("total") if isinstance(n.get(block), dict) else None
                print("    %-14s razem %s -> %s" % (block, ov, nv))

    if not (added or removed or changed):
        print("  " + DIM + "nic: żaden rekord nie zmienił się w żadnym śledzonym polu" + OFF)
    elif not fm:
        print("\n  " + DIM + "Gotowe do wklejenia jako wiersz historii zmian, Suplement H." + OFF)
    return 0


def cmd_levels(args):
    """Each register record's evidentiary level against how far its sources were
    read. The two drifted apart for four versions and nothing could see it,
    because records carried no machine-readable source at all."""
    import refs
    bib = refs.load_bib()
    index = atoms.load_all()
    LEVELS = {"1": 1, "2": 2, "2-3": 3, "3": 3, "4": 4, "N": None}
    # a record is only as good as its BEST source: one full reading establishes
    # a fact, and a second partial reading does not weaken it
    RANK = {"full text": 3, "abstract": 2, "search extract": 1, "secondary": 0}

    def sort_key(a):
        top = LEVELS.get(str(a["fields"].get("level")))
        return (0 if top is None else 1, -(top or 0), a["id"])

    recs = sorted((a for a in index.values() if a["kind"] == "record"), key=sort_key)
    head("Wpisy rejestru (%d) według poziomu dowodowego" % len(recs))
    print("  %-5s %-6s %-18s %s" % ("id", "poziom", "najlepszy odczyt", "źródła"))
    gaps = []
    for a in recs:
        fm = a["fields"]
        keys = atoms.aslist(fm, "cites")
        raw = str(fm.get("level", "?"))
        top = LEVELS.get(raw)
        best, label = -2, DIM + "bez źródła" + OFF
        for k in keys:
            lvl = (bib.get(k) or {}).get("readinglevel") or "niepodany"
            if RANK.get(lvl, -1) > best:
                best, label = RANK.get(lvl, -1), lvl
        if not keys:
            gaps.append(a["id"])
        flag = ""
        if keys and top == 4 and best < 3:
            flag = "  <-- poziom 4 na źródle nieprzeczytanym w całości"
        elif keys and top is not None and top >= 3 and best < 2:
            flag = "  <-- poziom 3 na źródle wtórnym"
        print("  %-5s %-6s %-18s %s%s"
              % (a["id"], raw, label, ", ".join(keys) or "-", flag))
    if gaps:
        print()
        print("  " + DIM + "Wpisów bez źródła: %d (%s). Dla nich publikacji nie ma"
              "\n  w żadnym polu, w prozie ani w kolumnie. Zobacz life unsourced."
              % (len(gaps), ", ".join(gaps)) + OFF)
    return 0


def cmd_unsourced(args):
    """Register records that cite no source, with candidates to check.

    Sixteen of twenty-one records name no paper in frontmatter, prose or the
    rendered table. The entities are not in doubt -- viroids and obelisks are
    not contested objects -- but a paper whose discipline is that a citation
    carries its reading level cannot hold a register of unsourced records.

    Assigning them is research, not transcription: for these records the paper
    is in no field, no prose and no rendered column, so it means going back to
    whatever was read when the record was made. What this command can do is
    narrow the search honestly, by listing the bibliography keys cited by
    CLAIMS whose text names the same entity. Those are candidates to verify,
    never citations to adopt."""
    index = atoms.load_all()
    recs = [a for a in index.values()
            if a["kind"] == "record" and not atoms.aslist(a["fields"], "cites")]
    claims = [a for a in index.values() if a["kind"] == "clue"]
    head("Wpisy rejestru bez żadnego źródła: %d" % len(recs))
    for a in sorted(recs, key=lambda a: a["id"]):
        entity = (a["fields"].get("entity") or "").strip()
        # match on the entity's distinctive words, not the whole string, and
        # ignore words too common to mean anything
        words = [w.lower().strip("[]()*\\,.") for w in entity.split()]
        words = [w for w in words
                 if len(w) > 4 and w not in ("viruses", "virus", "unassigned",
                                             "contested", "circular", "ribozymes",
                                             "ribozyme", "yeast", "prion")]
        keys = set()
        for c in claims:
            text = (c["body"] + " " + str(c["fields"].get("statement", ""))).lower()
            if any(w in text for w in words):
                keys |= set(atoms.aslist(c["fields"], "cites"))
        print("  %-4s %-30s %s" % (a["id"], atoms.one_line(entity, 30),
                                   DIM + "nie znaleziono kandydata" + OFF if not keys
                                   else ", ".join(sorted(keys)[:6])
                                   + ("" if len(keys) <= 6 else " (+%d)" % (len(keys) - 6))))
    print()
    print("  " + DIM + "Kandydaci to klucze cytowane przez przesłanki nazywające ten sam obiekt."
          "\n  To tropy do sprawdzenia z wpisem, a nie cytowania do przyjęcia."
          + OFF)
    return 0


def cmd_provenance(args):
    """How far the sources under each claim were actually read.

    The register lost three level 4 records in v3.6 because they rested on
    abstracts and nothing could compute that. This is the same question asked
    of the claims, where it matters more: the nine power-2 clues are the only
    ones that discriminate the hypothesis from the standard view.
    """
    import refs
    bib = refs.load_bib()
    RANK = {"full text": 3, "abstract": 2, "search extract": 1, "secondary": 0}
    NAME = {3: "przeczytane w całości", 2: "tylko abstrakt", 1: "wyciąg z wyszukiwania",
            0: "źródło wtórne", -1: "brak poziomu odczytu", -2: "brak źródła"}
    rows = []
    for _, fm, body in atoms.load("claims"):
        if not fm:
            continue
        keys = atoms.aslist(fm, "cites")
        best = -2
        for k in keys:
            lvl = (bib.get(k) or {}).get("readinglevel")
            best = max(best, RANK.get(lvl, -1) if lvl else -1)
        rows.append((fm["id"], str(fm.get("certainty")), str(fm.get("discriminates")),
                     keys, best))

    head("Przesłanki (%d) według tego, jak daleko przeczytano ich najlepsze źródło" % len(rows))
    tally = {}
    for _, _, _, _, best in rows:
        tally[best] = tally.get(best, 0) + 1
    for lvl in sorted(tally, reverse=True):
        print("  %-28s %d" % (NAME[lvl], tally[lvl]))

    disc = [r for r in rows if r[2] == "2"]
    print()
    head("Przesłanki rozróżniające (%d), w całości" % len(disc))
    for cid, cert, power, keys, best in sorted(disc):
        flag = "" if best >= 2 else "  <--"
        print("  %-6s %s%s  %-28s %s%s"
              % (cid, cert, power, NAME[best], ", ".join(keys) or "-", flag))
    weak = sum(1 for r in disc if r[4] < 2)
    if weak:
        print()
        print("  " + DIM + "%d z %d przesłanek rozróżniających opiera się na źródłach bez"
              "\n  zapisanego poziomu odczytu albo bez źródła. To ta sama wada,"
              "\n  która w v3.6 kosztowała rejestr trzy wpisy na poziomie 4,"
              "\n  tutaj w miejscu, które niesie argument." % (weak, len(disc)) + OFF)
    return 0


def cmd_work(args):
    """The programme partitioned by what each question needs before it can start.

    The division of labour was in CLAUDE.md and in no record, so it could not
    be computed and the questions read as though this project were going to do
    all of them. `data` is the only value that means we can do it unaided.
    """
    if args not in ([], ["--fm"]):
        print("life work [--fm]")
        return 2
    index = atoms.load_all(atoms.FM_KINDS if args else atoms.KINDS)
    live = [a for a in index.values()
            if a["kind"] == "question"
            and a["fields"]["status"] in ("open", "proposed")]
    GLOSS = [
        ("data", "dane publiczne, opublikowana literatura albo samo to repozytorium"),
        ("access", "pełny tekst, zbiór danych albo uprawnienie niedostępne stąd"),
        ("laboratory", "praca przy stole: enzymy, odczyty, kontrole"),
        ("field", "wyjazd i sezon"),
        ("author", "decyzja o zakresie albo kontakt z innymi ludźmi"),
        ("person", "drugi oceniający; samoocena tego nie zamknie"),
    ]
    scope = " toru pamięci funkcjonalnej" if args else ""
    head("Żywe pytania%s (%d) według tego, czego każde potrzebuje najpierw" % (scope, len(live)))
    for key, gloss in GLOSS:
        group = sorted((a for a in live if key in atoms.aslist(a["fields"], "needs")),
                       key=lambda a: a["id"])
        if not group:
            continue
        print()
        print("  %s — %s" % (key.upper(), gloss))
        for a in group:
            others = [w for w in atoms.aslist(a["fields"], "needs") if w != key]
            tail = DIM + "  (także %s)" % ", ".join(others) + OFF if others else ""
            print("    %-6s %s%s"
                  % (a["id"], atoms.one_line(a["fields"]["title"].strip('"'), 76), tail))

    unaided = [a for a in live
               if atoms.aslist(a["fields"], "needs") == ["data"]]
    print()
    print("  " + DIM + "%d z %d żywych pytań potrzebuje samych danych, więc %d nie da się "
          "zacząć\n  bez laboratorium, sezonu, dostępu albo decyzji, która nie "
          "należy do mnie." % (len(unaided), len(live), len(live) - len(unaided)) + OFF)
    return 0


COMMANDS = {
    "stat": cmd_stat, "show": cmd_show, "thread": cmd_thread,
    "cites": cmd_cites, "uncited": cmd_uncited, "orphans": cmd_orphans,
    "blocked": cmd_blocked, "levels": cmd_levels, "unsourced": cmd_unsourced, "provenance": cmd_provenance, "work": cmd_work, "grep": cmd_grep, "diff": cmd_diff,
}


def main(argv):
    if not argv or argv[0] in ("-h", "--help", "help"):
        print(__doc__.strip())
        return 0
    cmd = COMMANDS.get(argv[0])
    if not cmd:
        print("Nieznane polecenie %r. Dostępne: %s" % (argv[0], ", ".join(sorted(COMMANDS))))
        return 2
    return cmd(argv[1:])


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
