"""Screen a dated OpenAlex citation neighbourhood. The default reads the saved snapshot."""

import argparse
import json
import re
import unicodedata
from collections import Counter
from pathlib import Path
from urllib.parse import urlencode
from urllib.request import urlopen


DATE = "2026-11-30"
SEEDS = {"Wei": "W4409092349", "Taylor": "W4406805866", "Chung": "W3012236500"}
SNAPSHOT = Path(__file__).with_name("openalex.json")
RULES = {
    "metal_isotope": r"\b(?:5[456789]\s*fe|fe[- ]?5[456789]|(?:iron|fe)[- ]isotop\w*|isotop\w*[- ](?:of )?(?:iron|fe))\b",
    "local": r"\b(?:(?:single|individual)[- ](?:nano)?(?:particles?|cryst(?:als?|allites?)|plates?|grains?|entit(?:y|ies))|identical[- ]location|nano[- ]?sims|atom[- ]probe tomography)\b",
    "metal_exchange": r"\b(?:fe|iron)[- ](?:atom[- ])?(?:exchange|incorporation|redeposition|dissolution)\b",
}


def download(seed):
    query = {
        "filter": f"cites:{seed},to_publication_date:{DATE}",
        "per_page": 100,
        "select": "id,doi,title,publication_date,abstract_inverted_index",
        "sort": "publication_date:asc",
    }
    records = []
    for number in range(1, 101):
        url = "https://api.openalex.org/works?" + urlencode(dict(query, page=number))
        with urlopen(url, timeout=30) as response:
            page = json.load(response)
        records.extend(page["results"])
        expected = page["meta"]["count"]
        if len(records) >= expected or not page["results"]:
            if len(records) != expected or len({r["id"] for r in records}) != expected:
                raise ValueError(f"Incomplete or unstable page set for {seed}")
            return records
    raise ValueError(f"Result set exceeds numbered pagination for {seed}")


def make_snapshot(seed_results):
    records = {}
    for name, works in seed_results.items():
        for work in works:
            key = work["id"].rsplit("/", 1)[-1]
            if key in records:
                records[key]["seeds"].append(name)
                continue
            index = work.get("abstract_inverted_index") or {}
            words = sorted((pos, word) for word, places in index.items() for pos in places)
            title = work.get("title") or ""
            text = unicodedata.normalize("NFKC", title + " " + " ".join(w for _, w in words))
            text = re.sub("[‐‑‒–—−]", "-", text.lower())
            matches = {
                label: sorted(set(re.findall(pattern, text)))
                for label, pattern in RULES.items()
                if re.search(pattern, text)
            }
            records[key] = dict(id=key, doi=work.get("doi"), date=work["publication_date"],
                                title=title, abstract=bool(index), seeds=[name], matches=matches)
    return dict(cutoff=DATE, seeds=SEEDS, works=sorted(records.values(), key=lambda r: r["id"]))


def report(data):
    rows = data["works"]
    counts = Counter(s for r in rows for s in r["seeds"])
    print("Per seed:", dict(sorted(counts.items())))
    print(f"Unique works: {len(rows)}; with indexed abstract: {sum(r['abstract'] for r in rows)}")
    print("Matches:", dict(Counter(label for r in rows for label in r["matches"])))
    for r in rows:
        labels = r["matches"]
        if "metal_isotope" in labels or ("metal_exchange" in labels and "local" in labels):
            print(r["doi"] or r["id"], r["title"], "|", ", ".join(labels))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--fetch-to", type=Path, help="Save a fresh index snapshot to a new file")
    args = parser.parse_args()
    if args.fetch_to:
        data = make_snapshot({name: download(seed) for name, seed in SEEDS.items()})
        with args.fetch_to.open("x", encoding="utf-8", newline="\n") as output:
            json.dump(data, output, ensure_ascii=False, indent=1)
            output.write("\n")
    else:
        data = json.loads(SNAPSHOT.read_text(encoding="utf-8"))
    report(data)
