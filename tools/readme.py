#!/usr/bin/env python3
"""Generate README.md from a hand-written template and the records.

    python tools/readme.py              write README.md
    python tools/readme.py --print      print it instead
    python tools/readme.py --self-test  the helpers, each also on a broken input

The template, tools/readme-template.md, holds the fixed prose and marker LINES of the
form `<!-- readme:NAME -->`, each alone on a line. A marker is a line, never a string:
one named inside prose or backticks is left as written. Fixed prose carries no number
of two or more digits, so that every count in the README comes from the records.

Markers: version, state, read, branches. The branches table is tools/branches.tsv; it
does not ask git whether a branch exists, so a clone without remotes builds the same file.
"""
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import atoms  # noqa: E402
import compile as brief  # noqa: E402

ROOT = atoms.ROOT
TEMPLATE = os.path.join(ROOT, "tools", "readme-template.md")
BRANCHES = os.path.join(ROOT, "tools", "branches.tsv")
OUT = os.path.join(ROOT, "README.md")
REPO = "https://github.com/clickbytes/recurrent-abiogenesis"
HEADER = ("<!-- Generated from tools/readme-template.md by tools/readme.py "
          "(python build.py). Do not edit by hand. -->")
MARKER = re.compile(r"^<!-- readme:([\w-]+) -->$")

READ_ROWS = [
    ("build/paper.md", "the manuscript: the research programme, with the revision history in its supplements"),
    ("build/companion.md", "the lead article, *Steps towards life*: a classification of candidates by what has been measured in each, assembled from the same records"),
    ("build/BRIEF.md", "the whole state of the project as one pasteable brief, generated: what it holds, what it has already killed, and what it needs. Start here if you are auditing it"),
    ("OPEN_QUESTIONS.md", "where the thinking forks, and what closing each fork unblocks"),
    ("EVIDENCE_GAPS.md", "what is lacking, generated: what the case does not show, the work never performed, the sources not read in full"),
    ("TODO.md", "outstanding work, generated from the task records in `tasks/`: what needs work, a decision, or an answer from outside"),
]


def front_version():
    return brief.front_version()


def block_version(version):
    rel = REPO + "/releases/latest"
    return "\n".join([
        "Version **%s**, as on the front page of the paper. The files of the latest release:" % version,
        "",
        "- [Latest release page](%s)" % rel,
        "- [`paper.pdf`](%s/download/paper.pdf), the edition to cite" % rel,
        "- [`paper-reading.pdf`](%s/download/paper-reading.pdf), for reading only, never to be cited" % rel,
        "- [`companion.pdf`](%s/download/companion.pdf), the lead article" % rel,
        "- [`tldr.pdf`](%s/download/tldr.pdf), a popular summary written by a language model and read by nobody before release" % rel,
    ])


def block_state(version, sc):
    h = sc["history"]
    tally = ", ".join("%d %s" % (h.get(k, 0), k) for k in ("against", "for", "neutral"))
    if h.get("mixed"):
        tally += ", %d mixed" % h["mixed"]
    p = sc["power"]
    return "\n".join([
        "Computed from the records of version %s when this file is generated; nothing here is typed." % version,
        "",
        "| | |", "| --- | --- |",
        "| Records in the register | %d, of which %d at the top evidentiary level (an established origin) |"
        % (sc["records"], sc["level4"]),
        "| Graded clues | %d: %s discriminate fully, %s partly, %s not at all |"
        % (sc["clues"], p["2"], p["1"], p["0"]),
        "| Open or proposed questions | %d of %d |" % (sc["questions_open"], sc["questions"]),
        "| Decisions | %d in force, %d superseded |" % (sc["decisions_in_force"], sc["decisions_superseded"]),
        "| Changes in the revision history, by the direction each cut | %s, of %d |" % (tally, sc["history_total"]),
    ])


def block_read():
    rows = ["| File | What it is |", "| --- | --- |"]
    rows += ["| [`%s`](%s) | %s |" % (p, p, d) for p, d in READ_ROWS]
    return "\n".join(rows)


def block_branches(tsv):
    lines = [l for l in tsv.split("\n") if l.strip()]
    if not lines or lines[0].split("\t") != ["branch", "title", "link", "scope", "status"]:
        raise SystemExit("readme.py: branches.tsv must start with the header "
                         "branch, title, link, scope, status (tab separated).")
    out = ["| Branch | Scope | Status |", "| --- | --- | --- |"]
    for n, line in enumerate(lines[1:], 2):
        cells = line.split("\t")
        if len(cells) != 5 or "|" in line or not all(c.strip() for c in cells):
            raise SystemExit("readme.py: branches.tsv line %d must have five non-empty "
                             "tab separated cells and no '|'." % n)
        branch, title, link, scope, status = cells
        out.append("| [%s](%s)<br>`%s` | %s | %s |" % (title, link, branch, scope, status))
    return "\n".join(out)


def prose_numbers(template):
    """Runs of two or more digits in fixed prose, outside marker lines, code spans and links."""
    found = []
    for n, line in enumerate(template.split("\n"), 1):
        if MARKER.match(line):
            continue
        line = re.sub(r"`[^`]*`", "", line)
        line = re.sub(r"\]\([^)]*\)", "]", line)
        line = re.sub(r"https?://\S+", "", line)
        for m in re.finditer(r"\d{2,}", line):
            found.append((n, m.group(0)))
    return found


def render(template, blocks, expand_only_lines=True):
    """Replace each marker line with its block. An unknown marker stops with its name."""
    if expand_only_lines:
        bad = prose_numbers(template)
        if bad:
            raise SystemExit("readme.py: the template's fixed prose carries a number (%s at line %d); "
                             "numbers come only from markers." % (bad[0][1], bad[0][0]))
        out = []
        for line in template.split("\n"):
            m = MARKER.match(line)
            if m:
                if m.group(1) not in blocks:
                    raise SystemExit("readme.py: the template names the marker %r, which is not "
                                     "defined (known: %s)." % (m.group(1), ", ".join(sorted(blocks))))
                out.append(blocks[m.group(1)])
            else:
                out.append(line)
        return "\n".join(out)
    # The broken variant used by the self-test: expands a marker wherever it is written.
    text = template
    for name, body in blocks.items():
        text = text.replace("<!-- readme:%s -->" % name, body)
    return text


def blocks_from_records():
    index = atoms.load_all()
    rows = brief.read_history_rows()
    if not rows:
        raise SystemExit("readme.py: no verdict row was read from the revision history.")
    version = front_version()
    sc = brief.state_counts(index, rows)
    return {
        "version": block_version(version),
        "state": block_state(version, sc),
        "read": block_read(),
        "branches": block_branches(atoms.read_text(BRANCHES)),
    }


def generate():
    body = render(atoms.read_text(TEMPLATE), blocks_from_records())
    return HEADER + "\n" + body.rstrip("\n") + "\n"


def self_test():
    ok = True

    def case(name, fn, want_fail):
        nonlocal ok
        try:
            fn()
            failed, why = False, "ran"
        except (SystemExit, AssertionError) as e:
            failed, why = True, str(e)[:90]
        good = failed == want_fail
        ok = ok and good
        print("%s  %s: %s" % ("PASS" if good else "FAIL", name, why))

    blocks = {"a": "BLOCK-A"}
    good_t = "# T\n\nProse.\n\n<!-- readme:a -->\n\nEnd.\n"

    def expands():
        assert "BLOCK-A" in render(good_t, blocks), "the marker line was not replaced"
        assert "readme:a" not in render(good_t, blocks), "the marker was left"

    case("a marker line is replaced", expands, False)
    case("an unknown marker is refused, by name",
         lambda: render("<!-- readme:zzz -->\n", blocks), True)

    prose_t = "Prose naming `<!-- readme:a -->` in backticks.\n"

    def prose_kept():
        out = render(prose_t, blocks)
        assert "BLOCK-A" not in out, "a marker inside prose was expanded"

    case("a marker named in backticks is not expanded", prose_kept, False)
    case("the same on an expander that works on strings is caught",
         lambda: (_ for _ in ()).throw(AssertionError("expanded")) if "BLOCK-A" in
         render(prose_t, blocks, expand_only_lines=False) else None, True)
    case("fixed prose without a number passes", lambda: render("About 5 or 7 cases `42` [x](a/42).\n", blocks), False)
    case("fixed prose with a number is refused",
         lambda: render("There are 81 clues.\n", blocks), True)
    case("a two-digit number in a link text is refused",
         lambda: render("See [81 clues](x.md).\n", blocks), True)
    case("a version line on the front page is read",
         lambda: (front_version() or (_ for _ in ()).throw(AssertionError("empty"))), False)

    case("a front page without a version line is refused",
         lambda: brief.front_version("Version missing here"), True)
    case("a branches file with the wrong header is refused",
         lambda: block_branches("a\tb\n1\t2\n"), True)
    case("a branches row with four cells is refused",
         lambda: block_branches("branch\ttitle\tlink\tscope\tstatus\na\tb\tc\td\n"), True)
    case("a well-formed branches row is rendered",
         lambda: block_branches("branch\ttitle\tlink\tscope\tstatus\na\tb\tc\td\te\n"), False)
    case("the real template renders", lambda: generate(), False)
    print("self-test %s" % ("passed" if ok else "FAILED"))
    return 0 if ok else 1


def main(argv):
    if "--self-test" in argv:
        return self_test()
    text = generate()
    if "--print" in argv:
        sys.stdout.write(text)
        return 0
    with open(OUT, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text)
    print("README.md  %d lines" % (text.count("\n")))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
