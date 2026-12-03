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
      python analysis/open_fulltext_survey.py --routes         for every source not open in full by those answers, asks OpenAlex, Crossref and the
                                                              Europe PMC preprints for a second route and writes open-fulltext-survey/routes.json
                                                              (sources of an earlier run are kept; delete the file to ask all again)
      python analysis/open_fulltext_survey.py --routes-report  prints, from routes.json alone, one line per source and the counts
"""
import io
import json
import os
import sys
import time
import urllib.error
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


# ---------------------------------------------------------------------------------------------------------------------------------
# Second routes (task T-0009). For every cited source that the kept Europe PMC answers do not count as open in full, ask three more
# services whether another open copy exists, and keep every answer as received. A route not found is recorded with the queries used;
# it is not a finding that none exists. Nothing is read or marked here.
# ---------------------------------------------------------------------------------------------------------------------------------
ROUTES = os.path.join(OUT, "routes.json")
ROUTES_TXT = os.path.join(OUT, "routes-results.txt")
UA2 = {"User-Agent": "open-fulltext-survey (python urllib)"}
GAP = 0.3
TIMEOUT = 30
KINDS = ("publisher's open copy", "page of PubMed Central", "repository copy", "preprint")
OA_FIELDS = "id,doi,open_access,best_oa_location,primary_location,locations"
_last = [0.0]


def _pause():
    wait = GAP - (time.time() - _last[0])
    if wait > 0:
        time.sleep(wait)
    _last[0] = time.time()


def _get(url, limit=None, accept_json=True, retries=2):
    """One request, at least GAP seconds after the last. Returns {url, date, status, content_type, body|error}.
    An HTTP answer (any status) is an answer; a failure to get one is retried twice and then recorded with its error text."""
    rec = {"url": url, "date": time.strftime("%Y-%m-%d")}
    err = None
    for attempt in range(retries + 1):
        _pause()
        try:
            r = urllib.request.urlopen(urllib.request.Request(url, headers=UA2), timeout=TIMEOUT)
            rec["status"] = r.status
            rec["content_type"] = r.headers.get("Content-Type")
            rec["final_url"] = r.geturl()
            raw = r.read(limit) if limit else r.read()
            rec["body"] = raw.decode("utf-8", "replace") if limit else json.loads(raw.decode("utf-8"))
            rec.pop("error", None)
            return rec
        except urllib.error.HTTPError as e:
            rec["status"] = e.code
            rec["content_type"] = e.headers.get("Content-Type") if e.headers else None
            if e.code in (429, 500, 502, 503, 504) and attempt < retries:
                err = "HTTP %d" % e.code
                time.sleep(3)
                continue
            if e.code in (429, 500, 502, 503, 504):
                rec["error"] = "HTTP %d" % e.code
            return rec
        except Exception as e:  # timeout, DNS, TLS, malformed JSON
            err = "%s: %s" % (type(e).__name__, e)
            time.sleep(3)
    rec["error"] = err
    rec.pop("status", None)
    return rec


def _norm(s):
    return "".join(c for c in (s or "").lower() if c.isalnum())


def _address_kind(address, version, host_type):
    a = (address or "").lower()
    if "ncbi.nlm.nih.gov/pmc" in a or "pmc.ncbi.nlm.nih.gov" in a or "europepmc.org" in a:
        return "page of PubMed Central"
    if version == "submittedVersion":
        return "preprint"
    if host_type == "repository":
        return "repository copy"
    if version == "publishedVersion" or host_type == "journal":
        return "publisher's open copy"
    return "repository copy"


def openalex_candidates(resp):
    """Candidate addresses from an OpenAlex work: every open location, once. A response that is not a work gives none."""
    if not isinstance(resp, dict):
        return []
    locs = []
    best = resp.get("best_oa_location")
    if isinstance(best, dict):
        locs.append(best)
    allocs = resp.get("locations")
    if isinstance(allocs, list):
        locs.extend(l for l in allocs if isinstance(l, dict))
    out, seen = [], set()
    for loc in locs:
        if loc.get("is_oa") is not True:
            continue
        address = loc.get("pdf_url") or loc.get("landing_page_url")
        if not isinstance(address, str) or not address or address in seen:
            continue
        seen.add(address)
        src = loc.get("source") if isinstance(loc.get("source"), dict) else {}
        out.append({"address": address, "kind": _address_kind(address, loc.get("version"), src.get("type")), "via": "OpenAlex",
                    "version": loc.get("version"), "license": loc.get("license"), "host": src.get("display_name")})
    return out


def crossref_candidates(msg):
    """Candidates from a Crossref work: a preprint named in its relation, and the work's own address when a Creative Commons
    licence is stated. A TDM link with no open licence is not a route and is not listed (it stays in the answer as received)."""
    if not isinstance(msg, dict):
        return []
    out = []
    rel = msg.get("relation")
    if isinstance(rel, dict):
        for name in ("has-preprint", "is-preprint-of"):
            items = rel.get(name)
            for it in items if isinstance(items, list) else []:
                if isinstance(it, dict) and it.get("id-type") == "doi" and isinstance(it.get("id"), str):
                    out.append({"address": "https://doi.org/" + it["id"], "kind": "preprint", "via": "Crossref relation " + name,
                                "version": "submittedVersion", "license": None, "host": None})
    lic = msg.get("license")
    cc = [l.get("URL") for l in lic if isinstance(l, dict) and "creativecommons" in str(l.get("URL", "")).lower()] if isinstance(lic, list) else []
    if cc and isinstance(msg.get("URL"), str):
        out.append({"address": msg["URL"], "kind": "publisher's open copy", "via": "Crossref licence", "version": None,
                    "license": cc[0], "host": msg.get("publisher")})
    return out


def preprint_candidates(hits, title):
    """Candidates from Europe PMC preprint hits whose title equals the cited work's, letters and digits only."""
    out = []
    for h in hits if isinstance(hits, list) else []:
        if isinstance(h, dict) and h.get("id") and _norm(h.get("title")) == _norm(title) and _norm(title):
            out.append({"address": "https://europepmc.org/article/PPR/%s" % h["id"], "kind": "preprint", "via": "Europe PMC SRC:PPR",
                        "version": "submittedVersion", "license": None, "host": h.get("source") or "PPR"})
    return out


def best_route(entry):
    """(kind, candidate) of the best route, or None. Addresses that answered (HTTP below 400) come before those that did not;
    among the same, the order of KINDS."""
    cands = [c for c in entry.get("candidates", []) if isinstance(c, dict) and c.get("kind") in KINDS]
    if not cands:
        return None

    def key(c):
        st = (c.get("check") or {}).get("status")
        return (0 if isinstance(st, int) and st < 400 else 1, KINDS.index(c["kind"]))
    c = min(cands, key=key)
    # the kind is taken again from the address, so that a run kept before a rule was added is classed by the rule now in force
    return _address_kind(c["address"], c.get("version"), None) if "pmc" in c["address"].lower() and _address_kind(c["address"], None, None) == "page of PubMed Central" else c["kind"], c


def ask_routes(key, rec, epmc_state):
    entry = {"epmc": epmc_state, "doi": rec.get("doi"), "pmid": rec.get("pmid"), "title": rec.get("title"), "requests": [], "candidates": []}
    doi, pmid, title = rec.get("doi"), rec.get("pmid"), rec.get("title")
    if not doi and not pmid:
        entry["not_asked"] = "no DOI and no PMID"
        return entry
    ident = ("doi:" + urllib.parse.quote(doi, safe="/:()")) if doi else ("pmid:" + str(pmid))
    r = _get("https://api.openalex.org/works/%s?select=%s" % (ident, OA_FIELDS))
    r["service"] = "OpenAlex"
    entry["requests"].append(r)
    entry["candidates"] += openalex_candidates(r.get("body"))
    if doi:
        r = _get("https://api.crossref.org/works/" + urllib.parse.quote(doi, safe="/:()"))
        r["service"] = "Crossref"
        body = r.pop("body", None)
        msg = body.get("message") if isinstance(body, dict) else None
        # keep the fields the route question uses; the reference list and the rest of the record are not kept
        r["body"] = {k: msg.get(k) for k in ("DOI", "URL", "title", "publisher", "link", "license", "relation")} if isinstance(msg, dict) else None
        entry["requests"].append(r)
        entry["candidates"] += crossref_candidates(msg)
    if title:
        q = 'TITLE:"%s" AND SRC:PPR' % title.replace('"', " ").replace("{", "").replace("}", "")
        r = _get("https://www.ebi.ac.uk/europepmc/webservices/rest/search?format=json&resultType=lite&pageSize=5&query=" + urllib.parse.quote(q))
        r["service"] = "Europe PMC preprints"
        entry["requests"].append(r)
        body = r.get("body")
        hits = body.get("resultList", {}).get("result", []) if isinstance(body, dict) else []
        entry["candidates"] += preprint_candidates(hits, title)
    seen = set()
    for c in entry["candidates"]:
        if c["address"] in seen:
            c["check"] = {"same address as an earlier candidate": True}
            continue
        seen.add(c["address"])
        r = _get(c["address"], limit=4096)
        r.pop("body", None)
        r["checked_on"] = r.pop("date")
        c["check"] = {k: r.get(k) for k in ("url", "checked_on", "status", "content_type", "final_url", "error") if r.get(k) is not None}
    return entry


def fetch_routes():
    bib = refs.load_bib()
    answers = json.load(io.open(ANSWERS, encoding="utf-8"))["answers"]
    old = json.load(io.open(ROUTES, encoding="utf-8"))["sources"] if os.path.exists(ROUTES) else {}
    todo = [k for k in sorted(cited()) if classify(answers.get(k)) != "open"]
    out = dict(old)
    print("asking second routes for %d sources (%d kept from an earlier run)" % (len(todo), len([k for k in todo if k in old])), flush=True)
    for n, k in enumerate(todo):
        if k in old:
            continue
        out[k] = ask_routes(k, bib.get(k, {}), classify(answers.get(k)))
        io.open(ROUTES, "w", encoding="utf-8", newline="\n").write(json.dumps(
            {"asked_on": time.strftime("%Y-%m-%d"), "note": "Answers as received from OpenAlex (selected fields), Crossref (selected fields; the reference list is not kept), Europe PMC preprint search and a first 4 kilobytes of each candidate address (status and content type kept, body not).", "sources": out},
            indent=1, ensure_ascii=False, sort_keys=True) + "\n")
        if n % 10 == 0:
            print("  %d of %d" % (n, len(todo)), flush=True)
    print("done")


def routes_report():
    data = json.load(io.open(ROUTES, encoding="utf-8"))
    src = data["sources"]
    tally, failed = {}, {}
    lines = []
    for key in sorted(src):
        e = src[key]
        if e.get("not_asked"):
            tally.setdefault("not asked", []).append(key)
            lines.append("%-20s EPMC: %-17s not asked (%s)" % (key, e["epmc"], e["not_asked"]))
            continue
        b = best_route(e)
        for r in e["requests"] + [c.get("check") or {} for c in e["candidates"]]:
            if r.get("error"):
                failed.setdefault(str(r["error"]).split(":")[0], []).append(key)
        asked = " | ".join("%s %s" % (r["service"], r.get("error") or r.get("status")) for r in e["requests"])
        if b is None:
            tally.setdefault("none found", []).append(key)
            lines.append("%-20s EPMC: %-17s none found by: %s" % (key, e["epmc"], asked))
        else:
            kind, c = b
            st = (c.get("check") or {}).get("status", (c.get("check") or {}).get("error"))
            tally.setdefault(kind, []).append(key)
            tally.setdefault("(address answered)" if isinstance(st, int) and st < 400 else "(address did not answer)", []).append(key)
            lines.append("%-20s EPMC: %-17s %s: %s [%s; licence %s; answered %s]" % (key, e["epmc"], kind, c["address"], c["via"], c.get("license") or "not stated", st))
    print("Second routes for cited sources not counted open in full by Europe PMC, asked on %s" % data["asked_on"])
    for l in lines:
        print(l)
    n = len(src)
    print("\nSources asked or listed: %d (the denominator: cited sources whose kept Europe PMC answer is not 'open')" % n)
    asked_n = n - len(tally.get("not asked", []))
    print("  asked of OpenAlex, Crossref and Europe PMC preprints: %d" % asked_n)
    for kind in KINDS:
        print("  second route, %-24s %3d of %d asked" % (kind, len(tally.get(kind, [])), asked_n))
    found = sum(len(tally.get(k, [])) for k in KINDS)
    print("  second route found (any kind):          %3d of %d asked; of them the address answered: %d, did not answer: %d"
          % (found, asked_n, len(tally.get("(address answered)", [])), len(tally.get("(address did not answer)", []))))
    print("  none found by these queries:            %3d of %d asked (not found is not absent)" % (len(tally.get("none found", [])), asked_n))
    print("  not asked (no DOI, no PMID):            %3d  %s" % (len(tally.get("not asked", [])), ", ".join(tally.get("not asked", []))))
    nf = sum(len(v) for v in failed.values())
    print("  requests that failed:                   %3d  %s" % (nf, "; ".join("%s x%d" % (k, len(v)) for k, v in sorted(failed.items())) or "none"))
    print("Queries: OpenAlex /works/doi:<DOI> or pmid:<PMID>; Crossref /works/<DOI>; Europe PMC TITLE:\"<title>\" AND SRC:PPR; one GET of the first 4 kilobytes of each candidate address.")


def self_test_routes():
    # constructed responses, not data
    no_open = {"best_oa_location": None, "locations": [{"is_oa": False, "landing_page_url": "https://pub.example/a", "version": "publishedVersion", "source": {"type": "journal"}}]}
    assert openalex_candidates(no_open) == []
    repo = {"best_oa_location": {"is_oa": True, "pdf_url": "https://repo.example/a.pdf", "version": "acceptedVersion", "license": "cc-by", "source": {"type": "repository", "display_name": "Repo"}},
            "locations": [{"is_oa": True, "pdf_url": "https://repo.example/a.pdf", "version": "acceptedVersion", "source": {"type": "repository"}}]}
    c = openalex_candidates(repo)
    assert len(c) == 1 and c[0]["kind"] == "repository copy" and c[0]["license"] == "cc-by", c
    pub = {"locations": [{"is_oa": True, "landing_page_url": "https://j.example/a", "version": "publishedVersion", "source": {"type": "journal"}}]}
    assert openalex_candidates(pub)[0]["kind"] == "publisher's open copy"
    pmc = {"locations": [{"is_oa": True, "landing_page_url": "https://www.ncbi.nlm.nih.gov/pmc/articles/PMC1/", "version": "publishedVersion", "source": {"type": "repository"}}]}
    assert openalex_candidates(pmc)[0]["kind"] == "page of PubMed Central"
    pre = crossref_candidates({"relation": {"has-preprint": [{"id-type": "doi", "id": "10.1101/x"}]}})
    assert len(pre) == 1 and pre[0]["kind"] == "preprint" and pre[0]["address"] == "https://doi.org/10.1101/x"
    assert crossref_candidates({"link": [{"URL": "https://tdm.example/a.pdf"}], "license": [{"URL": "https://publisher.example/terms"}], "URL": "https://doi.org/10.1/a"}) == []
    assert len(preprint_candidates([{"id": "PPR1", "title": "A Title."}, {"id": "PPR2", "title": "Another"}], "a title")) == 1
    for bad in (None, "x", 5, [], {"locations": "x"}, {"locations": [None, 3, {"is_oa": True}]}, {"best_oa_location": "x"}):
        assert openalex_candidates(bad) == [], bad
    for bad in (None, "x", {"relation": "x"}, {"relation": {"has-preprint": [None, {"id-type": "doi"}]}}, {"license": "x", "URL": 5}):
        assert crossref_candidates(bad) == [], bad
    assert preprint_candidates(None, "t") == [] and preprint_candidates([{"id": "P", "title": None}], "") == []
    ans = {"candidates": [{"kind": "preprint", "address": "a", "check": {"status": 200}}, {"kind": "publisher's open copy", "address": "b", "check": {"status": 403}}]}
    assert best_route(ans)[1]["address"] == "a", "an address that answers comes before one that did not"
    assert best_route({"candidates": []}) is None and best_route({}) is None
    # the check on a broken copy: a function that does not require is_oa must be caught by the no-open case
    import inspect
    src = inspect.getsource(openalex_candidates).replace('if loc.get("is_oa") is not True:', "if False:")
    assert src != inspect.getsource(openalex_candidates), "the broken copy was not made"
    scope = {"_address_kind": _address_kind}
    exec(src, scope)
    assert scope["openalex_candidates"](no_open) != [], "the broken copy ought to list a closed location"
    assert openalex_candidates(no_open) == [], "the real function must list none"
    print("routes self-test passed (constructed cases, not data; one run on a broken copy and required to fail there)")


def self_test():
    assert classify(None) == "not asked"
    assert classify({"error": "x"}) == "error"
    assert classify({"found": False}) == "no record"
    assert classify({"found": True, "pmcid": "PMC1", "isOpenAccess": "Y"}) == "open"
    assert classify({"found": True, "pmcid": "PMC1", "isOpenAccess": "N"}) == "in PMC, not open"
    assert classify({"found": True, "pmcid": None, "isOpenAccess": "N"}) == "not in PMC"
    # a classifier that ignores the licence would call the fifth case open; this one must not
    assert classify({"found": True, "pmcid": "PMC1", "isOpenAccess": "N"}) != "open"
    self_test_routes()
    print("self-test passed (constructed cases, not data)")


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    if "--self-test" in sys.argv:
        self_test()
    elif "--routes" in sys.argv:
        fetch_routes()
        routes_report()
    elif "--routes-report" in sys.argv:
        routes_report()
    elif "--fetch" in sys.argv:
        fetch()
        report()
    else:
        report()
