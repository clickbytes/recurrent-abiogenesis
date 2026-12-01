"""First pass over the manuscript of clickbytes/lifeform-wannabies (life.md at commit ebf1484): which numbers in a paragraph
are absent from the text that can be read of the sources that paragraph cites?

The same question analysis/clue_numbers.py asks of the compendium's clues, with its number conventions. It is a generator of
things to read, not a judgement: a number absent from an abstract may stand in the full text or in a supplement or a dataset,
and a number present may still be wrong. Read-only: nothing is written to the other repository.

    python lw_audit.py --fetch    Europe PMC abstracts by DOI, and open full texts through NCBI E-utilities (cached)
    python lw_audit.py            the report
"""
import io
import json
import os
import re
import sys
import time
import urllib.parse
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, "D:/Git/life/analysis")
import clue_numbers as cn  # noqa: E402

UA = {"User-Agent": "recurrent-abiogenesis-bibliography-check/1.0"}
EPMC = os.path.join(HERE, "epmc.json")
FT = os.path.join(HERE, "ft")
OWN = re.compile(r"\b(our (re)?analysis|we (identified|found|counted|measured|computed|reanaly[sz]ed|compared|read)|reanalysis|in this (review|study|repository)|the script)\b", re.I)


def bib():
    text = io.open(os.path.join(HERE, "references.bib"), encoding="utf-8").read()
    out = {}
    for m in re.finditer(r"@\w+\{([^,]+),(.*?)\n\}", text, re.S):
        fields = dict((k.lower(), v.strip()) for k, v in re.findall(r"(\w+)\s*=\s*\{(.*?)\},?\s*\n", m.group(2) + "\n", re.S))
        out[m.group(1)] = fields
    return out


def get(url, raw=False):
    err = None
    for attempt in range(4):
        try:
            data = urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=90).read()
            return data.decode("utf-8") if raw else json.loads(data)
        except Exception as e:
            err = e
            time.sleep(5)
    return None if raw else {"error": str(err)}


def fetch():
    os.makedirs(FT, exist_ok=True)
    cache = json.load(io.open(EPMC, encoding="utf-8")) if os.path.exists(EPMC) else {}
    b = bib()
    for n, (key, rec) in enumerate(sorted(b.items())):
        if key in cache and "error" not in cache[key]:
            continue
        doi = rec.get("doi")
        if not doi:
            cache[key] = {"asked": False}
            continue
        d = get("https://www.ebi.ac.uk/europepmc/webservices/rest/search?format=json&resultType=core&pageSize=1&query=" + urllib.parse.quote('DOI:"%s"' % doi))
        rs = d.get("resultList", {}).get("result", []) if isinstance(d, dict) else []
        if "error" in d:
            cache[key] = {"asked": True, "error": d["error"]}
        elif not rs:
            cache[key] = {"asked": True, "found": False}
        else:
            r = rs[0]
            cache[key] = {"asked": True, "found": True, "title": r.get("title"), "year": r.get("pubYear"), "abstract": r.get("abstractText") or "",
                          "pmcid": r.get("pmcid"), "open": r.get("isOpenAccess")}
        time.sleep(0.25)
        if n % 20 == 0:
            print("  abstracts: %d of %d" % (n, len(b)), flush=True)
    io.open(EPMC, "w", encoding="utf-8", newline="\n").write(json.dumps(cache, indent=1, ensure_ascii=False, sort_keys=True))
    for key, c in sorted(cache.items()):
        if c.get("pmcid") and c.get("open") == "Y":
            path = os.path.join(FT, "%s-%s.xml" % (key, c["pmcid"]))
            if not os.path.exists(path):
                x = get("https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=%s&rettype=xml" % c["pmcid"], raw=True)
                if x:
                    io.open(path, "w", encoding="utf-8", newline="\n").write(x)
                time.sleep(0.4)
    print("fetched")


def texts():
    cache = json.load(io.open(EPMC, encoding="utf-8"))
    out = {}
    for key, c in cache.items():
        ab = cn.squash(c.get("abstract", "")) if c.get("found") else ""
        full = ""
        if c.get("pmcid"):
            path = os.path.join(FT, "%s-%s.xml" % (key, c["pmcid"]))
            if os.path.exists(path):
                x = io.open(path, encoding="utf-8").read()
                if "<body" in x:
                    full = " ".join(re.sub(r"<[^>]+>", " ", x).split())
        out[key] = (ab, full, c)
    return out


def paragraphs():
    text = io.open(os.path.join(HERE, "life.md"), encoding="utf-8").read()
    body = text.split("\n---\n", 1)[1] if text.startswith("---") else text
    line = text[:len(text) - len(body)].count("\n") + 1
    for block in body.split("\n\n"):
        start = line
        line += block.count("\n") + 2
        b = block.strip()
        if not b or b.startswith("#") or b.startswith("|") or b.startswith("```") or b.startswith(":::"):
            continue
        groups = re.findall(r"\[([^\]]*@[^\]]*)\]", b)
        keys = sorted(set(re.findall(r"@([A-Za-z][A-Za-z0-9_:-]*)", " ".join(groups))))
        if keys:
            yield start, re.sub(r"\[[^\]]*@[^\]]*\]", "", b), keys


def report():
    T = texts()
    b = bib()
    reach = {"full text": 0, "abstract": 0, "no text": 0, "no record": 0, "no DOI": 0}
    for key in b:
        ab, full, c = T.get(key, ("", "", {}))
        reach["full text" if full else "abstract" if ab else "no DOI" if not c.get("asked") else "no record" if not c.get("found") else "no text"] += 1
    print("Sources in the bibliography: %d" % len(b))
    for k, v in reach.items():
        print("  %-10s %3d" % (k, v))
    tally = {"in an abstract": 0, "in a full text only": 0, "not in the text held": 0, "no text held for any source cited": 0}
    flagged = []
    n_par = 0
    for start, text, keys in paragraphs():
        n_par += 1
        nums = cn.numbers_of(text)
        if not nums:
            continue
        abstracts = " ".join(T.get(k, ("", "", {}))[0] for k in keys)
        fulls = " ".join(T.get(k, ("", "", {}))[1] for k in keys)
        for num in nums:
            if not (abstracts or fulls):
                tally["no text held for any source cited"] += 1
            elif abstracts and cn.present(num, abstracts):
                tally["in an abstract"] += 1
            elif fulls and cn.present(num, fulls):
                tally["in a full text only"] += 1
            else:
                tally["not in the text held"] += 1
                own = bool(OWN.search(text))
                have = ["%s:%s" % (k, "F" if T.get(k, ("", "", {}))[1] else "A" if T.get(k, ("", "", {}))[0] else "-") for k in keys]
                flagged.append((start, num, own, have, text))
    print("\nParagraphs with citations: %d. Numbers in them, by where they were found:" % n_par)
    for k, v in tally.items():
        print("  %-36s %4d" % (k, v))
    strong = [f for f in flagged if not f[2] and all(h.endswith(":F") for h in f[3])]
    print("\nNot in the text held: %d; of them in a paragraph that speaks of the project's own analysis: %d;" % (len(flagged), sum(f[2] for f in flagged)))
    print("of the rest, with a full text held for EVERY source the paragraph cites (the strongest candidates): %d" % len(strong))
    out = io.open(os.path.join(HERE, "flagged.tsv"), "w", encoding="utf-8", newline="\n")
    out.write("line\tnumber\town_analysis\tsources (F full text, A abstract, - none)\tparagraph\n")
    for start, num, own, have, text in flagged:
        out.write("%d\t%s\t%s\t%s\t%s\n" % (start, num, "yes" if own else "no", " ".join(have), " ".join(text.split())[:600]))
    out.close()
    print("\nThe strongest candidates:")
    for start, num, own, have, text in strong[:60]:
        i = text.find(num)
        print("  line %-4d %-10s %s | ...%s..." % (start, num, " ".join(have), " ".join(text[max(0, i - 90): i + 70].split())))


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    if "--fetch" in sys.argv:
        fetch()
    report()
