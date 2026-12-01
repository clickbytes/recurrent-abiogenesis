"""Which cited sources can be read in full from this machine (version 5.75).

Most clues rest on a source read as an abstract. Twice in versions 5.71 and 5.74 an open full text said what the abstract did not
(uracil; heritable variation), so the question is how many of the cited sources are open in full and which clues they would let be
re-read. This script asks Europe PMC, for every source cited by a clue or a register record that carries a DOI or a PMID, whether the
article is in PubMed Central and whether it is open access. It reads nothing and marks nothing; it counts what is reachable.

Input: references.bib and the records (claims/, register/), through tools/atoms.py and tools/refs.py.
Network: the Europe PMC REST search, one query per source, result type lite. The answers are kept as received in the output file.
Assumptions: an article is taken as readable in full when Europe PMC returns a PMCID and isOpenAccess Y. An article with a PMCID
  and isOpenAccess N is in PubMed Central under a licence that does not let its body be fetched as XML, and is counted apart.
  A source without DOI or PMID is not asked about and is counted as not asked.
Denominator: the sources cited by at least one clue or register record, each counted once.

Run:  python analysis/open_fulltext_survey.py --fetch     asks Europe PMC and writes analysis/open-fulltext-survey/answers.json
      python analysis/open_fulltext_survey.py             prints the report from the answers kept
      python analysis/open_fulltext_survey.py --self-test
"""
import io
import json
import os
import sys
import time
import urllib.parse
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, os.path.join(ROOT, "tools"))
import atoms  # noqa: E402
import refs  # noqa: E402

OUT = os.path.join(HERE, "open-fulltext-survey")
ANSWERS = os.path.join(OUT, "answers.json")
UA = {"User-Agent": "recurrent-abiogenesis-bibliography-check/1.0"}
RANK = {"full text": 3, "abstract": 2, "search extract": 1, "secondary": 0}


def cited():
    """{bib key: [ids of the clues and records that cite it]}"""
    out = {}
    for folder in ("claims", "register"):
        for path, fm, body in atoms.load(folder):
            if not fm:
                continue
            for key in atoms.aslist(fm, "cites"):
                out.setdefault(key, []).append(str(fm["id"]))
    return out


def classify(answer):
    """open, in PMC not open, not in PMC, no record, not asked, or error."""
    if answer is None:
        return "not asked"
    if "error" in answer:
        return "error"
    if not answer.get("found"):
        return "no record"
    if answer.get("pmcid") and answer.get("isOpenAccess") == "Y":
        return "open"
    if answer.get("pmcid"):
        return "in PMC, not open"
    return "not in PMC"


def ask(rec):
    if rec.get("doi"):
        q = 'DOI:"%s"' % rec["doi"]
    elif rec.get("pmid"):
        q = "EXT_ID:%s AND SRC:MED" % rec["pmid"]
    else:
        return None
    url = "https://www.ebi.ac.uk/europepmc/webservices/rest/search?format=json&resultType=lite&pageSize=1&query=" + urllib.parse.quote(q)
    err = None
    for attempt in range(4):
        try:
            d = json.load(urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=60))
            rs = d.get("resultList", {}).get("result", [])
            if not rs:
                return {"query": q, "found": False}
            r = rs[0]
            return {"query": q, "found": True, "pmcid": r.get("pmcid"), "isOpenAccess": r.get("isOpenAccess"), "inEPMC": r.get("inEPMC"),
                    "pmid": r.get("pmid"), "title": r.get("title"), "pubYear": r.get("pubYear")}
        except Exception as e:
            err = e
            time.sleep(4)
    return {"query": q, "error": str(err)}


def fetch():
    bib = refs.load_bib()
    answers = {}
    keys = sorted(cited())
    for n, key in enumerate(keys):
        answers[key] = ask(bib.get(key, {}))
        if n % 25 == 0:
            print("  asked %d of %d" % (n, len(keys)), flush=True)
        time.sleep(0.2)
    os.makedirs(OUT, exist_ok=True)
    io.open(ANSWERS, "w", encoding="utf-8", newline="\n").write(json.dumps({"asked_on": time.strftime("%Y-%m-%d"), "answers": answers}, indent=1, ensure_ascii=False, sort_keys=True) + "\n")


def report():
    data = json.load(io.open(ANSWERS, encoding="utf-8"))
    answers = data["answers"]
    bib = refs.load_bib()
    by = cited()
    tally = {}
    for key in by:
        tally.setdefault(classify(answers.get(key)), []).append(key)
    print("Sources cited by a clue or a register record: %d, asked of Europe PMC on %s" % (len(by), data["asked_on"]))
    for state in ("open", "in PMC, not open", "not in PMC", "no record", "not asked", "error"):
        print("  %-18s %3d" % (state, len(tally.get(state, []))))
    already = [k for k in tally.get("open", []) if bib.get(k, {}).get("readinglevel") == "full text"]
    print("  of the open ones, already read in full: %d; open and read less far: %d" % (len(already), len(tally.get("open", [])) - len(already)))
    # the clues a full reading could move
    index = {str(fm["id"]): fm for path, fm, body in atoms.load("claims") if fm}
    rows = []
    for cid, fm in index.items():
        keys = atoms.aslist(fm, "cites")
        best = max([RANK.get(bib.get(k, {}).get("readinglevel"), -1) for k in keys] or [-1])
        open_unread = [k for k in keys if classify(answers.get(k)) == "open" and bib.get(k, {}).get("readinglevel") != "full text"]
        if best < 3 and open_unread:
            rows.append((cid, fm, open_unread))
    rows.sort(key=lambda r: (-int(r[1]["discriminates"]), [int(x) for x in r[0].split(".")]))
    print("\nClues whose best source is read less far than in full and that cite at least one open full text: %d of %d" % (len(rows), len(index)))
    for state in ("found", "found in part", "not compared"):
        print("  with the statement %-14s %d" % (state, sum(1 for r in rows if r[1].get("statement") == state)))
    print("  of them discriminating fully (power 2): %d" % sum(1 for r in rows if str(r[1]["discriminates"]) == "2"))
    print("\n  clue   grade  statement       open full texts not yet read in full")
    for cid, fm, keys in rows:
        print("  %-6s %s%s     %-15s %s" % (cid, fm["certainty"], fm["discriminates"], fm.get("statement"), ", ".join(keys)))


def self_test():
    assert classify(None) == "not asked"
    assert classify({"error": "x"}) == "error"
    assert classify({"found": False}) == "no record"
    assert classify({"found": True, "pmcid": "PMC1", "isOpenAccess": "Y"}) == "open"
    assert classify({"found": True, "pmcid": "PMC1", "isOpenAccess": "N"}) == "in PMC, not open"
    assert classify({"found": True, "pmcid": None, "isOpenAccess": "N"}) == "not in PMC"
    # a classifier that ignores the licence would call the fifth case open; this one must not
    assert classify({"found": True, "pmcid": "PMC1", "isOpenAccess": "N"}) != "open"
    print("self-test passed (constructed cases, not data)")


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    if "--self-test" in sys.argv:
        self_test()
    elif "--fetch" in sys.argv:
        fetch()
        report()
    else:
        report()
