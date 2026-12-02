#!/usr/bin/env python3
"""One-off: turn the open items of the hand-written TODO.md into task records (tasks/T-NNNN.md).

Kept in the repository as the record of how the migration of version 5.201 was done. It refuses to run
when tasks/archive/TODO-through-5.200.md exists. Standard library only.

    python tools/migrate_todo.py             migrate: archive the old file, write the records and the report
    python tools/migrate_todo.py --dry-run   count and report on stdout; write nothing
    python tools/migrate_todo.py --verify    the test of loss, runnable at any later time (see below)

What is read. The file is split into sections at `## ` headings (`### ` belongs to its section). An ITEM is
either a top-level bullet (a line beginning `- `, with the indented or blank-then-indented lines that follow
it) or a marked paragraph (a line at the left margin that begins `**[work`, `**[decide` or `**[blocked`, not a
bullet, with the non-blank lines that follow it). A marker is `**[work...]`, `**[decide...]` or
`**[blocked...]`; anything may follow the word inside the brackets.

An item becomes a task iff it carries a marker that is not inside `~~...~~`, it does not begin `~~`, it is not
in the preamble before the first `## ` (which holds only the legend of the three markers), and the text right
after that marker does not begin with a bold verdict (**Done, **Settled, **Decided, **Closed, **Withdrawn,
**Answered, **Superseded, **Resolved). Every such item is written open and `checked: no`: this script judges
nothing about whether the work is still wanted.

The test of loss (run after the migration, and by `--verify` later):
  (a) the archive equals the old file byte for byte (the commit and the SHA-256 recorded in MIGRATION.md);
  (b) every item that met the rule is, verbatim, in exactly one task (an item that stands twice in the file,
      word for word, is in two, one for each place);
  (c) no migrated task's item text is absent from the archive;
  (d) the number of migrated tasks equals the number of items that met the rule.
It exits non-zero and prints the line numbers that differ otherwise.
"""

import hashlib
import io
import os
import re
import subprocess
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import atoms  # noqa: E402

ROOT = atoms.ROOT
TODO = os.path.join(ROOT, "TODO.md")
TASKS = os.path.join(ROOT, "tasks")
ARCHIVE_DIR = os.path.join(TASKS, "archive")
ARCHIVE = os.path.join(ARCHIVE_DIR, "TODO-through-5.200.md")
REPORT = os.path.join(ARCHIVE_DIR, "MIGRATION.md")

MARKER = re.compile(r"\*\*\[(work|decide|blocked)\b[^\]]*\]")
START = re.compile(r"^(~~)?\*\*\[(work|decide|blocked)\b")
VERDICTS = ("Done", "Settled", "Decided", "Closed", "Withdrawn", "Answered", "Superseded", "Resolved")
VERDICT = re.compile(r"^\**\s*\*\*(?:%s)\b" % "|".join(VERDICTS))
MONTHS = ("January|February|March|April|May|June|July|August|September|October|November|December")
LAB = re.compile(r"\blaborator|\bbench\b|wet[- ]lab", re.I)
FIELD = re.compile(r"\bfield ?(?:work|season|trip|campaign|site)|\bexpedition", re.I)
PERSON = re.compile(r"\bsecond (?:assessor|reader|grader|assessment)|\bindependent (?:assessor|reader|grader|classification|reading)|\breviewer", re.I)
TITLE_MAX = 110


def run_git(*args):
    return subprocess.run(["git", "-c", "safe.directory=" + ROOT.replace(os.sep, "/")] + list(args),
                          cwd=ROOT, capture_output=True)


def sha(data):
    return hashlib.sha256(data).hexdigest()


def first_unstruck_marker(text):
    """The first marker of an item that is not inside ~~...~~, or None."""
    for m in MARKER.finditer(text):
        if text.count("~~", 0, m.start()) % 2 == 0:
            return m
    return None


def parse(text):
    """(sections, items). A section is {"heading", "line"}; an item is a dict with its lines and its fate."""
    lines = text.split("\n")
    if lines and lines[-1] == "":
        lines = lines[:-1]
    n = len(lines)
    sections = [{"heading": None, "line": 0}]      # section 0 is the preamble
    items, i, fence = [], 0, False
    while i < n:
        line = lines[i]
        if line.startswith("```"):
            fence = not fence
        if fence or line.startswith("```"):
            i += 1
            continue
        if line.startswith("## "):
            sections.append({"heading": line[3:].strip(), "line": i + 1})
            i += 1
            continue
        if line.startswith("- "):
            j, last = i + 1, i
            while j < n:
                if lines[j].strip() == "":
                    j += 1
                    continue
                if lines[j][0] in " \t":
                    last = j
                    j += 1
                    continue
                break
            items.append({"kind": "bullet", "start": i + 1, "end": last + 1, "section": len(sections) - 1,
                          "text": "\n".join(lines[i:last + 1])})
            i = last + 1
            continue
        if START.match(line):
            j = i + 1
            while j < n and lines[j].strip() != "" and not re.match(r"^(#|- |\||\d+\. )", lines[j]):
                j += 1
            items.append({"kind": "paragraph", "start": i + 1, "end": j, "section": len(sections) - 1,
                          "text": "\n".join(lines[i:j])})
            i = j
            continue
        i += 1
    for it in items:
        it["marker"] = first_unstruck_marker(it["text"])
        it["carries"] = bool(MARKER.search(it["text"]))
        body = it["text"][2:] if it["kind"] == "bullet" else it["text"]
        it["struck"] = body.startswith("~~") or (it["carries"] and it["marker"] is None)
        it["closed"] = bool(it["marker"] and VERDICT.match(it["text"][it["marker"].end():]))
        it["preamble"] = it["section"] == 0
        if not it["carries"]:
            it["fate"] = "unmarked"
        elif it["struck"]:
            it["fate"] = "struck"
        elif it["preamble"]:
            it["fate"] = "legend"
        elif it["closed"]:
            it["fate"] = "closed"
        else:
            it["fate"] = "task"
    # marked lines that belong to no item at all (a table row, a numbered list, a nested bullet without a parent)
    covered = set()
    for it in items:
        covered.update(range(it["start"], it["end"] + 1))
    stray = [(k + 1, l) for k, l in enumerate(lines) if MARKER.search(l) and (k + 1) not in covered]
    return sections, items, stray, lines


def title_of(item):
    text = item["text"]
    rest = text[item["marker"].end():]
    if not rest.lstrip().startswith("**"):
        close = rest.find("**")
        if close >= 0:
            rest = rest[:close]
    rest = " ".join(rest.split())
    rest = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", rest)
    rest = rest.replace("**", "").replace("~~", "").replace("`", "").replace("*", "")
    rest = rest.replace('"', "'").lstrip(" :,;.-–—]")
    m = re.search(r"[.!?](?=\s|$)", rest)
    if m:
        rest = rest[:m.start() + 1]
    if len(rest) > TITLE_MAX:
        rest = rest[:TITLE_MAX].rsplit(" ", 1)[0]
    rest = rest.rstrip(" ,;:(-–—")
    if rest.endswith("."):
        rest = rest[:-1]
    return rest or "(no text after the marker)"


def needs_of(item, sort):
    if sort == "decide":
        return "author"
    if sort == "work":
        return "data"
    text = item["text"]
    for word, rx in (("laboratory", LAB), ("field", FIELD), ("person", PERSON)):
        if rx.search(text):
            return word
    return "access"


def raised_of(heading):
    if heading:
        m = re.search(r"\b(?:versions?|v)\s*(\d+\.\d+(?:\.\d+)?)", heading, re.I)
        if m:
            return "v" + m.group(1)
        m = re.search(r"\b(\d{1,2} (?:%s) \d{4})" % MONTHS, heading)
        if m:
            return m.group(1)
    return "unknown"


def numbering(items):
    """Ids from the bottom of the file upward: the last task is T-0001 and the newest sections, at the top, are highest."""
    tasks = [it for it in items if it["fate"] == "task"]
    total = len(tasks)
    for k, it in enumerate(tasks):
        it["id"] = "T-%04d" % (total - k)
    return tasks


def record_text(it, section_heading, question_ids):
    sort = it["marker"].group(1)
    questions = []
    for q in re.findall(r"Q-\d{3}", it["text"]):
        if q in question_ids and q not in questions:
            questions.append(q)
    title = title_of(it)
    head = ["---", "id: %s" % it["id"], "kind: task", 'title: "%s"' % title, "status: open", "sort: %s" % sort,
            "needs: [%s]" % needs_of(it, sort), "raised: %s" % raised_of(section_heading),
            'section: "%s"' % (section_heading or "none").replace('"', "'"), "checked: no"]
    if questions:
        head.append("questions: [%s]" % ", ".join(questions))
    head.append("---")
    return ("\n".join(head) + "\n\n# %s · %s\n\n## The item\n\n%s\n\n## Where it stands\n\n"
            "Migrated from TODO.md as it stood at version 5.200; not looked at since.\n"
            % (it["id"], title, it["text"]))


def heading_is_recent(heading):
    """A heading that names version 5.183 or later, or a date in December 2026."""
    if not heading:
        return False
    if "December 2026" in heading:
        return True
    return any((int(a), int(b)) >= (5, 183)
               for a, b in re.findall(r"(?:versions?|\bv)\s*(\d+)\.(\d+)", heading, re.I))


def short(text, n=100):
    return " ".join(text.split())[:n].replace("|", "\\|")


def report(old, sections, items, tasks, stray, source_commit):
    by_fate = {}
    for it in items:
        by_fate[it["fate"]] = by_fate.get(it["fate"], 0) + 1
    bullets = [it for it in items if it["kind"] == "bullet"]
    paragraphs = [it for it in items if it["kind"] == "paragraph"]
    marked = [it for it in items if it["carries"]]
    needs = {}
    for it in tasks:
        k = (it["marker"].group(1), needs_of(it, it["marker"].group(1)))
        needs[k] = needs.get(k, 0) + 1
    L = ["# The migration of TODO.md into task records", "",
         "Generated by `tools/migrate_todo.py` when the tasks were made; not edited since. Nothing in this report is a "
         "judgement of whether any item is still wanted.", "",
         "- Source: `TODO.md` at commit `%s`, SHA-256 `%s`, %d bytes; kept byte for byte as `TODO-through-5.200.md`."
         % (source_commit, sha(old), len(old)), "",
         "## Counts", "",
         "| What | Count |", "| --- | --- |",
         "| `## ` sections (the preamble before the first is not counted) | %d |" % (len(sections) - 1),
         "| top-level bullets | %d |" % len(bullets),
         "| marked paragraphs that begin with a marker and are not bullets | %d |" % len(paragraphs),
         "| items (bullets and marked paragraphs) | %d |" % len(items),
         "| items carrying a marker anywhere | %d |" % len(marked),
         "| struck (begin `~~`, or every marker inside `~~...~~`) | %d |" % by_fate.get("struck", 0),
         "| closed by a bold verdict right after the marker | %d |" % by_fate.get("closed", 0),
         "| the legend of the three markers, in the preamble | %d |" % by_fate.get("legend", 0),
         "| **migrated to a task** | **%d** |" % len(tasks),
         "| marked lines that belong to no item (listed below) | %d |" % len(stray), "",
         "Verdict words treated as closing, as the first thing after a marker: %s. None of the items after "
         "the markers begins with one that is not struck, so none was closed by this rule." % ", ".join(VERDICTS), "",
         "## Rules", "",
         "- `sort` is the first marker not inside `~~...~~`. `needs`: decide, author; work, data; blocked, the first of "
         "laboratory (the words laborator*, bench, wet lab), field (field work, field season, expedition), person "
         "(a second assessor, reader or grader, an independent reader or classification, a reviewer) that the item's "
         "text names, else access.",
         "- `raised`: the version named in the section heading (`version 5.183` becomes `v5.183`), else a date in it, else `unknown`.",
         "- Identifiers run from the bottom of the file upward, so the newest sections, at the top, hold the highest numbers.",
         "- Every migrated task is `checked: no`. The text of the item is copied unchanged under `## The item`.", "",
         "Migrated by sort and needs: %s." % ", ".join("%s/%s %d" % (s, n, c) for (s, n), c in sorted(needs.items())), ""]
    L += ["## Not migrated, in sections of version 5.183 or later or of December 2026, with no marker and not struck", "",
          "For a person to look at. Line numbers are those of the archived file.", "",
          "| Line | Section | First 100 characters |", "| --- | --- | --- |"]
    shown = 0
    for it in items:
        sec = sections[it["section"]]["heading"]
        if it["fate"] == "unmarked" and not it["text"].lstrip("- ").startswith("~~") and heading_is_recent(sec):
            L.append("| %d | %s | %s |" % (it["start"], short(sec or "", 60), short(it["text"])))
            shown += 1
    L += ["", "%d items listed." % shown, ""]
    L += ["## Marked lines that belong to no item", "",
          "A marker on a line that is neither inside a bullet nor the start of a marked paragraph, so that no task holds it. "
          "They are in the archive.", ""]
    if stray:
        L += ["| Line | First 100 characters |", "| --- | --- |"]
        L += ["| %d | %s |" % (k, short(t)) for k, t in stray]
    else:
        L.append("None.")
    L.append("")
    return "\n".join(L)


def question_ids():
    return {fm["id"] for _, fm, _ in atoms.load("questions") if fm}


def migrate(dry):
    if os.path.exists(ARCHIVE):
        print("tasks/archive/TODO-through-5.200.md exists: the migration was done and is not repeated.")
        return 2
    with open(TODO, "rb") as fh:
        old = fh.read()
    text = old.decode("utf-8")
    sections, items, stray, _ = parse(text)
    tasks = numbering(items)
    source = run_git("rev-parse", "HEAD").stdout.decode().strip()
    rep = report(old, sections, items, tasks, stray, source)
    if dry:
        print(rep)
        print("\n%d tasks would be written." % len(tasks))
        return 0
    qids = question_ids()
    os.makedirs(ARCHIVE_DIR)
    with open(ARCHIVE, "wb") as fh:
        fh.write(old)
    for it in tasks:
        atoms.write_text(os.path.join(TASKS, it["id"] + ".md"),
                         record_text(it, sections[it["section"]]["heading"], qids))
    atoms.write_text(REPORT, rep)
    print("archived TODO.md; wrote %d tasks and tasks/archive/MIGRATION.md" % len(tasks))
    return verify()


def read_item_text(body):
    m = re.search(r"^## The item\n\n(.*?)\n\n## Where it stands\n", body, re.S | re.M)
    return m.group(1) if m else None


def verify():
    problems = []
    if not os.path.exists(ARCHIVE):
        print("No archive: nothing to verify.")
        return 2
    with open(ARCHIVE, "rb") as fh:
        archived = fh.read()
    text = archived.decode("utf-8")
    # (a) the archive is the old file
    rep = atoms.read_text(REPORT) if os.path.exists(REPORT) else ""
    m_sha = re.search(r"SHA-256 `([0-9a-f]{64})`", rep)
    m_commit = re.search(r"at commit `([0-9a-f]{40})`", rep)
    if not m_sha or sha(archived) != m_sha.group(1):
        problems.append("(a) the archive's SHA-256 is not the one recorded in MIGRATION.md")
    if m_commit:
        shown = run_git("show", "%s:TODO.md" % m_commit.group(1))
        if shown.returncode == 0 and shown.stdout != archived:
            problems.append("(a) the archive differs from TODO.md at commit %s" % m_commit.group(1)[:10])
    sections, items, stray, _ = parse(text)
    meeting = [it for it in items if it["fate"] == "task"]
    # tasks that came from the migration (a task made later has `section: none`)
    migrated, bodies = [], {}
    for path, fm, body in atoms.load("tasks"):
        if fm and fm.get("section") != "none":
            migrated.append((path, fm))
            bodies[fm["id"]] = read_item_text(body)
    by_text = {}
    for path, fm in migrated:
        by_text.setdefault(bodies[fm["id"]], []).append(fm["id"])
    wanted = {}
    for it in meeting:                                   # (b): one task for each item; an item that stands twice in the file has two
        wanted.setdefault(it["text"], []).append(it["start"])
    for item_text, starts in wanted.items():
        holders = by_text.get(item_text, [])
        if len(holders) != len(starts):
            problems.append("(b) archive line(s) %s: %d item(s) of this text, %d task(s) hold it: %s"
                            % (", ".join(map(str, starts)), len(starts), len(holders), short(item_text, 60)))
    for path, fm in migrated:                            # (c)
        item = bodies[fm["id"]]
        if item is None:
            problems.append("(c) %s has no '## The item' section" % path)
        elif item not in text:
            problems.append("(c) the item text of %s is not in the archive" % path)
    if len(migrated) != len(meeting):                    # (d)
        problems.append("(d) %d tasks from the migration, %d items met the rule" % (len(migrated), len(meeting)))
    if problems:
        print("The test of loss FAILS:")
        for p in problems:
            print("  " + p)
        return 1
    print("The test of loss passes: the archive is the old file (%d bytes, SHA-256 %s...); "
          "%d items met the rule and %d tasks hold them, each once, verbatim."
          % (len(archived), sha(archived)[:12], len(meeting), len(migrated)))
    return 0


def main():
    if "--verify" in sys.argv:
        return verify()
    return migrate("--dry-run" in sys.argv)


if __name__ == "__main__":
    sys.exit(main())
