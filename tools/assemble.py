#!/usr/bin/env python3
"""Assemble the manuscript from its sections and atoms.

There is no pandoc, LaTeX, quarto or make on this machine, and the build
does not need them. This reads the section files in the order given by
`manuscript/ORDER.txt`, renders every `<!-- claims: thread=T-NN -->`
marker as a table generated from the claim atoms, and writes:

    build/paper.md          the assembled manuscript
    build/supplements.md    the assembled supplements
    build/paper.html        both, in one self-contained page

The clue tables are **generated, not stored**. Editing a claim atom
changes the manuscript on the next build, which is the point of the split:
the grade distribution, the figures and the prose can no longer disagree
with each other without a check failing.

Usage:
    python tools/assemble.py
    python tools/assemble.py --no-html
"""

import html
import io
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MARKER = re.compile(r"^<!-- claims: thread=(T-\d+) -->$", re.M)

CERT = {"A": "undisputed", "B": "one study or specimen", "C": "disputed or our inference"}


def frontmatter(path):
    text = io.open(path, encoding="utf-8").read()
    end = text.find("\n---\n", 4)
    fm = {}
    for line in text[4:end].split("\n"):
        m = re.match(r"^([a-z_]+):\s*(.*)$", line)
        if m:
            fm[m.group(1)] = m.group(2).strip().strip('"')
    return fm, text[end + 5:]


def section(body, name):
    m = re.search(r"^## %s\s*\n(.*?)(?=^## |\Z)" % re.escape(name), body, re.S | re.M)
    return " ".join(m.group(1).split()) if m else ""


def load_claims():
    d = os.path.join(ROOT, "claims")
    out = []
    for name in sorted(os.listdir(d)):
        if not name.endswith(".md"):
            continue
        fm, body = frontmatter(os.path.join(d, name))
        sources = re.findall(r"^  - \"(.*)\"$",
                             io.open(os.path.join(d, name), encoding="utf-8").read(), re.M)
        out.append({
            "id": fm["id"], "thread": fm["thread"],
            "certainty": fm["certainty"], "discriminates": fm["discriminates"],
            "strength": fm["strength"],
            "observed": section(body, "What was observed"),
            "reading": section(body, "How it reads under the hypothesis"),
            "standard": section(body, "The standard explanation"),
            "sources": sources,
        })
    return out


def render_table(claims, thread):
    rows = [c for c in claims if c["thread"] == thread]
    rows.sort(key=lambda c: [int(x) for x in c["id"].split(".")])
    if not rows:
        return "*No numbered clues in this thread.*"
    out = ["| No. | Clue | Reading under the hypothesis | Standard explanation | Grade | Tag | Source |",
           "| --- | --- | --- | --- | --- | --- | --- |"]
    for c in rows:
        out.append("| %s | %s | %s | %s | %s%s | %s | %s |" % (
            c["id"], c["observed"], c["reading"], c["standard"],
            c["certainty"], c["discriminates"], c["strength"],
            "; ".join(c["sources"])))
    return "\n".join(out)


def read_order(folder):
    path = os.path.join(ROOT, folder, "ORDER.txt")
    names = []
    for line in io.open(path, encoding="utf-8"):
        line = line.strip()
        if line and not line.startswith("#"):
            names.append(line)
    return names


def assemble(folder, claims):
    parts, rendered = [], 0
    for name in read_order(folder):
        path = os.path.join(ROOT, folder, name)
        if not os.path.exists(path):
            print("  missing section: %s" % name)
            continue
        text = io.open(path, encoding="utf-8").read()

        def sub(m):
            nonlocal rendered
            rendered += 1
            return render_table(claims, m.group(1))

        parts.append(MARKER.sub(sub, text).rstrip())
    return "\n\n".join(parts) + "\n", rendered


def to_html(title, *docs):
    def inline(t):
        t = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", t)
        t = re.sub(r"(?<!\*)\*([^*\n]+)\*(?!\*)", r"<em>\1</em>", t)
        t = re.sub(r"`([^`]+)`", r"<code>\1</code>", t)
        t = re.sub(r"!\[([^\]]*)\]\(([^)]+)\)", r'<img alt="\1" src="../\2">', t)
        t = re.sub(r"\[([^\]]+)\]\(([^)]+)\)", r'<a href="\2">\1</a>', t)
        return t

    body = []
    for doc in docs:
        lines = doc.split("\n")
        i = 0
        while i < len(lines):
            line = lines[i]
            if line.startswith("|") and i + 1 < len(lines) and lines[i + 1].startswith("| ---"):
                head = [c.strip() for c in line.strip("|").split("|")]
                body.append("<table><thead><tr>" +
                            "".join("<th>%s</th>" % inline(html.escape(c)) for c in head) +
                            "</tr></thead><tbody>")
                i += 2
                while i < len(lines) and lines[i].startswith("|"):
                    cells = [c.strip() for c in lines[i].strip("|").split("|")]
                    body.append("<tr>" + "".join("<td>%s</td>" % inline(html.escape(c))
                                                 for c in cells) + "</tr>")
                    i += 1
                body.append("</tbody></table>")
                continue
            m = re.match(r"^(#{1,4}) (.+)$", line)
            if m:
                lvl = len(m.group(1))
                body.append("<h%d>%s</h%d>" % (lvl, inline(html.escape(m.group(2))), lvl))
            elif re.match(r"^[-*] ", line):
                items = []
                while i < len(lines) and re.match(r"^[-*] ", lines[i]):
                    items.append("<li>%s</li>" % inline(html.escape(lines[i][2:])))
                    i += 1
                body.append("<ul>" + "".join(items) + "</ul>")
                continue
            elif re.match(r"^\d+\. ", line):
                items = []
                while i < len(lines) and re.match(r"^\d+\. ", lines[i]):
                    items.append("<li>%s</li>" % inline(html.escape(
                        re.sub(r"^\d+\. ", "", lines[i]))))
                    i += 1
                body.append("<ol>" + "".join(items) + "</ol>")
                continue
            elif line.strip() == "---":
                body.append("<hr>")
            elif line.strip():
                body.append("<p>%s</p>" % inline(html.escape(line)))
            i += 1

    style = """
    :root { color-scheme: light dark }
    body { max-width: 46rem; margin: 3rem auto; padding: 0 1.2rem;
           font: 16px/1.65 ui-serif, Georgia, serif; }
    h1,h2,h3,h4 { font-family: ui-sans-serif, system-ui, sans-serif; line-height:1.25 }
    h1 { font-size: 1.9rem } h2 { font-size: 1.35rem; margin-top: 2.4rem }
    h3 { font-size: 1.07rem } h4 { font-size: .97rem }
    table { border-collapse: collapse; width: 100%; margin: 1.2rem 0; font-size: .82rem;
            font-family: ui-sans-serif, system-ui, sans-serif; display: block;
            overflow-x: auto }
    th,td { border: 1px solid #d1d9e0; padding: .35rem .5rem; text-align: left;
            vertical-align: top }
    th { background: #f6f8fa }
    code { font-size: .86em; background: #f6f8fa; padding: .1em .3em; border-radius: 3px }
    img { max-width: 100%; height: auto }
    hr { border: 0; border-top: 1px solid #d1d9e0; margin: 2.5rem 0 }
    @media (prefers-color-scheme: dark) {
      body { background:#0d1117; color:#e6edf3 }
      th { background:#161b22 } th,td { border-color:#2f3742 }
      code { background:#161b22 }
      hr { border-color:#2f3742 }
      a { color:#58a6ff }
    }
    """
    return ("<!doctype html>\n<html lang=\"en\"><head><meta charset=\"utf-8\">\n"
            "<meta name=\"viewport\" content=\"width=device-width,initial-scale=1\">\n"
            "<title>%s</title>\n<style>%s</style></head><body>\n%s\n</body></html>\n"
            % (html.escape(title), style, "\n".join(body)))


def main():
    claims = load_claims()
    os.makedirs(os.path.join(ROOT, "build"), exist_ok=True)

    paper, n1 = assemble("manuscript", claims)
    sups, n2 = assemble(os.path.join("manuscript", "supplements"), claims)

    io.open(os.path.join(ROOT, "build", "paper.md"), "w",
            encoding="utf-8", newline="\n").write(paper)
    io.open(os.path.join(ROOT, "build", "supplements.md"), "w",
            encoding="utf-8", newline="\n").write(sups)
    print("build/paper.md        %6d lines, %2d clue tables generated from atoms"
          % (paper.count("\n"), n1))
    print("build/supplements.md  %6d lines, %2d clue tables" % (sups.count("\n"), n2))

    if "--no-html" not in sys.argv:
        page = to_html("Recurrent Abiogenesis on Earth", paper, "\n---\n", sups)
        io.open(os.path.join(ROOT, "build", "paper.html"), "w",
                encoding="utf-8", newline="\n").write(page)
        print("build/paper.html      %6d bytes" % len(page))

    rows = sum(1 for line in paper.split("\n") if re.match(r"^\| \d+\.\d+ \|", line))
    print("\n%d claim rows rendered from %d atoms." % (rows, len(claims)))
    if rows != len(claims):
        print("MISMATCH: every claim should appear exactly once.")
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
