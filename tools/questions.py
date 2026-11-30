#!/usr/bin/env python3
"""Generate OPEN_QUESTIONS.md from the question atoms.

The file is generated and must not be hand-edited: a list maintained by
hand beside a directory of atoms diverges from it within weeks, which is
the failure this repository has already had once with its figures.

Order is by dependency, then by status, then by id — so a question that
unblocks others appears above them regardless of its number.

Usage:
    python tools/questions.py            # write OPEN_QUESTIONS.md
    python tools/questions.py --stdout   # print instead
"""

import io
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ORDER = {"open": 0, "proposed": 1, "answered": 2, "closed": 3}
MARK = {"open": "[ ]", "proposed": "[ ]", "answered": "[~]", "closed": "[x]"}


def read(path):
    text = io.open(path, encoding="utf-8").read()
    end = text.find("\n---\n", 4)
    fm = {}
    for line in text[4:end].split("\n"):
        m = re.match(r"^([a-z_]+):\s*(.*)$", line)
        if m:
            fm[m.group(1)] = m.group(2).strip().strip('"')
    body = text[end + 5:]

    def section(name):
        m = re.search(r"^## %s\s*\n(.*?)(?=^## |\Z)" % re.escape(name),
                      body, re.S | re.M)
        return m.group(1).strip() if m else ""

    def lst(key):
        return [x.strip() for x in fm.get(key, "").strip("[]").split(",") if x.strip()]

    steps = re.findall(r"^- \[([ x])\] (.+)$", body, re.M)
    return {
        "id": fm["id"], "title": fm["title"], "status": fm["status"],
        "threads": lst("threads"), "blocks": lst("blocks"),
        "blocked_by": lst("blocked_by"),
        "closes": section("What would close it"),
        "stands": section("Where it stands"),
        "caveat": section("Caveat"),
        "steps": [(d == "x", t) for d, t in steps],
    }


def one_line(text, limit=240):
    text = " ".join(text.split())
    return text if len(text) <= limit else text[:limit - 1].rsplit(" ", 1)[0] + "…"


def main():
    d = os.path.join(ROOT, "questions")
    qs = [read(os.path.join(d, n)) for n in sorted(os.listdir(d)) if n.endswith(".md")]
    by_id = {q["id"]: q for q in qs}
    qs.sort(key=lambda q: (ORDER[q["status"]], -len(q["blocks"]), q["id"]))

    out = ["# Open questions", "",
           "**Generated from `questions/` by `tools/questions.py`. Do not edit by hand.**",
           "",
           "This is the branch point: where the thinking forks, what each fork would "
           "need to close, and what closing it would unblock. A question is `open` when "
           "work on it can start, `proposed` when it has been raised but not yet "
           "written into the manuscript, `answered` when the question as posed is "
           "settled and a residual task remains, and `closed` when nothing is left.",
           ""]

    counts = {}
    for q in qs:
        counts[q["status"]] = counts.get(q["status"], 0) + 1
    out += ["| Status | Count | Meaning |", "| --- | --- | --- |"]
    for st, meaning in (("open", "work can start now"),
                        ("proposed", "raised, not yet in the manuscript"),
                        ("answered", "settled as posed, residual task remains"),
                        ("closed", "nothing left")):
        if counts.get(st):
            out.append("| `%s` | %d | %s |" % (st, counts[st], meaning))
    out.append("")

    total = sum(len(q["steps"]) for q in qs)
    done = sum(1 for q in qs for d, _ in q["steps"] if d)
    out += ["%d of %d steps complete across %d questions." % (done, total, len(qs)), ""]

    out += ["## The dependency graph", "",
            "```"]
    roots = [q for q in qs if q["blocks"]]
    if roots:
        for q in roots:
            out.append("%s  %s" % (q["id"], one_line(q["title"], 70)))
            for b in q["blocks"]:
                child = by_id.get(b)
                out.append("  └─ unblocks %s  %s"
                           % (b, one_line(child["title"], 60) if child else "?"))
    free = [q for q in qs if not q["blocks"] and not q["blocked_by"]]
    if free:
        out.append("")
        out.append("independent: " + ", ".join(q["id"] for q in free))
    out += ["```", ""]

    out += ["## The questions", ""]
    for q in qs:
        out.append("### %s %s · %s" % (MARK[q["status"]], q["id"], q["title"]))
        out.append("")
        meta = ["**%s**" % q["status"]]
        if q["threads"]:
            meta.append("threads " + ", ".join(q["threads"]))
        if q["blocks"]:
            meta.append("unblocks " + ", ".join(q["blocks"]))
        if q["blocked_by"]:
            meta.append("blocked by " + ", ".join(q["blocked_by"]))
        out.append(" · ".join(meta))
        out.append("")
        if q["stands"]:
            out += ["Where it stands: " + one_line(q["stands"], 420), ""]
        if q["closes"]:
            out += ["Closes when: " + one_line(q["closes"], 300), ""]
        for d, t in q["steps"]:
            out.append("- [%s] %s" % ("x" if d else " ", t))
        if q["steps"]:
            out.append("")
        if q["caveat"]:
            out += ["> ⚠ " + one_line(q["caveat"], 420), ""]
        out.append("Full entry: [`questions/%s.md`](questions/%s.md)" % (q["id"], q["id"]))
        out.append("")

    text = "\n".join(out).rstrip() + "\n"
    if "--stdout" in sys.argv:
        sys.stdout.write(text)
    else:
        path = os.path.join(ROOT, "OPEN_QUESTIONS.md")
        io.open(path, "w", encoding="utf-8", newline="\n").write(text)
        print("wrote OPEN_QUESTIONS.md: %d questions, %d of %d steps complete"
              % (len(qs), done, total))


if __name__ == "__main__":
    main()
