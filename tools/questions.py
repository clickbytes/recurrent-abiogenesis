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
MEANING = (("open", "work can start now"),
           ("proposed", "raised, not yet argued in the manuscript"),
           ("answered", "settled as posed, residual task remains"),
           ("closed", "nothing left"))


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
            "lead": next((atoms.section(body, n) for n in atoms.LEAD
                          if atoms.section(body, n)), ""),
            "caveat": atoms.section(body, "Caveat"),
            "steps": [(d == "x", t) for d, t in steps],
        })
    return out


def main():
    qs = load()
    by_id = {q["id"]: q for q in qs}
    qs.sort(key=lambda q: (ORDER[q["status"]], -len(q["blocks"]), q["id"]))

    out = ["# Open questions", "",
           "**Generated from `questions/` by `tools/questions.py`. Do not edit by hand.**",
           "",
           "This is the branch point: where the thinking forks, what each fork would "
           "need to close, and what closing it would unblock. The same records render "
           "Section 22 of the manuscript.", ""]

    counts = {}
    for q in qs:
        counts[q["status"]] = counts.get(q["status"], 0) + 1
    out += ["| Status | Count | Meaning |", "| --- | --- | --- |"]
    for status, meaning in MEANING:
        if counts.get(status):
            out.append("| `%s` | %d | %s |" % (status, counts[status], meaning))
    total = sum(len(q["steps"]) for q in qs)
    done = sum(1 for q in qs for d, _ in q["steps"] if d)
    out += ["", "%d of %d steps complete across %d questions." % (done, total, len(qs)), ""]

    out += ["## The dependency graph", "", "```"]
    for q in qs:
        if q["blocks"]:
            out.append("%s  %s" % (q["id"], atoms.one_line(q["title"], 70)))
            for b in q["blocks"]:
                child = by_id.get(b)
                out.append("  └─ unblocks %s  %s"
                           % (b, atoms.one_line(child["title"], 60) if child else "?"))
    free = [q["id"] for q in qs if not q["blocks"] and not q["blocked_by"]]
    if free:
        out += ["", "independent: " + ", ".join(free)]
    out += ["```", "", "## The questions", ""]

    for q in qs:
        out += ["### %s %s · %s" % (MARK[q["status"]], q["id"], q["title"]), ""]
        meta = ["**%s**" % q["status"]]
        if q["threads"]:
            meta.append("threads " + ", ".join(q["threads"]))
        if q["blocks"]:
            meta.append("unblocks " + ", ".join(q["blocks"]))
        if q["blocked_by"]:
            meta.append("blocked by " + ", ".join(q["blocked_by"]))
        out += [" · ".join(meta), ""]
        if q["stands"]:
            out += ["Where it stands: " + atoms.one_line(q["stands"], 420), ""]
        elif q["lead"]:
            out += ["The question: " + atoms.one_line(q["lead"], 420), ""]
        if q["closes"]:
            out += ["Closes when: " + atoms.one_line(q["closes"], 300), ""]
        for d, t in q["steps"]:
            out.append("- [%s] %s" % ("x" if d else " ", t))
        if q["steps"]:
            out.append("")
        if q["caveat"]:
            out += ["> ⚠ " + atoms.one_line(q["caveat"], 420), ""]
        out += ["Full entry: [`questions/%s.md`](questions/%s.md)" % (q["id"], q["id"]), ""]

    text = "\n".join(out).rstrip() + "\n"
    if "--stdout" in sys.argv:
        sys.stdout.write(text)
    else:
        atoms.write_text(os.path.join(atoms.ROOT, "OPEN_QUESTIONS.md"), text)
        print("wrote OPEN_QUESTIONS.md: %d questions, %d of %d steps complete"
              % (len(qs), done, total))


if __name__ == "__main__":
    main()
