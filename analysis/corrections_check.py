#!/usr/bin/env python3
"""Ask Crossref and Europe PMC whether a cited work has a correction,
erratum, expression of concern or retraction notice (T-0036).

Standard library only. For every bibliography key cited by a record
(front matter field `cites: [...]` in claims/, register/, conjectures/,
questions/, entities/), read its DOI and PMID from references.bib and ask:

  Crossref  GET https://api.crossref.org/works/{doi}            (title, updated-by)
  Crossref  GET https://api.crossref.org/works?filter=updates:{doi}&rows=20
  Europe PMC GET .../search?query=EXT_ID:{pmid}%20AND%20SRC:MED&format=json&resultType=core
            (or query=DOI:"{doi}" when there is no PMID)

No e-mail address is sent anywhere. One request at a time, 0.3 s apart,
a fixed User-Agent, a timeout and one retry.

Usage:  python analysis/corrections_check.py [--root DIR]
"""

import argparse
import datetime
import json
import os
import platform
import re
import sys
import time
import urllib.error
import urllib.parse
import urllib.request

USER_AGENT = "corrections-check/1.0"
TIMEOUT = 30
PAUSE = 0.3
RECORD_DIRS = ["claims", "register", "conjectures", "questions", "entities"]

CROSSREF_CORRECTION = {"correction", "erratum", "corrigendum", "addendum",
                       "expression_of_concern"}
CROSSREF_CONCERN = {"expression_of_concern"}
CROSSREF_RETRACTION = {"retraction", "withdrawal", "removal"}
EPMC_CORRECTION = {"Published Erratum", "Corrected and Republished Article"}
EPMC_RETRACTION = {"Retracted Publication", "Retraction of Publication"}

_last_request = [0.0]


def pace():
    wait = PAUSE - (time.monotonic() - _last_request[0])
    if wait > 0:
        time.sleep(wait)
    _last_request[0] = time.monotonic()


def get_json(url):
    """Return (parsed_json, None) or (None, error_text). One retry."""
    last_err = None
    for attempt in range(2):
        pace()
        req = urllib.request.Request(url, headers={"User-Agent": USER_AGENT,
                                                   "Accept": "application/json"})
        try:
            with urllib.request.urlopen(req, timeout=TIMEOUT) as resp:
                body = resp.read().decode("utf-8", errors="replace")
                return json.loads(body), None
        except urllib.error.HTTPError as e:
            last_err = "HTTP %d" % e.code
            if e.code == 404:
                return None, last_err
        except Exception as e:  # timeout, DNS, bad JSON
            last_err = "%s: %s" % (type(e).__name__, e)
        if attempt == 0:
            time.sleep(1.0)
    return None, last_err


def cited_keys(root):
    """Map key -> sorted list of record paths that cite it."""
    cites = {}
    fm_re = re.compile(r"\A---\r?\n(.*?)\r?\n---", re.S)
    cites_re = re.compile(r"^cites:\s*\[([^\]]*)\]", re.M)
    for d in RECORD_DIRS:
        base = os.path.join(root, d)
        if not os.path.isdir(base):
            continue
        for name in sorted(os.listdir(base)):
            if not name.endswith(".md"):
                continue
            path = os.path.join(base, name)
            with open(path, encoding="utf-8") as fh:
                text = fh.read()
            m = fm_re.match(text)
            if not m:
                continue
            c = cites_re.search(m.group(1))
            if not c:
                continue
            for key in c.group(1).split(","):
                key = key.strip().strip("'\"")
                if key:
                    cites.setdefault(key, []).append("%s/%s" % (d, name))
    return {k: sorted(v) for k, v in sorted(cites.items())}


def parse_bib(root):
    """Map key -> {'doi': ..., 'pmid': ...} from references.bib."""
    entries = {}
    path = os.path.join(root, "references.bib")
    with open(path, encoding="utf-8") as fh:
        text = fh.read()
    chunks = re.split(r"^(?=@\w+\s*\{)", text, flags=re.M)
    head = re.compile(r"^@\w+\s*\{\s*([^,\s]+)\s*,")
    for chunk in chunks:
        h = head.match(chunk)
        if not h:
            continue
        key = h.group(1)
        fields = {}
        for f in ("doi", "pmid"):
            m = re.search(r"^\s*%s\s*=\s*\{([^}]*)\}" % f, chunk, re.M | re.I)
            if m and m.group(1).strip():
                fields[f] = m.group(1).strip()
        entries[key] = fields
    return entries


def crossref_check(doi):
    """Return (status_text, set_of_notice_types, notice_dois)."""
    enc = urllib.parse.quote(doi, safe="/")
    work, err = get_json("https://api.crossref.org/works/%s" % enc)
    if err is not None:
        return "work query failed (%s)" % err, set(), [], None
    msg = work.get("message", {})
    title = (msg.get("title") or [""])[0]
    types = set()
    notice_dois = []
    for u in msg.get("update-to", []) or []:  # this work is an update of another
        types.add(u.get("type", ""))
    for u in msg.get("updated-by", []) or []:  # notices that update this work
        types.add(u.get("type", ""))
        if u.get("DOI"):
            notice_dois.append(u["DOI"])
    flt, err2 = get_json("https://api.crossref.org/works?filter=updates:%s&rows=20"
                         % enc)
    if err2 is None:
        for item in flt.get("message", {}).get("items", []):
            for u in item.get("update-to", []) or []:
                if u.get("DOI", "").lower() == doi.lower():
                    types.add(u.get("type", ""))
                    notice_dois.append(item.get("DOI", ""))
        flt_note = "filter ok"
    else:
        flt_note = "filter query failed (%s)" % err2
    types.discard("")
    shown = ", ".join(sorted(types)) if types else "no notice"
    text = "work found (title: %s); notices: %s; %s" % (
        (title[:60] + "...") if len(title) > 60 else (title or "none"),
        shown, flt_note)
    return text, types, sorted(set(notice_dois)), (err2 is None)


def epmc_check(pmid, doi):
    if pmid:
        q = "EXT_ID:%s AND SRC:MED" % pmid
        label = "EXT_ID:%s AND SRC:MED" % pmid
    else:
        q = 'DOI:"%s"' % doi
        label = 'DOI:"%s"' % doi
    url = ("https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=%s"
           "&format=json&resultType=core" % urllib.parse.quote(q, safe=""))
    data, err = get_json(url)
    if err is not None:
        return "query failed (%s)" % err, set(), False, label
    results = data.get("resultList", {}).get("result", [])
    if not results:
        return "no record", set(), True, label
    types = set()
    for r in results:
        for pt in (r.get("pubTypeList", {}) or {}).get("pubType", []) or []:
            types.add(pt)
    hit = sorted(types & (EPMC_CORRECTION | EPMC_RETRACTION))
    shown = ", ".join(hit) if hit else "no correction/retraction type"
    title = results[0].get("title", "")
    return "record found (%s); pubTypes: %s" % (title[:40], shown), types, True, label


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    default_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    ap.add_argument("--root", default=default_root,
                    help="repository root (default: parent of analysis/)")
    args = ap.parse_args()
    root = os.path.abspath(args.root)
    sys.stdout.reconfigure(encoding="utf-8")

    print("Checked %s (python %s, %s)" % (
        datetime.date.today().isoformat(), platform.python_version(),
        platform.system()))
    print("Queries (DOI and PMID taken from references.bib):")
    print("  Crossref work:    https://api.crossref.org/works/{doi}")
    print("  Crossref notices: https://api.crossref.org/works?filter=updates:{doi}&rows=20")
    print("  Europe PMC:       https://www.ebi.ac.uk/europepmc/webservices/rest/search"
          "?query=EXT_ID:{pmid}%20AND%20SRC:MED&format=json&resultType=core")
    print("                    (query=DOI:\"{doi}\" when no PMID)")
    print("User-Agent: %s; no contact address sent; 0.3 s between requests; timeout %ds, one retry."
          % (USER_AGENT, TIMEOUT))
    print()

    cites = cited_keys(root)
    bib = parse_bib(root)

    n_asked = n_neither = n_corr = n_retr = n_conc = n_not_asked = 0
    for key, recs in cites.items():
        fields = bib.get(key)
        if fields is None:
            print("%s | NOT ASKED | no entry in references.bib | cited by %s"
                  % (key, ", ".join(recs)))
            n_not_asked += 1
            continue
        doi = fields.get("doi", "")
        pmid = fields.get("pmid", "")
        if not doi and not pmid:
            print("%s | NOT ASKED | entry has neither doi nor pmid | cited by %s"
                  % (key, ", ".join(recs)))
            n_not_asked += 1
            continue
        n_asked += 1
        cr_text = "not asked (no DOI)"
        cr_types = set()
        cr_ok = False
        if doi:
            cr_text, cr_types, _notice_dois, cr_ok = crossref_check(doi)
        ep_text = "not asked (no PMID or DOI)"
        ep_types = set()
        ep_ok = False
        if pmid or doi:
            ep_text, ep_types, ep_ok, _label = epmc_check(pmid, doi)
        if not cr_ok and not ep_ok:
            n_neither += 1
        corr = bool(cr_types & CROSSREF_CORRECTION) or bool(ep_types & EPMC_CORRECTION)
        retr = bool(cr_types & CROSSREF_RETRACTION) or bool(ep_types & EPMC_RETRACTION)
        conc = "expression_of_concern" in cr_types
        if corr:
            n_corr += 1
        if retr:
            n_retr += 1
        if conc:
            n_conc += 1
        print("%s | DOI %s | PMID %s | Crossref: %s | EuropePMC: %s"
              % (key, doi or "-", pmid or "-", cr_text, ep_text))

    print()
    print("SUMMARY")
    print("  cited keys:                       %d" % len(cites))
    print("  NOT ASKED (no entry, no DOI/PMID): %d" % n_not_asked)
    print("  sources asked:                    %d" % n_asked)
    print("  answered by neither source:       %d" % n_neither)
    print("  with a correction notice:         %d" % n_corr)
    print("  with a retraction notice:         %d" % n_retr)
    print("  with an expression of concern:    %d" % n_conc)
    return 0


if __name__ == "__main__":
    sys.exit(main())
