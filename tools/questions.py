#!/usr/bin/env python3
"""Generate OPEN_QUESTIONS.md from the question atoms.

The file is generated and must not be hand-edited: a list kept by hand
beside a directory of records diverges from it within weeks. The same
records also render Section 22 of the manuscript, so the two cannot
disagree.

Order is by status, then by how many other questions each one unblocks.

Usage:
    python tools/questions.py [--stdout]
"""

import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import atoms  # noqa: E402

ORDER = {"open": 0, "proposed": 1, "answered": 2, "closed": 3}
MARK = {"open": "[ ]", "proposed": "[ ]", "answered": "[~]", "closed": "[x]"}
MEANING = (("open", "pracę można zacząć teraz"),
           ("proposed", "postawione, jeszcze nieomówione w manuskrypcie"),
           ("answered", "rozstrzygnięte w postawionej formie, zostało zadanie"),
           ("closed", "nic nie zostało"))


def load():
    out = []
    for _, fm, body in atoms.load("questions"):
        steps = re.findall(r"^- \[([ x])\] (.+)$", body, re.M)
        out.append({
            "id": fm["id"], "title": fm["title"], "status": fm["status"],
            "threads": atoms.aslist(fm, "threads"),
            "blocks": atoms.aslist(fm, "blocks"),
            "blocked_by": atoms.aslist(fm, "blocked_by"),
            "closes": atoms.section(body, "What would close it"),
            "stands": atoms.section(body, "Where it stands"),
            "caveat": atoms.section(body, "Caveat"),
            "steps": [(d == "x", t) for d, t in steps],
        })
    return out


def main():
    qs = load()
    by_id = {q["id"]: q for q in qs}
    qs.sort(key=lambda q: (ORDER[q["status"]], -len(q["blocks"]), q["id"]))

    out = ["# Otwarte pytania", "",
           "**Generowane z `questions/` przez `tools/questions.py`. Nie edytować ręcznie.**",
           "",
           "To jest punkt rozgałęzienia: gdzie myślenie się rozwidla, czego każde "
           "rozwidlenie potrzebuje, żeby się zamknąć, i co jego zamknięcie odblokuje. "
           "Te same rekordy renderują Sekcję 22 manuskryptu.", ""]

    counts = {}
    for q in qs:
        counts[q["status"]] = counts.get(q["status"], 0) + 1
    out += ["| Status | Liczba | Znaczenie |", "| --- | --- | --- |"]
    for status, meaning in MEANING:
        if counts.get(status):
            out.append("| `%s` | %d | %s |" % (status, counts[status], meaning))
    total = sum(len(q["steps"]) for q in qs)
    done = sum(1 for q in qs for d, _ in q["steps"] if d)
    out += ["", "Wykonanych kroków: %d z %d, w %d pytaniach." % (done, total, len(qs)), ""]

    out += ["## Graf zależności", "", "```"]
    for q in qs:
        if q["blocks"]:
            out.append("%s  %s" % (q["id"], atoms.one_line(q["title"], 70)))
            for b in q["blocks"]:
                child = by_id.get(b)
                out.append("  └─ odblokowuje %s  %s"
                           % (b, atoms.one_line(child["title"], 60) if child else "?"))
    free = [q["id"] for q in qs if not q["blocks"] and not q["blocked_by"]]
    if free:
        out += ["", "niezależne: " + ", ".join(free)]
    out += ["```", "", "## Pytania", ""]

    for q in qs:
        out += ["### %s %s · %s" % (MARK[q["status"]], q["id"], q["title"]), ""]
        meta = ["**%s**" % q["status"]]
        if q["threads"]:
            meta.append("wątki " + ", ".join(q["threads"]))
        if q["blocks"]:
            meta.append("odblokowuje " + ", ".join(q["blocks"]))
        if q["blocked_by"]:
            meta.append("zablokowane przez " + ", ".join(q["blocked_by"]))
        out += [" · ".join(meta), ""]
        if q["stands"]:
            out += ["Stan: " + atoms.one_line(q["stands"], 420), ""]
        if q["closes"]:
            out += ["Zamyka się, gdy: " + atoms.one_line(q["closes"], 300), ""]
        for d, t in q["steps"]:
            out.append("- [%s] %s" % ("x" if d else " ", t))
        if q["steps"]:
            out.append("")
        if q["caveat"]:
            out += ["> ⚠ " + atoms.one_line(q["caveat"], 420), ""]
        out += ["Pełny rekord: [`questions/%s.md`](questions/%s.md)" % (q["id"], q["id"]), ""]

    text = "\n".join(out).rstrip() + "\n"
    if "--stdout" in sys.argv:
        sys.stdout.write(text)
    else:
        atoms.write_text(os.path.join(atoms.ROOT, "OPEN_QUESTIONS.md"), text)
        print("zapisano OPEN_QUESTIONS.md: pytań %d, wykonanych kroków %d z %d"
              % (len(qs), done, total))


if __name__ == "__main__":
    main()
