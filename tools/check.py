#!/usr/bin/env python3
"""Validate the repository. The manuscript is tested like code.

What the prose asserts about the records lives in `manuscript/EXPECT.json`,
not in this file. Each expected value is computed from the atoms and
compared, and each phrase listed there must occur in the manuscript — so a
regrading is a change to data in three visible places, and this says which
of them disagrees.

Checks:

  frontmatter  every atom has the fields its kind requires
  sections     every `## ` heading of every record is read by a named renderer
  statement    every clue, register record and index entry says whether its statement
               was found in what was read (D-0032), and EXPECT.json counts them
  numbers      every number listed in manuscript/NUMBERS.json stands in the section it
               names, with where it comes from and whether it was found there
  precision    every way a result can be inexact listed in manuscript/PRECISION.json has its
               fields, and every case it says was met here quotes words that stand in the
               file it names (D-0036)
  grades       the claim distribution matches EXPECT.json
  counts       conjecture and register counts match EXPECT.json
  prose        every phrase EXPECT.json lists occurs in the manuscript
  refs         every thread, question, claim, decision reference resolves
  cites        every citation key exists; every claim cites or says why not
  decisions    none is active alongside one it supersedes
  questions    status matches steps; the questions do not wait on each other in a cycle
  levels       register levels use the vocabulary; a level 4 record names a source
  text         no unsubstituted format token; no table split from its rows
  identifiers  no identifier carried by two records; files named after their
               identifier; no retired identifier in use (D-0027)
  entities     the index of objects: one entry per object, unique namespaced
               aliases, every register record and atlas case indexed (D-0028);
               a stage from the axis, with its basis in the entry (D-0030)
  research     local links and main-record references in the merged method
               directories resolve
  paths        cited repository paths exist; retired file names do not appear
  bibliography every DOI agrees with Europe PMC's record of it on year and title; no two
               entries on one DOI unless one is marked the other's `sameas`
  build        the committed build is what the sources produce now

Exit status is non-zero if any check fails.

Usage:
    python tools/check.py [--quiet] [--sources-only]

--sources-only skips the build comparison. build.py uses it before building,
since sources that were just edited are by definition ahead of the build.
"""

import json
import os
import re
import subprocess
import sys
from collections import Counter
from pathlib import Path
from urllib.parse import unquote, urlsplit

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import atoms  # noqa: E402

ROOT = atoms.ROOT
QUIET = "--quiet" in sys.argv

REQUIRED = {
    "clue": ["id", "kind", "thread", "certainty", "discriminates", "strength", "status",
             "statement"],
    "thread": ["id", "kind", "name", "line", "status"],
    "decision": ["id", "kind", "title", "status", "introduced"],
    "question": ["id", "kind", "title", "status", "threads", "needs"],
    "conjecture": ["id", "kind", "clues"],
    "record": ["id", "kind", "entity", "origin", "level", "signatures", "novelty", "statement"],
    "entity": ["id", "kind", "name", "aliases", "role", "stage", "introduced", "statement"],
    "task": ["id", "kind", "title", "status", "sort", "needs", "raised", "section", "checked"],
}
RETIRED = ["paper.md", "supplements.md", "references.md"]
SCAN_SKIP = ("build", "sources", ".git", "external")  # external/ is ignored by git: fetched inputs, and worktrees

failures, notes = [], []


def fail(check, message):
    failures.append((check, message))


def ok(check, message):
    notes.append((check, message))


def failed(check):
    return any(c == check for c, _ in failures)


def main():
    claims = atoms.load("claims")
    threads = atoms.load("threads")
    decisions = atoms.load("decisions")
    questions = atoms.load("questions")
    conjectures = atoms.load("conjectures")
    records = atoms.load("register")
    tasks = atoms.load("tasks")
    groups = (claims, threads, decisions, questions, conjectures, records, tasks)
    fm_questions = atoms.load(atoms.FM_QUESTIONS)
    entities = atoms.load("entities")

    expect_path = os.path.join(ROOT, "manuscript", "EXPECT.json")
    expect = json.loads(atoms.read_text(expect_path)) if os.path.exists(expect_path) else {}
    man = atoms.manuscript_text()

    # frontmatter
    for group in (*groups, fm_questions, entities):
        for path, fm, _ in group:
            if fm is None:
                fail("frontmatter", "%s has no frontmatter" % path)
                continue
            for field in REQUIRED.get(fm.get("kind"), []):
                if field not in fm:
                    fail("frontmatter", "%s (%s) lacks %s" % (path, fm.get("kind"), field))
    if not failed("frontmatter"):
        ok("frontmatter", "%d atoms, all with the fields their kind requires"
           % (sum(len(g) for g in groups) + len(fm_questions) + len(entities)))

    # sections
    # A heading the renderers do not know stays in the record and reaches no output. In version
    # 5.31, 25 of 45 question files held 103,322 characters under such headings. atoms.SECTIONS
    # is the one table saying where each section of each kind comes out. A kind whose table
    # holds the catch-all REST (questions, which render every section whole in Supplement L)
    # cannot fail here by design; a kind marked NOWHERE is a declared gap, listed in TODO.md.
    seen_sections, seen_records = 0, 0
    for group in (claims, threads, decisions, questions, conjectures, records, entities,
                  fm_questions, tasks):
        for path, fm, body in group:
            if not fm:
                continue
            kind = fm.get("kind")
            if kind not in atoms.SECTIONS:
                fail("sections", "%s is of kind %r, which atoms.SECTIONS does not describe: "
                                 "nothing says where its sections come out" % (path, kind))
                continue
            seen_records += 1
            seen_sections += len(atoms.section_names(body))
            for heading in atoms.unread_sections(kind, body):
                fail("sections", "%s carries '## %s', which no renderer reads: it stays in the "
                                 "record and reaches neither build/paper.md nor "
                                 "build/supplements.md. Either render it or name its reader "
                                 "in atoms.SECTIONS" % (path, heading))
    if not failed("sections"):
        ok("sections", "%d `## ` headings across %d records, each read by a named renderer"
           % (seen_sections, seen_records))

    # grades
    power, cert_at_2 = Counter(), Counter()
    for _, fm, _ in claims:
        if fm:
            power[fm["discriminates"]] += 1
            if fm["discriminates"] == "2":
                cert_at_2[fm["certainty"]] += 1
    ec = expect.get("claims", {})
    if ec:
        want_power = {str(k): v for k, v in ec.get("by_power", {}).items()}
        want_cert = ec.get("certainty_at_power_2", {})
        if ec.get("total") != len(claims):
            fail("grades", "EXPECT.json says %s claims, the atoms number %d"
                 % (ec.get("total"), len(claims)))
        if dict(power) != want_power:
            fail("grades", "by power the atoms give %s, EXPECT.json says %s"
                 % (dict(sorted(power.items())), want_power))
        if dict(cert_at_2) != want_cert:
            fail("grades", "certainty at power 2: atoms give %s, EXPECT.json says %s"
                 % (dict(sorted(cert_at_2.items())), want_cert))
        if not failed("grades"):
            ok("grades", "%d claims: %s at power 2, %s at 1, %s at 0; at power 2: %s"
               % (len(claims), power["2"], power["1"], power["0"],
                  ", ".join("%s=%d" % (k, cert_at_2[k]) for k in "ABC")))
    else:
        fail("grades", "manuscript/EXPECT.json is missing or has no claims block")

    # The statement against the source (D-0032). A reading level says how far a
    # source was read and never said whether the clue's own words are in it.
    import refs as _refs
    _bib = _refs.load_bib()
    read = ("full text", "abstract", "search extract")
    by_kind = {}
    plural = {"clue": "clues", "record": "records", "entity": "entries"}
    steps_of_the_axis = ("formation", "maintenance", "heredity", "lineage")
    # D-0032 point 6: the rule is general. The clues from version 5.24, the register from 5.33,
    # the index of objects from 5.34.
    for kind, group in (("clue", claims), ("record", records), ("entity", entities)):
        by_state = Counter()
        for path, fm, body in group:
            if not fm or "statement" not in fm:
                continue  # the frontmatter check has said so
            state = fm["statement"]
            if state not in atoms.STATEMENT:
                fail("statement", "%s has statement %r; the states are %s"
                     % (path, state, ", ".join(atoms.STATEMENT)))
                continue
            by_state[state] += 1
            if not atoms.section(body, atoms.STATEMENT_SECTION):
                fail("statement", "%s says nothing under '## %s': what the statement was "
                                  "compared with and what was not found"
                     % (path, atoms.STATEMENT_SECTION))
            if kind == "entity":
                # An entry rests its step on a statement of the atlas or of the track, written
                # in it. One known only from a register record quotes nothing, so it can only
                # be not compared; one placed on a step cannot be, or the step rests on nothing.
                named = any(a.startswith(("atlas:", "fm:")) for a in atoms.aslist(fm, "aliases"))
                if state != "not compared" and not named:
                    fail("statement", "%s gives %s as %r and names neither the atlas nor the "
                                      "track, so there was nothing to compare it with"
                         % (path, atoms.STATEMENT_OF[kind], state))
                if state == "not compared" and fm.get("stage") in steps_of_the_axis:
                    fail("statement", "%s is placed on a step and was compared with nothing: "
                                      "a placement rests on a statement of its source "
                                      "written in the entry" % path)
            elif state != "not compared" and not any(
                    (_bib.get(k) or {}).get("readinglevel") in read
                    for k in atoms.aslist(fm, "cites")):
                fail("statement", "%s gives %s as %r and cites no source read as far "
                                  "as a search extract, so there was nothing to compare it with"
                     % (path, atoms.STATEMENT_OF[kind], state))
        by_kind[kind] = by_state
    es = expect.get("statement", {})
    if not es:
        fail("statement", "manuscript/EXPECT.json has no statement block")
    else:
        for kind, by_state in by_kind.items():
            got = {s: by_state[s] for s in atoms.STATEMENT}
            want = (es.get("by_state") or {}).get(kind)
            if got != want:
                fail("statement", "by state the atoms give %s for the %s, EXPECT.json says %s"
                     % (got, plural[kind], want))
    if not failed("statement"):
        ok("statement", "; ".join(
            "%d %s: %s" % (sum(c.values()), plural[kind], ", ".join(
                "%d %s" % (c[s], s) for s in atoms.STATEMENT))
            for kind, c in by_kind.items()))

    # The numbers in the paper's own sentences (D-0032 point 6, the third place). One direction only:
    # every listed number stands in the section it names. A number added to the prose and left out of the
    # file is not caught, and Section 19.2c says so.
    if not os.path.exists(atoms.NUMBERS_PATH):
        fail("numbers", "manuscript/NUMBERS.json is missing")
        nums = []
    else:
        nums = atoms.load_numbers()
    n_state, n_ids, n_files = Counter(), set(), {}
    for n in nums:
        nid = n.get("id", "(no id)")
        absent = [f for f in atoms.NUMBER_FIELDS if f not in n]
        if absent:
            fail("numbers", "%s lacks %s" % (nid, ", ".join(absent)))
            continue
        if nid in n_ids:
            fail("numbers", "%s is used twice" % nid)
        n_ids.add(nid)
        for field, vocab in (("origin", atoms.NUMBER_ORIGIN), ("read_by", atoms.NUMBER_READ_BY),
                             ("level", atoms.NUMBER_LEVEL), ("state", atoms.STATEMENT)):
            if n[field] not in vocab:
                fail("numbers", "%s has %s %r; the values are %s" % (nid, field, n[field], ", ".join(vocab)))
        if n["state"] in atoms.STATEMENT:
            n_state[n["state"]] += 1
        if not n["note"].strip():
            fail("numbers", "%s says nothing of what it was compared with and what was not found" % nid)
        if n["file"] not in n_files:
            p = os.path.join(ROOT, n["file"])
            n_files[n["file"]] = open(p, encoding="utf-8").read() if os.path.exists(p) else None
        body = n_files[n["file"]]
        if body is None:
            fail("numbers", "%s names %s, which does not exist" % (nid, n["file"]))
        else:
            part = atoms.section_slice(body, n["section"])
            if part is None:
                fail("numbers", "%s names section %s of %s, which has no such heading"
                     % (nid, n["section"], n["file"]))
            elif atoms.squash_md(n["text"]) not in atoms.squash_md(part):
                fail("numbers", "%s gives text that is not in section %s of %s: %r"
                     % (nid, n["section"], n["file"], n["text"]))
        if n["state"] != "not compared":
            if not n["compared_with"]:
                fail("numbers", "%s gives its state as %r and names nothing it was compared with"
                     % (nid, n["state"]))
            for c in n["compared_with"]:
                if not os.path.exists(os.path.join(ROOT, c)):
                    fail("numbers", "%s compares with %s, which does not exist" % (nid, c))
            if n["read_by"] == "audit" and not any(c.startswith("sources/audit/") for c in n["compared_with"]):
                fail("numbers", "%s was read by the audit and is not compared with the audit" % nid)
    en = expect.get("numbers", {})
    if not en:
        fail("numbers", "manuscript/EXPECT.json has no numbers block")
    else:
        got_n = {s: n_state[s] for s in atoms.STATEMENT}
        if got_n != en.get("by_state"):
            fail("numbers", "by state the numbers give %s, EXPECT.json says %s" % (got_n, en.get("by_state")))
        if sorted({n.get("section") for n in nums}) != sorted(en.get("sections", [])):
            fail("numbers", "the numbers cover sections %s, EXPECT.json says the sections covered are %s"
                 % (sorted({n.get("section") for n in nums}), en.get("sections")))
    if not failed("numbers"):
        ok("numbers", "%d numbers in sections %s: %s" % (
            len(nums), ", ".join(sorted({n["section"] for n in nums})),
            ", ".join("%d %s" % (n_state[s], s) for s in atoms.STATEMENT)))

    # The ways a result can be inexact (D-0036): the one list of EVIDENCE_GAPS.md that no record holds.
    # Bound to the records in one direction: a case it says was met here quotes words of the file it names.
    if not os.path.exists(atoms.PRECISION_PATH):
        fail("precision", "manuscript/PRECISION.json is missing")
    else:
        try:
            prec = atoms.load_precision()
        except ValueError as error:
            prec = None
            fail("precision", "manuscript/PRECISION.json cannot be read: %s" % error)
        if prec is not None:
            for message in atoms.precision_problems(prec):
                fail("precision", "manuscript/PRECISION.json: " + message)
            if not failed("precision"):
                ok("precision", "%d ways a result can be inexact; %d cases quoted from the records, each "
                                "found in the file it names; %d never looked for"
                   % (len(prec), sum(len(r["seen"]) for r in prec),
                      sum(1 for r in prec if r["looked_for"] == "never")))

    # counts for conjectures and the register
    if conjectures or records:
        ej, er = expect.get("conjectures", {}), expect.get("register", {})
        natural, hu = [], []
        if conjectures and ej.get("total") != len(conjectures):
            fail("counts", "EXPECT.json says %s conjectures, the atoms number %d"
                 % (ej.get("total"), len(conjectures)))
        if records:
            natural = [fm for _, fm, _ in records if fm and fm.get("origin") != "laboratory"]
            hu = [fm for fm in natural if "HU" in atoms.aslist(fm, "signatures")]
            got = {"total": len(records), "natural": len(natural), "host_unknown": len(hu)}
            if "at_level_4" in er:
                got["at_level_4"] = sum(1 for _, fm, _ in records
                                        if fm and str(fm.get("level")) == "4")
            for key, value in got.items():
                if er.get(key) != value:
                    fail("counts", "register %s: atoms give %d, EXPECT.json says %s"
                         % (key, value, er.get(key)))
        # The index of objects: three numbers the prose quotes (D-0030).
        ee = expect.get("entities", {})
        if ee:
            steps = ("formation", "maintenance", "heredity", "lineage")
            placed = [fm for _, fm, _ in entities if fm and fm.get("stage") in steps]
            got_e = {"total": len(entities), "on_a_step": len(placed),
                     "candidates_beyond_formation": sum(
                         1 for fm in placed
                         if fm.get("role") == "candidate" and fm.get("stage") != "formation")}
            for key, value in got_e.items():
                if ee.get(key) != value:
                    fail("counts", "entities %s: the entries give %d, EXPECT.json says %s"
                         % (key, value, ee.get(key)))
        if not failed("counts"):
            bits = []
            if conjectures:
                bits.append("%d conjectures" % len(conjectures))
            if records:
                bits.append("%d register records, %d natural, %d without a demonstrated host"
                            % (len(records), len(natural), len(hu)))
            ok("counts", "; ".join(bits))

    # prose. A phrase is looked for in what the paper says now, the struck passages taken out:
    # every correction here strikes the old sentence and leaves it standing, so a phrase looked
    # for in the whole text was found in its own strike-through. One was, from the regrading of
    # clue 7.1 in version 5.203 until the review of 3 December 2026 (T-0357).
    phrases = []
    for block in expect.values():
        if isinstance(block, dict):
            phrases += block.get("phrases", [])
    live = atoms.without_struck(man)
    for phrase in phrases:
        if phrase not in live:
            if phrase in man:
                fail("prose", "the manuscript holds %r only struck through — the sentence that "
                              "quotes the count was corrected and manuscript/EXPECT.json still "
                              "names the old one" % phrase)
            else:
                fail("prose", "the manuscript does not contain %r — a count changed "
                              "without the sentence that quotes it" % phrase)
    if phrases and not failed("prose"):
        ok("prose", "all %d phrases that quote a count are present" % len(phrases))

    # refs
    ids = {
        "thread": {fm["id"] for _, fm, _ in threads if fm},
        "question": {fm["id"] for _, fm, _ in questions if fm},
        "decision": {fm["id"] for _, fm, _ in decisions if fm},
        "claim": {fm["id"] for _, fm, _ in claims if fm},
    }
    for path, fm, _ in claims:
        if fm and fm["thread"] not in ids["thread"]:
            fail("refs", "%s points at unknown thread %s" % (path, fm["thread"]))
    for path, fm, _ in questions:
        if not fm:
            continue
        for t in atoms.aslist(fm, "threads"):
            if t not in ids["thread"]:
                fail("refs", "%s points at unknown thread %s" % (path, t))
        for key in ("blocks", "blocked_by"):
            for q in atoms.aslist(fm, key):
                if q not in ids["question"]:
                    fail("refs", "%s %s points at unknown question %s" % (path, key, q))
    for path, fm, _ in threads:
        for c in atoms.aslist(fm or {}, "claims"):
            if c not in ids["claim"]:
                fail("refs", "%s lists unknown claim %s" % (path, c))
    for path, fm, _ in decisions:
        for d in atoms.aslist(fm or {}, "supersedes"):
            if d not in ids["decision"]:
                fail("refs", "%s supersedes unknown decision %s" % (path, d))
    for path, fm, _ in conjectures:
        for c in atoms.aslist(fm or {}, "clues"):
            if c not in ids["claim"]:
                fail("refs", "%s rests on unknown clue %s" % (path, c))
    # A clue that no conjecture rests on says why (version 5.65, the author's answer to the
    # finding of `life orphans`: 28 of 81 clues carried no weight in any argument as recorded
    # and nothing said so). A clue that a conjecture does rest on must not still say it
    # rests on none, or the reason outlives the thing it explains.
    resting = set()
    for _, fm, _ in conjectures:
        resting |= set(atoms.aslist(fm or {}, "clues"))
    n_reasons = 0
    for path, fm, _ in claims:
        if not fm or fm.get("kind") != "clue":
            continue
        reason = str(fm.get("no_conjecture_because", "")).strip()
        if fm.get("id") in resting and reason:
            fail("orphans", "%s says no conjecture rests on it (no_conjecture_because), and a conjecture does" % path)
        elif fm.get("id") not in resting and not reason:
            fail("orphans", "%s is in no conjecture and gives no no_conjecture_because" % path)
        n_reasons += 1 if reason else 0
    if not failed("orphans"):
        ok("orphans", "%d clues are in no conjecture and each says why" % n_reasons)
    # The bibliography. A reading level has one spelling, because every count of
    # how far the sources were read is a count of these strings; and one work has
    # one entry to cite, because its reading level otherwise depends on the key.
    import refs as bibliography
    bib = bibliography.load_bib()
    levels = ("full text", "abstract", "search extract", "secondary")
    by_title = {}
    for key, rec in bib.items():
        level = rec.get("readinglevel")
        if level and level not in levels:
            fail("refs", "references.bib: %s has reading level %r; the levels are %s"
                 % (key, level, ", ".join(levels)))
        title = re.sub(r"[^a-z0-9]+", " ", rec.get("title", "").lower()).strip()
        if title:
            by_title.setdefault(title, []).append(key)
    for title, keys in sorted(by_title.items()):
        unmarked = [k for k in keys if bib[k].get("sameas") not in keys]
        if len(unmarked) > 1:
            fail("refs", "references.bib: %s carry one title; all but one need sameas = {the entry to cite}"
                 % " and ".join(sorted(unmarked)))
    if not failed("refs"):
        ok("refs", "every thread, question, claim and decision reference resolves")

    # The bibliography against what Europe PMC said of each DOI (version 5.43; the snapshot was taken again on
    # 3 December 2026 by analysis/doi_snapshot.py, task T-0132, and the one of 1 December is kept beside it). One DOI,
    # one work: a year within one of the record's and a title that shares most of its words with the record's, and no
    # two entries on one DOI unless one says it is the other (`sameas`). An entry whose DOI the snapshot does not
    # hold is counted, not failed: that is what a new entry is until the snapshot is taken again, and what a DOI
    # that Europe PMC does not hold stays. The day is named once, here.
    snap_day, snap_said = "2026-12-03", "3 December 2026"
    snap_path = os.path.join(atoms.ROOT, "sources", "abstracts", "doi-check-%s.json" % snap_day)
    if not os.path.exists(snap_path):
        fail("bibliography", "sources/abstracts/doi-check-%s.json is missing" % snap_day)
        snap = {}
    else:
        with open(snap_path, encoding="utf-8") as fh:
            snap = json.load(fh)["records"]

    def _words(t):
        t = re.sub(r"</?[a-zA-Z][^>]*>", "", t or "")
        return set(w for w in re.sub(r"[^a-z0-9]+", " ", t.lower()).split() if len(w) > 2)

    on_doi, agree, unseen = {}, 0, 0
    for key, rec in bib.items():
        doi = (rec.get("doi") or "").strip().lower()
        if not doi:
            continue
        if doi in on_doi and bib[key].get("sameas") != on_doi[doi] and bib[on_doi[doi]].get("sameas") != key:
            fail("bibliography", "references.bib: %s and %s carry one DOI, %s; one needs sameas = {the other}"
                 % (on_doi[doi], key, doi))
        on_doi.setdefault(doi, key)
        got = snap.get(doi)
        if not got:
            unseen += 1
            continue
        year, theirs = str(rec.get("year", "")).strip(), str(got.get("year", "")).strip()
        if year.isdigit() and theirs.isdigit() and abs(int(year) - int(theirs)) > 1:
            fail("bibliography", "references.bib: %s gives the year %s and Europe PMC gives %s for its DOI %s"
                 % (key, year, theirs, doi))
        mine, other = _words(rec.get("title")), _words(got.get("title"))
        if mine and other and len(mine & other) < 0.6 * min(len(mine), len(other)):
            fail("bibliography", "references.bib: the title of %s shares too few words with Europe PMC's title for "
                                 "its DOI %s, which reads %r" % (key, doi, (got.get("title") or "")[:70]))
        if not failed("bibliography"):
            agree += 1
    if not failed("bibliography"):
        ok("bibliography", "%d DOIs agree with Europe PMC on year and title; %d not in the snapshot of %s"
           % (agree, unseen, snap_said))

    # cites
    keys = atoms.bib_keys()
    # A duplicate key is two entries under one name, and whichever the parser
    # reaches first decides what a claim cited. Version 4.7 appended an entry
    # under a key that already existed and every check passed.
    import re as _re
    all_keys = _re.findall(r"^@\w+\{([^,]+),", atoms.read_text(
        os.path.join(ROOT, "references.bib")), _re.M)
    for key in sorted({k for k in all_keys if all_keys.count(k) > 1}):
        fail("cites", "references.bib has %d entries under the key %s; whichever "
                      "the parser reaches first decides what a claim cited"
             % (all_keys.count(key), key))
    with_cites = [(p, fm) for p, fm, _ in claims if fm and "cites" in fm]
    if with_cites:
        for path, fm in with_cites:
            cited = atoms.aslist(fm, "cites")
            for key in cited:
                if key not in keys:
                    fail("cites", "%s cites %s, which is not in references.bib" % (path, key))
            if not cited and not fm.get("uncited_because"):
                fail("cites", "%s cites nothing and gives no uncited_because" % path)
        missing = [p for p, fm, _ in claims if fm and "cites" not in fm]
        if missing:
            fail("cites", "%d claims have no cites field: %s"
                 % (len(missing), ", ".join(missing[:3])))
        if not failed("cites"):
            n = sum(len(atoms.aslist(fm, "cites")) for _, fm in with_cites)
            bare = sum(1 for _, fm in with_cites if not atoms.aslist(fm, "cites"))
            ok("cites", "%d citations from %d claims resolve; %d claims cite nothing "
                        "and say why" % (n, len(with_cites), bare))
    else:
        fail("cites", "no claim carries a cites field; sources are unverifiable strings")

    # decisions
    by_id = {fm["id"]: fm for _, fm, _ in decisions if fm}
    for _, fm, _ in decisions:
        for d in atoms.aslist(fm or {}, "supersedes"):
            other = by_id.get(d)
            if other and other.get("status") == "accepted":
                fail("decisions", "%s supersedes %s, which is still marked accepted"
                     % (fm["id"], d))
    if not failed("decisions"):
        ok("decisions", "%d decisions, none active alongside one it supersedes"
           % len(decisions))

    # questions
    # What a question needs before it can be worked on at all. `data` is the
    # only value that means this project can do it unaided; the field exists
    # to make the proportion computable rather than asserted.
    NEEDS = atoms.NEEDS
    history = "research/functional-memory/QUESTIONS.md"
    declared = set(re.findall(r"^\| (FM-Q\d+) \|", atoms.read_text(os.path.join(ROOT, history)), re.M))
    filed = {Path(path).stem for path, _, _ in fm_questions}
    for missing in sorted(declared - filed):
        fail("questions", "%s declares %s without a current question file" % (history, missing))
    for path, fm, _ in fm_questions:
        if fm and (fm.get("id") != Path(path).stem or fm.get("kind") != "question"
                   or not re.fullmatch(r"FM-Q\d+", Path(path).stem)):
            fail("questions", "%s requires a matching FM question id and kind" % path)
    for path, fm, body in questions + fm_questions:
        if not fm:
            continue
        want = atoms.aslist(fm, "needs")
        if not want:
            fail("questions", "%s has an empty needs field; a question that needs "
                              "nothing cannot be worked on" % path)
        for word in want:
            if word not in NEEDS:
                fail("questions", "%s needs %r, which is not one of %s"
                     % (path, word, ", ".join(NEEDS)))
        status, open_steps = fm.get("status"), body.count("- [ ]")
        if status not in ("open", "proposed", "answered", "closed"):
            fail("questions", "%s has unknown status %r" % (path, status))
        if status in ("open", "proposed") and open_steps == 0:
            fail("questions", "%s is %s but every step is checked" % (path, status))
        # The status is written a second time in the text, on a line of its own. Until version 5.133.1 nothing
        # compared the two, and three questions said one thing in the field and another on the line.
        line = re.search(r"^\*\*Status:\*\* (\S+)", body, re.M)
        if line and line.group(1).strip("·.,*~").lower() != status:
            fail("questions", "%s says %s in its status line and %s in its field; the line is the field "
                              "written a second time, and `life set` changes both" % (path, line.group(1), status))
        if status == "closed" and open_steps > 0:
            fail("questions", "%s is closed with %d unchecked steps; a question with "
                              "residual work is answered, not closed" % (path, open_steps))
    cycle = atoms.find_cycle(atoms.question_prerequisites([fm for _, fm, _ in questions]))
    if cycle:
        fail("questions", "the questions wait on each other in a cycle, %s, so none of them can be first"
                          % " waits on ".join(cycle))
    if not failed("questions"):
        from collections import Counter as _QC
        live = [fm for _, fm, _ in questions
                if fm and fm["status"] in ("open", "proposed")]
        n = _QC()
        for fm in live:
            for word in atoms.aslist(fm, "needs"):
                n[word] += 1
        ok("questions", "%d manuscript questions, steps consistent with status; of %d live, "
                        "%s. Also validated %d functional-memory questions."
           % (len(questions), len(live), ", ".join("%s %d" % kv for kv in sorted(n.items())),
              len(fm_questions)))

    # levels
    # The vocabulary the register uses, and nothing else. "2-3" is a record
    # whose level is bounded but not settled; "N" is documented in Supplement
    # D as no sequence ever obtained, listed but never ranked. A plain integer
    # is the ordinary case. A typo here used to pass silently.
    LEVELS = {"1": 1, "2": 2, "2-3": 3, "3": 3, "4": 4, "N": None}
    # Section 1.4 names four meanings of "new" and says the evidence levels do
    # not catch the difference between them. From v4.3 every record states
    # which it reaches, so a level can no longer be read as a claim about
    # origination. "undetermined" is the register's own reason for existing.
    NOVELTY = ("science", "state", "unit", "strong", "undetermined")
    for path, fm, level_body in records:
        if not fm:
            continue
        raw = str(fm.get("level", ""))
        if raw not in LEVELS:
            fail("levels", "%s has level %r, which is not one of %s"
                 % (path, raw, ", ".join(sorted(LEVELS))))
            continue
        top = LEVELS[raw]
        # The level is written twice, in the field and at the head of the section the register table
        # renders, and they diverged four times. The section must begin with the field's value once its
        # struck passages and bold markers are taken out.
        head = re.sub(r"~~.*?~~", "", atoms.section(level_body, "Level"), flags=re.S).replace("**", "")
        m_head = re.match(r"\s*(N|[0-9](?:-[0-9])?)\b", head)
        if not m_head or m_head.group(1) != raw:
            fail("levels", "%s gives level %r in its field and its Level section begins %r"
                 % (path, raw, m_head.group(1) if m_head else head.strip()[:12]))
        # Level 4 is a claim about a particular paper: that it meets the test
        # of Section 4.3, which is where the requirement is defined. A record
        # making it must name the paper. Three records carried it for four
        # versions on sources read only as abstracts, and nothing could see it
        # because records recorded no source at all.
        if top == 4 and not atoms.aslist(fm, "cites"):
            fail("levels", "%s claims evidentiary level 4 and names no source in "
                           "its frontmatter" % path)
        # A record that names no source says why, as a clue must. Three
        # records could not be sourced after recorded attempts; without this
        # field an unsourced record and a forgotten one look the same.
        if not atoms.aslist(fm, "cites") and not fm.get("uncited_because"):
            fail("levels", "%s cites no source and gives no uncited_because" % path)
        nov = str(fm.get("novelty", ""))
        if nov not in NOVELTY:
            fail("levels", "%s has novelty %r, which is not one of %s"
                 % (path, nov, ", ".join(NOVELTY)))
        elif nov == "strong":
            fail("levels", "%s claims abiogenesis in the strong sense; no record "
                           "in this paper may, and Section 1.4 says why" % path)
    if not failed("levels"):
        at4 = sum(1 for _, fm, _ in records
                  if fm and LEVELS.get(str(fm.get("level"))) == 4)
        sourced = sum(1 for _, fm, _ in records if fm and atoms.aslist(fm, "cites"))
        from collections import Counter as _C
        nov = _C(str(fm.get("novelty")) for _, fm, _ in records if fm)
        ok("levels", "%d records use the level vocabulary; %d at level 4, each "
                     "naming its source; %d of %d name any source; novelty %s"
           % (len(records), at4, sourced, len(records),
              ", ".join("%s=%d" % kv for kv in sorted(nov.items()))))

    # text
    # Two defects that reached a tagged version in v3.6 and stayed for three:
    # a format token left unsubstituted in published prose, and a paragraph
    # inserted between a table's header and its rows. Both are mechanical, so
    # both are checked. The scan covers everything a reader is shown.
    token = re.compile(r"%[sd](?![\w])|%\(\w+\)[sd]|\bVSN\b")
    separator = re.compile(r"^\|(?:\s*:?-{3,}:?\s*\|)+\s*$")
    scan = [os.path.join(ROOT, n) for n in ("README.md", "TODO.md", "docs/GUIDE.md", "tools/readme-template.md")]
    # tasks/ is scanned record by record; tasks/archive/ is not (os.listdir takes the files of one folder): it holds
    # the hand-written TODO.md as it stood at version 5.200 and the report of the migration, old text kept whole.
    for sub in ("manuscript", os.path.join("manuscript", "supplements"),
                os.path.join("manuscript", "companion"), "claims",
                "threads", "decisions", "questions", "conjectures", "register", "tasks"):
        d = os.path.join(ROOT, sub)
        if os.path.isdir(d):
            scan += [os.path.join(d, n) for n in sorted(os.listdir(d)) if n.endswith(".md")]
    for full in scan:
        if not os.path.exists(full):
            continue
        rel = os.path.relpath(full, ROOT).replace(os.sep, "/")
        lines = atoms.read_text(full).split("\n")
        for i, line in enumerate(lines):
            m = token.search(line)
            if m:
                fail("text", "%s:%d carries the unsubstituted token %r"
                     % (rel, i + 1, m.group(0)))
            if separator.match(line.strip()):
                before = lines[i - 1].strip() if i else ""
                after = lines[i + 1].strip() if i + 1 < len(lines) else ""
                if not before.startswith("|"):
                    fail("text", "%s:%d is a table separator with no header row above it"
                         % (rel, i + 1))
                if not after.startswith("|"):
                    fail("text", "%s:%d is a table header with no row beneath it; "
                                 "something was inserted between a table and its rows"
                         % (rel, i + 1))
    if not failed("text"):
        ok("text", "%d files carry no unsubstituted token and no table split from its rows"
           % len(scan))

    # tasks
    # Outstanding work is a kind of record (version 5.201). The fields are those the generator of TODO.md and
    # `life tasks` read, so a value outside the lists here would be listed under no heading or none at all.
    task_ids = set()
    for path, fm, body in tasks:
        if not fm:
            continue
        if not re.fullmatch(r"T-\d{4}", fm.get("id", "")) or Path(path).stem != fm.get("id"):
            fail("tasks", "%s needs an id of the form T-NNNN matching its file name" % path)
        task_ids.add(fm.get("id"))
        if fm.get("status") not in atoms.TASK_STATUS:
            fail("tasks", "%s has status %r; the statuses are %s" % (path, fm.get("status"), ", ".join(atoms.TASK_STATUS)))
        if fm.get("sort") not in atoms.TASK_SORT:
            fail("tasks", "%s has sort %r; the sorts are %s" % (path, fm.get("sort"), ", ".join(atoms.TASK_SORT)))
        if fm.get("checked") not in atoms.TASK_CHECKED:
            fail("tasks", "%s has checked %r; it is %s" % (path, fm.get("checked"), " or ".join(atoms.TASK_CHECKED)))
        want = atoms.aslist(fm, "needs")
        if not want:
            fail("tasks", "%s has an empty needs field; a task that needs nothing cannot be worked on" % path)
        for word in want:
            if word not in atoms.NEEDS:
                fail("tasks", "%s needs %r, which is not one of %s" % (path, word, ", ".join(atoms.NEEDS)))
        title = fm.get("title", "")
        if not str(title).strip() or len(title) > atoms.TASK_TITLE_MAX:
            fail("tasks", "%s has a title of %d characters; it is one line of 1 to %d"
                 % (path, len(title), atoms.TASK_TITLE_MAX))
        for q in atoms.aslist(fm, "questions"):
            if q not in ids["question"]:
                fail("tasks", "%s names question %s, which does not exist" % (path, q))
        if not str(fm.get("raised", "")).strip() or not str(fm.get("section", "")).strip():
            fail("tasks", "%s has an empty raised or section; `unknown` and `none` say that nothing is known" % path)
        if "## The item" not in body:
            fail("tasks", "%s has no '## The item': a task says what it is" % path)
    if not failed("tasks"):
        live = [fm for _, fm, _ in tasks if fm and fm.get("status") == "open"]
        ok("tasks", "%d tasks, %d open (%s), %d not looked at since the migration; each with the fields its kind requires"
           % (len(tasks), len(live), ", ".join("%s %d" % (s, sum(1 for f in live if f.get("sort") == s))
                                                for s in atoms.TASK_SORT),
              sum(1 for f in live if f.get("checked") == "no")))

    # identifiers
    # An identifier means one thing, for good (D-0027). atoms.load_all() keys
    # records by id, so a duplicate would silently replace its twin in every
    # tool; and a withdrawn record's number would be handed to the next one
    # written. Retired identifiers are listed here with what they named.
    RETIRED_IDS = {
        "D-0025": "the withdrawn decision on translation into Polish (Supplement H, 5.1.2 to 5.4)",
    }
    carried = {}
    for group in (*groups, entities):
        for path, fm, _ in group:
            if not fm or "id" not in fm:
                continue
            rid = fm["id"]
            if rid in carried:
                fail("identifiers", "%s and %s both carry the identifier %s"
                     % (carried[rid], path, rid))
            carried[rid] = path
            if rid in RETIRED_IDS:
                fail("identifiers", "%s carries %s, which is retired: it named %s"
                     % (path, rid, RETIRED_IDS[rid]))
            if fm.get("kind") in ("decision", "question", "thread", "record", "entity", "task") \
                    and Path(path).stem != rid:
                fail("identifiers", "%s carries the identifier %s; the file of a %s is "
                                    "named after its identifier" % (path, rid, fm.get("kind")))
    if not failed("identifiers"):
        ok("identifiers", "%d identifiers, each carried by one record; %d retired and unused"
           % (len(carried), len(RETIRED_IDS)))

    # entities
    # The index of objects (D-0028). Three collections number their objects
    # independently, and K1 means three different things among them, so an
    # outside identifier enters the index only with its namespace. The index
    # makes no claim; what is checked is that it is one index: one entry per
    # name, and nothing from the register or the atlas left out.
    NAMESPACES = ("register", "atlas", "fm")
    ROLES = ("candidate", "control", "context", "model")
    STAGES = ("formation", "maintenance", "heredity", "lineage", "unassessed", "not-applicable")
    # The atlas's own contents page: cases 01 to 19 and controls K1 to K3.
    ATLAS_IDS = ["%02d" % n for n in range(1, 20)] + ["K1", "K2", "K3"]
    seen_alias = {}
    for path, fm, _body in entities:
        if not fm:
            continue
        if not re.fullmatch(r"ENT-\d{3}", fm.get("id", "")) or Path(path).stem != fm.get("id"):
            fail("entities", "%s needs an id of the form ENT-NNN matching its file name" % path)
        if fm.get("role") not in ROLES:
            fail("entities", "%s has role %r, which is not one of %s"
                 % (path, fm.get("role"), ", ".join(ROLES)))
        # The axis and its vocabulary are D-0030. A stage other than unassessed
        # must come with its basis written in the entry.
        if fm.get("stage") not in STAGES:
            fail("entities", "%s has stage %r, which is not one of %s (D-0030)"
                 % (path, fm.get("stage"), ", ".join(STAGES)))
        elif "**Stage: %s**" % fm.get("stage") not in _body:
            fail("entities", "%s states stage %s in its fields and gives no matching basis "
                             "in its text (D-0030, point 3)" % (path, fm.get("stage")))
        aliases = atoms.aslist(fm, "aliases")
        if not aliases:
            fail("entities", "%s has no aliases; an entry must say where its object is named" % path)
        for alias in aliases:
            ns, _, local = alias.partition(":")
            if ns not in NAMESPACES or not local:
                fail("entities", "%s has alias %r without a known namespace (%s)"
                     % (path, alias, ", ".join(NAMESPACES)))
            if alias in seen_alias:
                fail("entities", "%s and %s both claim %s; one object, one entry"
                     % (seen_alias[alias], path, alias))
            seen_alias[alias] = path
    register_ids = {fm["id"] for _, fm, _ in records if fm}
    for alias in sorted(a for a in seen_alias if a.startswith("register:")):
        if alias.split(":", 1)[1] not in register_ids:
            fail("entities", "%s names %s, and the register has no such record"
                 % (seen_alias[alias], alias))
    for rid in sorted(register_ids):
        if "register:" + rid not in seen_alias:
            fail("entities", "register record %s has no entry in entities/" % rid)
    for aid in ATLAS_IDS:
        if "atlas:" + aid not in seen_alias:
            fail("entities", "atlas case %s has no entry in entities/" % aid)
    if entities and not failed("entities"):
        ok("entities", "%d objects, %d aliases, each claimed once; all %d register records "
                       "and all %d atlas cases indexed; %d placed on the axis with a stated basis"
           % (len(entities), len(seen_alias), len(register_ids), len(ATLAS_IDS),
              sum(1 for _, fm, _ in entities
                  if fm and fm.get("stage") not in ("unassessed", "not-applicable"))))
    elif not entities:
        fail("entities", "entities/ is empty; D-0028 requires the index")

    # research
    # The method directories merged in v5.1 (D-0024): the functional-memory
    # track and the README files of the archive. They are not evidence and
    # carry no grades, so two things are checked and nothing else: that a
    # local link leads somewhere, and that a reference to a record of the
    # main register names a record that exists. The track numbers its own
    # questions FM-Qnn and its own decisions FM-Dnnn; those are not matched,
    # because the patterns below refuse an identifier preceded by a letter or
    # a hyphen.
    method_files = sorted(Path(ROOT, "research", "functional-memory").rglob("*.md"))
    method_files += sorted(Path(ROOT, "analysis", "archive").rglob("README.md"))
    known = set()
    for group in groups:
        known |= {fm["id"] for _, fm, _ in group if fm}
    record_ref = re.compile(r"(?<![\w-])(Q-\d{3}|D-\d{4}|T-\d{2})\b")
    n_links = n_refs = 0
    for full in method_files:
        rel = full.relative_to(ROOT).as_posix()
        for number, line in enumerate(atoms.read_text(str(full)).split("\n"), 1):
            for href in re.findall(r"\[[^\]\n]*\]\(([^()\s]+)\)", line):
                url = urlsplit(href)
                if url.scheme or url.netloc or not url.path:
                    continue
                target = (full.parent / unquote(url.path)).resolve()
                # a link into build/ can only be checked once the build exists
                if "--sources-only" in sys.argv and Path(ROOT, "build") in target.parents:
                    continue
                n_links += 1
                if not target.exists():
                    fail("research", "%s:%d links to %s, which does not exist"
                         % (rel, number, href))
            for ref in record_ref.findall(line):
                n_refs += 1
                if ref not in known:
                    fail("research", "%s:%d refers to %s, and the main record has "
                                     "no such entry" % (rel, number, ref))
    if not failed("research"):
        ok("research", "%d method files: %d local links resolve and %d references "
                       "to the main record name existing entries"
           % (len(method_files), n_links, n_refs))

    # paths
    cited = set(re.findall(
        r"`((?:analysis|figures|sources|tools|claims|threads|decisions|questions|"
        r"conjectures|register|manuscript|build)/[\w./-]+)`", man))
    for path in sorted(cited):
        if not os.path.exists(os.path.join(ROOT, path)):
            fail("paths", "the manuscript cites %s, which does not exist" % path)
    # The guides link to generated files as well as sources. Check these
    # links in the full validation, when the build outputs should exist.
    guide_links = 0
    if "--sources-only" not in sys.argv:
        analysis_dir = Path(ROOT, "analysis")
        for guide in ("README.md", "CLAUDE.md", "docs/GUIDE.md", "analysis/README.md"):
            full = Path(ROOT, guide)
            if not full.is_file():
                fail("paths", "missing guide %s" % guide)
                continue
            linked = set()
            for href in re.findall(r"\[[^\]\n]*\]\(([^()\s]+)\)", atoms.read_text(full)):
                url = urlsplit(href)
                if url.scheme or url.netloc or not url.path:
                    continue
                guide_links += 1
                target = (full.parent / unquote(url.path)).resolve()
                linked.add(target)
                if not target.exists():
                    fail("paths", "%s links to %s, which does not exist" % (guide, href))
            if guide == "analysis/README.md":
                entry_point = re.compile(r"""^if __name__\s*==\s*['"]__main__['"]\s*:""", re.M)
                for script in sorted(analysis_dir.glob("*.py")):
                    if script.resolve() not in linked and entry_point.search(atoms.read_text(script)):
                        fail("paths", "%s has no link to analysis/%s" % (guide, script.name))
            elif (analysis_dir / "README.md").resolve() not in linked:
                fail("paths", "%s has no link to analysis/README.md" % guide)
    for folder, dirs, files in os.walk(ROOT):
        dirs[:] = [d for d in dirs if not (folder == ROOT and d in SCAN_SKIP)
                   and not (folder == os.path.join(ROOT, "tasks") and d == "archive")]
        for name in files:
            if not name.endswith((".md", ".cff")):
                continue
            text = atoms.read_text(os.path.join(folder, name))
            for retired in RETIRED:
                for m in re.finditer(r"(?<![\w/-])%s" % re.escape(retired), text):
                    line = text.count("\n", 0, m.start()) + 1
                    fail("paths", "%s:%d names %s, retired in v3.0; the assembled "
                                  "files are under build/"
                         % (os.path.relpath(os.path.join(folder, name), ROOT).replace(os.sep, "/"),
                            line, retired))
    if not failed("paths"):
        ok("paths", "%d cited manuscript paths and %d local guide links checked, "
                    "and no retired file name appears" % (len(cited), guide_links))

    # build
    # Every file a generator writes. Until version 5.13 the brief, the
    # rendered bibliography, the page and the figures were listed or left
    # out without their generators being run, so a stale copy of any of them
    # passed: the check compared a file with itself. The two HTML pages are not
    # here: they are not tracked, and the release publishes them as a site.
    generated = [os.path.join(ROOT, "build", "paper.md"),
                 os.path.join(ROOT, "build", "supplements.md"),
                 os.path.join(ROOT, "build", "companion.md"),
                 os.path.join(ROOT, "build", "paper-reading.md"),
                 os.path.join(ROOT, "build", "references.md"),
                 os.path.join(ROOT, "build", "BRIEF.md"),
                 os.path.join(ROOT, "OPEN_QUESTIONS.md"),
                 os.path.join(ROOT, "TODO.md"),
                 os.path.join(ROOT, "EVIDENCE_GAPS.md"),
                 os.path.join(ROOT, "README.md")]
    generated += sorted(str(p) for p in Path(ROOT, "figures").glob("*.svg"))
    if os.path.exists(generated[0]) and "--sources-only" not in sys.argv:
        before = {p: atoms.read_text(p) for p in generated if os.path.exists(p)}
        py = [sys.executable, "-I"]
        # The same generators build.py runs, in the same order; the brief last,
        # because it reads the assembled state.
        steps = (["tools", "questions.py"], ["tools", "gaps.py"], ["tools", "refs.py", "--render"],
                 ["analysis", "make_figures.py"], ["tools", "assemble.py"], ["tools", "tasks.py"],
                 ["tools", "compile.py"], ["tools", "readme.py"])
        runs = [subprocess.run(py + [os.path.join(ROOT, *s[:2])] + s[2:],
                               capture_output=True, text=True, cwd=ROOT) for s in steps]
        if any(r.returncode for r in runs):
            fail("build", "the build itself failed: %s"
                 % "".join(r.stdout + r.stderr for r in runs if r.returncode).strip()[-300:])
        else:
            stale = [os.path.relpath(p, ROOT).replace(os.sep, "/") for p in before
                     if atoms.read_text(p) != before[p]]
            if stale:
                fail("build", "%s differed from what the sources produce and has "
                              "been rebuilt — review and commit" % ", ".join(stale))
            else:
                ok("build", "the committed build is what the sources produce now")

    width = max([len(c) for c, _ in notes + failures] + [6])
    if not QUIET:
        for check, message in notes:
            print("  ok    %-*s  %s" % (width, check, message))
    for check, message in failures:
        print("  FAIL  %-*s  %s" % (width, check, message))
    print()
    if failures:
        print("%d failure(s)." % len(failures))
        return 1
    print("All checks passed.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
