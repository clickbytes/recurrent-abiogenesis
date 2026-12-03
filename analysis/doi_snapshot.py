#!/usr/bin/env python3
"""Ask Europe PMC what it holds for every DOI of references.bib, and save the answers as received.

The validator compares each bibliography entry with the newest file named
sources/abstracts/doi-check-DATE.json, offline: one DOI is one work, with a year within one of the
record's and a title that shares most of its words with the record's (tools/check.py, the check
`bibliography`). This script makes that file. The first one, of 1 December 2026, was made by hand
in a session and no script was kept, so it could not be taken again when the bibliography grew.

What is sent: the DOI, and nothing else. What is kept: the title, year, journal, authors, PMID and
source of the record whose DOI is the one asked for, as returned. A DOI the service returns no such
record for is listed under `unanswered`, with the query, so that the absence can be checked.

Run:  python analysis/doi_snapshot.py              asks, and writes sources/abstracts/doi-check-<today>.json
      python analysis/doi_snapshot.py --self-test  five constructed cases, labelled as such; asks nothing

A run can be slow and can be stopped: on 3 December 2026 the service answered some requests in seven
seconds and left others unanswered after forty. So every answer is put aside as it arrives, in
external/doi-snapshot-partial.json, which is not committed, and a second run asks only for what the
first did not get. The file under sources/ is written when every DOI has had an answer, and not before:
a request that got no answer is not an answer that holds nothing.

Standard library only. One request at a time, a quarter of a second apart.
"""
import datetime
import io
import json
import os
import sys
import time
import urllib.error
import urllib.parse
import urllib.request

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "tools"))
import refs  # noqa: E402

SEARCH = "https://www.ebi.ac.uk/europepmc/webservices/rest/search?format=json&resultType=lite&pageSize=25&query="
AGENT = {"User-Agent": "python-urllib"}
KEPT = (("title", "title"), ("pubYear", "year"), ("journalTitle", "journal"), ("authorString", "authors"),
        ("pmid", "pmid"), ("source", "source"))


def query_of(doi):
    return 'DOI:"%s"' % doi


def pick(doi, answer):
    """The record of this DOI in an answer of the service, reduced to the fields kept; None if it holds none."""
    results = ((answer or {}).get("resultList") or {}).get("result") or []
    same = [r for r in results if (r.get("doi") or "").strip().lower() == doi]
    if not same:
        return None
    # a work can stand twice under one DOI, as a record of PubMed and as one of another source: PubMed's first
    same.sort(key=lambda r: (r.get("source") != "MED", r.get("id") or ""))
    return dict((ours, same[0][theirs]) for theirs, ours in KEPT if same[0].get(theirs))


def ask(doi, tries=3, wait=60):
    url = SEARCH + urllib.parse.quote(query_of(doi))
    last = None
    for attempt in range(tries):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers=AGENT), timeout=wait) as resp:
                return json.loads(resp.read().decode("utf-8"))
        except (urllib.error.URLError, OSError, ValueError) as exc:
            last = exc
            time.sleep(2 + 2 * attempt)
    raise RuntimeError("Europe PMC did not answer for %s after %d tries: %s" % (doi, tries, last))


def dois():
    out = {}
    for key, rec in refs.load_bib().items():
        doi = (rec.get("doi") or "").strip().lower()
        if doi:
            out.setdefault(doi, []).append(key)
    return out


PARTIAL = os.path.join(ROOT, "external", "doi-snapshot-partial.json")


def load_partial(today):
    """What an earlier run of the same day put aside: {doi: the record kept, or None for an answer that held none}."""
    try:
        with io.open(PARTIAL, encoding="utf-8") as fh:
            kept = json.load(fh)
    except (IOError, OSError, ValueError):
        return {}
    return kept.get("answers", {}) if kept.get("retrieved") == today else {}


def save_partial(today, answers):
    os.makedirs(os.path.dirname(PARTIAL), exist_ok=True)
    with io.open(PARTIAL + ".tmp", "w", encoding="utf-8", newline="\n") as fh:
        json.dump({"retrieved": today, "answers": answers}, fh, ensure_ascii=False)
    os.replace(PARTIAL + ".tmp", PARTIAL)


def take():
    today = datetime.date.today().isoformat()
    wanted = dois()
    answers = dict((doi, got) for doi, got in load_partial(today).items() if doi in wanted)
    if answers:
        print("  %d of %d already answered today and put aside; asking for the rest" % (len(answers), len(wanted)), flush=True)
    failed = {}
    for doi in sorted(wanted):
        if doi in answers:
            continue
        try:
            answers[doi] = pick(doi, ask(doi))
        except RuntimeError as exc:
            failed[doi] = str(exc)
            print("  no answer yet: %s" % doi, flush=True)
            continue
        save_partial(today, answers)
        if len(answers) % 25 == 0:
            print("  %d of %d answered" % (len(answers), len(wanted)), flush=True)
        time.sleep(0.25)
    if failed:
        print("Nothing written under sources/: %d of %d DOI(s) got no answer at all, which is not the same as an answer holding "
              "nothing. The %d answers are put aside; run again to ask for the rest." % (len(failed), len(wanted), len(answers)))
        return 1
    records = dict((doi, got) for doi, got in answers.items() if got)
    unanswered = dict((doi, wanted[doi]) for doi, got in answers.items() if not got)
    out = {"retrieved": today, "service": "Europe PMC",
           "query": "search with DOI:\"...\", resultType lite; the record kept is the one whose DOI is the one asked for",
           "unanswered": dict(sorted(unanswered.items())), "records": dict(sorted(records.items()))}
    path = os.path.join(ROOT, "sources", "abstracts", "doi-check-%s.json" % today)
    with io.open(path, "w", encoding="utf-8", newline="\n") as fh:
        json.dump(out, fh, ensure_ascii=False, indent=1, sort_keys=False)
        fh.write("\n")
    print("%d DOIs asked; %d held by Europe PMC, %d not. Written to %s" % (len(wanted), len(records), len(unanswered),
                                                                         os.path.relpath(path, ROOT).replace(os.sep, "/")))
    try:
        os.remove(PARTIAL)
    except OSError:
        pass
    return 0


def _partial_of_another_day_is_ignored():
    """load_partial on a constructed file, in a folder of its own; the real one is not touched."""
    global PARTIAL
    import tempfile
    real = PARTIAL
    with tempfile.TemporaryDirectory() as folder:
        PARTIAL = os.path.join(folder, "partial.json")
        try:
            save_partial("2001-01-01", {"10.1000/x": None})
            return load_partial("2001-01-01") == {"10.1000/x": None} and load_partial("2001-01-02") == {}
        finally:
            PARTIAL = real


def self_test():
    """Constructed answers, not data: what pick() makes of each."""
    doi = "10.1000/x"
    med = {"doi": "10.1000/X", "source": "MED", "id": "1", "pmid": "1", "title": "A title.", "pubYear": "2001",
           "journalTitle": "J", "authorString": "A B."}
    ppr = dict(med, source="PPR", id="PPR1", title="An earlier title.")
    cases = [
        ("synthetic: the record of the DOI is kept, whatever the case of its letters",
         pick(doi, {"resultList": {"result": [med]}}) == {"title": "A title.", "year": "2001", "journal": "J", "authors": "A B.",
                                                         "pmid": "1", "source": "MED"}),
        ("synthetic: a record of another DOI is not taken for it",
         pick(doi, {"resultList": {"result": [dict(med, doi="10.1000/y")]}}) is None),
        ("synthetic: of two records under one DOI the one of PubMed is kept",
         (pick(doi, {"resultList": {"result": [ppr, med]}}) or {}).get("title") == "A title."),
        ("synthetic: an answer that holds nothing gives nothing",
         pick(doi, {"resultList": {"result": []}}) is None and pick(doi, {}) is None),
        ("synthetic: what was put aside on another day is not taken for today's",
         _partial_of_another_day_is_ignored()),
    ]
    for name, ok in cases:
        print("%s    %s" % ("ok  " if ok else "FAIL", name))
    return 0 if all(ok for _, ok in cases) else 1


if __name__ == "__main__":
    sys.exit(self_test() if "--self-test" in sys.argv else take())
