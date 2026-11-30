#!/usr/bin/env python3
"""Assemble the manuscript from its sections and atoms.

There is no pandoc, LaTeX, quarto or make on this machine, and the build
does not need them. Sections are read in the order given by
`manuscript/ORDER.txt`. Four markers are rendered from the atoms:

    <!-- claims: thread=T-NN -->   the clue table of one thread
    <!-- questions -->             the open questions, from questions/
    <!-- conjectures -->           the what-if register, from conjectures/
    <!-- register -->              the register of entities, from register/
    <!-- novelty -->               the register by which meaning of new it
                                   reaches, from the novelty field
    <!-- physical -->              the questions needing a laboratory, a season
                                   or access, from the needs field

Output:

    build/paper.md          the assembled manuscript
    build/supplements.md    the assembled supplements
    build/companion.md      the third-meaning claim, from the same records
    build/paper.html        the paper and supplements, in one page

Tables are generated, not stored: editing an atom changes the manuscript
on the next build, and tools/check.py fails when the two disagree.

Usage:
    python tools/assemble.py [--no-html]
"""

import html
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import atoms  # noqa: E402

ROOT = atoms.ROOT
CLAIMS_MARKER = re.compile(r"^<!-- claims: thread=(T-\d+) -->$", re.M)
# A marker occupies a line of its own. Anything else that looks like one --
# a mention of it in prose, inside backticks, in a history row -- is prose.
# Version 4.4 learned this by rendering a table into the middle of Supplement
# H, because four of the five markers were matched by plain string
# replacement while the claims marker had always been anchored.
def marker_re(name):
    return re.compile(r"^<!-- %s -->$" % re.escape(name), re.M)


ANY_MARKER = re.compile(r"^<!--.*-->$", re.M)
STATUS_WORD = {"open": "open", "proposed": "proposed", "answered": "answered",
               "closed": "closed"}


def natural(key):
    return [int(x) if x.isdigit() else x for x in re.split(r"(\d+)", key)]


def raw_section(body, name):
    """Section text with its line structure kept, for multi-paragraph prose."""
    m = re.search(r"^## %s\s*\n(.*?)(?=^## |\Z)" % re.escape(name), body, re.S | re.M)
    return m.group(1).strip() if m else ""


def render_claims(thread):
    rows = [(fm, body) for _, fm, body in atoms.load("claims") if fm["thread"] == thread]
    rows.sort(key=lambda r: natural(r[0]["id"]))
    if not rows:
        return "*W tym wątku nie ma numerowanych przesłanek.*"
    out = ["| Nr | Przesłanka | Jak to czytać przy hipotezie | Wyjaśnienie standardowe | Ocena | Siła | Źródło |",
           "| --- | --- | --- | --- | --- | --- | --- |"]
    for fm, body in rows:
        out.append("| %s | %s | %s | %s | %s%s | %s | %s |" % (
            fm["id"], atoms.section(body, "What was observed"),
            atoms.section(body, "How it reads under the hypothesis"),
            atoms.section(body, "The standard explanation"),
            fm["certainty"], fm["discriminates"], fm["strength"],
            "; ".join(atoms.aslist(fm, "sources"))))
    return "\n".join(out)


def render_conjectures():
    rows = [(fm, body) for _, fm, body in atoms.load("conjectures")]
    rows.sort(key=lambda r: natural(r[0]["id"]))
    out = ["| ID | Co jeśli | Przesłanki | Test | Stan obecny |",
           "| --- | --- | --- | --- | --- |"]
    for fm, body in rows:
        out.append("| %s | %s | %s | %s | %s |" % (
            fm["id"], atoms.section(body, "What if"), atoms.section(body, "Rests on"),
            atoms.section(body, "Test"), atoms.section(body, "Standing today")))
    return "\n".join(out)


# M motif, R non-coding replicon, P protein-coding replicon, C cell-like,
# X non-nucleic carrier, G giant element, L laboratory origin, K laboratory
# control. Any id whose first letter is missing here would raise on sort.
REGISTER_ORDER = "MRPCXGLK"


def render_register():
    rows = [(fm, body) for _, fm, body in atoms.load("register")]
    rows.sort(key=lambda r: (REGISTER_ORDER.index(r[0]["id"][0]), natural(r[0]["id"])))
    out = ["| ID | Obiekt | Wielkość | Sygnatury | Poziom | Kryterium odrzucenia |",
           "| --- | --- | --- | --- | --- | --- |"]
    for fm, body in rows:
        out.append("| %s | %s | %s | %s | %s | %s |" % (
            fm["id"], atoms.section(body, "Entity"), atoms.section(body, "Size"),
            atoms.section(body, "Signatures"), atoms.section(body, "Level"),
            atoms.section(body, "Kill criterion")))
    return "\n".join(out)


def render_novelty():
    """The register by which of Section 1.4's four meanings of *new* it reaches.

    This is a summary, one row per meaning rather than per record, so it does
    not collide with the row count that verifies the register table. The
    counts are computed, so the sentence that quotes them cannot drift from
    the records. `strong` is listed even at zero, because zero is the point.
    """
    rows = [fm for _, fm, _ in atoms.load("register") if fm]
    labels = [
        ("science", "Nowy dla nauki", "wcześniej nieopisany; nie mówi nic o początku"),
        ("state", "Nowy stan dziedziczny", "Sekcja 1.4: nie początek układu żywego"),
        ("unit", "Nowa jednostka propagacji", "istniejący wcześniej materiał przekazujący swoje warianty w inny sposób albo partnerzy tworzący jedną rozmnażającą się organizację"),
        ("strong", "Abiogeneza w sensie mocnym", "układ dziedziczny z chemii nieożywionej, niedziedziczący po żadnej istniejącej linii"),
        ("undetermined", "Nierozstrzygnięte", "to, co ten rejestr ma przechowywać"),
    ]
    out = ["| Znaczenie słowa „nowy” | Wpisy | Co stwierdza |",
           "| --- | --- | --- |"]
    for key, name, gloss in labels:
        n = sum(1 for fm in rows if str(fm.get("novelty")) == key)
        out.append("| %s | **%d** | %s |" % (name, n, gloss))
    out.append("| | **%d** | |" % len(rows))
    return "\n".join(out)


def render_physical():
    """The questions that cannot be answered out of data alone.

    Rendered rather than written, so that a handover list cannot drift from
    the questions it hands over. Ordered by what it needs, then by id.
    """
    rows = [fm for _, fm, _ in atoms.load("questions")
            if fm and fm["status"] in ("open", "proposed")]
    ORDER = ("laboratory", "field", "access", "person")
    LABEL = {"laboratory": "Laboratorium", "field": "Teren", "access": "Dostęp",
             "person": "Druga osoba"}
    out = ["| Potrzebuje | Pytanie | Potrzebuje także |", "| --- | --- | --- |"]
    seen = set()
    for key in ORDER:
        for fm in sorted((f for f in rows if key in atoms.aslist(f, "needs")),
                         key=lambda f: f["id"]):
            if fm["id"] in seen:
                continue
            seen.add(fm["id"])
            others = [w for w in atoms.aslist(fm, "needs") if w != key]
            out.append("| %s | **%s** %s | %s |"
                       % (LABEL[key], fm["id"], fm["title"].strip('"'),
                          ", ".join(others) or "--"))
    out.append("")
    # The count has to match the rows rendered, not the complement of
    # data-only: a question needing `author` is neither, and the first version
    # of this sentence said twelve above a table of ten.
    data_only = [f for f in rows if atoms.aslist(f, "needs") == ["data"]]
    waiting = [f for f in rows
               if f["id"] not in seen and atoms.aslist(f, "needs") != ["data"]]
    out.append("Z %d żywych pytań samych danych potrzebuje %d. Wymienione powyżej (%d) "
               "potrzebują przyrządu, sezonu albo dostępu. Dalsze %d czeka na decyzję "
               "albo na inną osobę i jest w J.4."
               % (len(rows), len(data_only), len(seen), len(waiting)))
    return "\n".join(out)


def render_questions():
    out = []
    for _, fm, body in atoms.load("questions"):
        label = fm["id"].replace("Q-0", "Q").replace("Q0", "Q")
        number = int(fm["id"].split("-")[1])
        head = "**Q%d. %s**" % (number, fm["title"])
        discussion = raw_section(body, "Discussion")
        if discussion:
            out.append("%s %s" % (head, discussion))
        else:
            parts = ["%s *Status: %s.*" % (head, STATUS_WORD.get(fm["status"], fm["status"]))]
            stands = atoms.section(body, "Where it stands")
            closes = atoms.section(body, "What would close it")
            caveat = atoms.section(body, "Caveat")
            if stands:
                parts.append(stands)
            if closes:
                parts.append("*Co by je zamknęło:* " + closes)
            if caveat:
                parts.append("*Zastrzeżenie:* " + caveat)
            out.append(" ".join(parts))
        out.append("")
    return "\n".join(out).rstrip()


def read_order(folder):
    names = []
    for line in atoms.read_text(os.path.join(ROOT, folder, "ORDER.txt")).split("\n"):
        line = line.strip()
        if line and not line.startswith("#"):
            names.append(line)
    return names


def assemble(folder):
    parts, counts = [], {"claims": 0, "questions": 0, "conjectures": 0,
                         "register": 0, "novelty": 0, "physical": 0}
    for name in read_order(folder):
        path = os.path.join(ROOT, folder, name)
        if not os.path.exists(path):
            raise SystemExit("ORDER.txt wymienia sekcję, której nie ma: %s/%s"
                             % (folder, name))
        text = atoms.read_text(path)

        def claims_sub(m):
            counts["claims"] += 1
            return render_claims(m.group(1))

        text = CLAIMS_MARKER.sub(claims_sub, text)
        for name, key, fn in (("questions", "questions", render_questions),
                              ("conjectures", "conjectures", render_conjectures),
                              ("register", "register", render_register),
                              ("novelty", "novelty", render_novelty),
                              ("physical", "physical", render_physical)):
            pattern = marker_re(name)
            hits = len(pattern.findall(text))
            if hits:
                counts[key] += hits
                text = pattern.sub(lambda m, fn=fn: fn(), text)
        parts.append(text.rstrip())
    return "\n\n".join(parts) + "\n", counts


def to_html(title, *docs):
    def inline(t):
        t = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", t)
        t = re.sub(r"(?<!\*)\*([^*\n]+)\*(?!\*)", r"<em>\1</em>", t)
        t = re.sub(r"~~(.+?)~~", r"<s>\1</s>", t)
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
    return ("<!doctype html>\n<html lang=\"pl\"><head><meta charset=\"utf-8\">\n"
            "<meta name=\"viewport\" content=\"width=device-width,initial-scale=1\">\n"
            "<title>%s</title>\n<style>%s</style></head><body>\n%s\n</body></html>\n"
            % (html.escape(title), style, "\n".join(body)))


def main():
    os.makedirs(os.path.join(ROOT, "build"), exist_ok=True)
    paper, c1 = assemble("manuscript")
    sups, c2 = assemble(os.path.join("manuscript", "supplements"))
    comp, c3 = assemble(os.path.join("manuscript", "companion"))
    atoms.write_text(os.path.join(ROOT, "build", "paper.md"), paper)
    atoms.write_text(os.path.join(ROOT, "build", "supplements.md"), sups)
    atoms.write_text(os.path.join(ROOT, "build", "companion.md"), comp)

    def describe(c):
        return ", ".join("%d %s" % (v, k) for k, v in c.items() if v) or "bez znaczników"

    print("build/paper.md        %6d wierszy; wyrenderowano: %s" % (paper.count("\n"), describe(c1)))
    print("build/supplements.md  %6d wierszy; wyrenderowano: %s" % (sups.count("\n"), describe(c2)))
    print("build/companion.md    %6d wierszy; wyrenderowano: %s" % (comp.count("\n"), describe(c3)))

    if "--no-html" not in sys.argv:
        page = to_html("Recurrent Abiogenesis on Earth", paper, "\n---\n", sups)
        atoms.write_text(os.path.join(ROOT, "build", "paper.html"), page)
        print("build/paper.html      %6d bajtów" % len(page))

    both = paper + sups + comp
    problems = []
    # claim and conjecture rows live in the manuscript, register rows in the
    # supplements; the supplements also hold version tables whose first cell
    # looks like a clue number, so each kind is counted where it belongs.
    for label, pattern, folder, where in (
            ("przesłanek", r"^\| \d+\.\d+ \|", "claims", paper),
            ("przypuszczeń", r"^\| W\d+ \|", "conjectures", paper),
            ("wpisów rejestru", r"^\| [%s]\d \|" % REGISTER_ORDER, "register", sups)):
        rendered = len(re.findall(pattern, where, re.M))
        have = len(atoms.load(folder))
        if rendered != have:
            problems.append("wyrenderowano %d wierszy %s z %d rekordów" % (rendered, label, have))
    left = ANY_MARKER.search(both)
    if left:
        problems.append("w wyniku został niewyrenderowany znacznik: %s"
                        % left.group(0))
    # The novelty table is a summary, so its rows are not counted by the
    # patterns above; its own total is checked against the records instead.
    for m in re.finditer(r"^\| \| \*\*(\d+)\*\* \| \|$", comp, re.M):
        if int(m.group(1)) != len(atoms.load("register")):
            problems.append("tabela znaczeń słowa „nowy” sumuje się do %s przy %d wpisach"
                            % (m.group(1), len(atoms.load("register"))))
    if problems:
        print("\nNIEZGODNOŚĆ: " + "; ".join(problems))
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
