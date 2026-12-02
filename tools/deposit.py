#!/usr/bin/env python3
"""Prepare, on this machine only, the files for a Zenodo deposit and for the registration of the analysis of Q-001.

It sends nothing, uploads nothing and changes nothing in the repository. Its output goes to a folder outside
the repository, because a deposit carries the moment it was made and is neither tracked nor checked.

What it makes, from the records and not from memory (CLAUDE.md: nothing describing this project to an outside
reader is written by hand):

  zenodo.json                  the metadata of a deposit, from CITATION.cff: title, description, the author's
                               name, licence, keywords. No e-mail address, affiliation or identifier is added.
  NAME-TAG.zip, NAME-TAG.sha256  `git archive` of the latest tag: the tracked files at that tag and nothing else
  PREREGISTRATION-Q-001.md     the sections of question Q-001 whose headings say they were designed or predicted
                               before a count, each with the tag, the commit and the date of the version that
                               wrote it, so that what was written before what can be shown by the history
  DEPOSIT-README.md            what is in the folder, what the leak check found in the archive, and what remains
                               for the author to do by hand

The leak check lists every e-mail address found in the text files of the archive, with the files, and reports.
It alters nothing. A deposit puts everything in the archive in front of the world and cannot be undone as to what
was deposited, so the decision to make one is the author's alone.

    python tools/deposit.py OUTDIR            make the files
    python tools/deposit.py --self-test       constructed inputs, labelled as such
"""
import hashlib
import io
import json
import os
import re
import subprocess
import sys
import tempfile
import zipfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
EMAIL = re.compile(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}")
TEXT_SUFFIXES = (".md", ".txt", ".tsv", ".csv", ".json", ".bib", ".cff", ".py", ".html", ".xml", ".fa", ".yml", ".yaml", ".sh", ".R", ".toml")


def git(*args):
    cmd = ["git", "-c", "safe.directory=" + ROOT.replace("\\", "/"), "-C", ROOT] + list(args)
    return subprocess.run(cmd, capture_output=True, text=True, check=True).stdout


def latest_tag():
    return git("describe", "--tags", "--abbrev=0").strip()


def tag_info(tag):
    commit = git("rev-list", "-n", "1", tag).strip()
    date = git("log", "-1", "--format=%cI", commit).strip()
    return commit, date


def read_cff(text):
    """The few fields the deposit needs, from a CITATION.cff: title, abstract, keywords, licence, authors, repository."""
    out = {"keywords": [], "authors": []}
    m = re.search(r'^title:\s*"(.*)"\s*$', text, re.M)
    out["title"] = m.group(1) if m else None
    m = re.search(r"^abstract:\s*>-\s*\n((?:[ \t]+.*\n?)+)", text, re.M)
    out["abstract"] = " ".join(m.group(1).split()) if m else None
    m = re.search(r"^license:\s*(\S+)", text, re.M)
    out["license"] = m.group(1) if m else None
    m = re.search(r'^repository-code:\s*"(.*)"', text, re.M)
    out["repository"] = m.group(1) if m else None
    kw = re.search(r"^keywords:\s*\n((?:\s+-\s+.*\n?)+)", text, re.M)
    if kw:
        out["keywords"] = [l.split("-", 1)[1].strip() for l in kw.group(1).splitlines() if l.strip()]
    given = re.search(r'given-names:\s*"(.*)"', text)
    family = re.search(r'family-names:\s*"(.*)"', text)
    if given and family:
        out["authors"].append(family.group(1) + ", " + given.group(1))
    return out


def zenodo_metadata(cff, tag):
    return {"metadata": {"title": cff["title"] + " (" + tag + ")", "upload_type": "publication", "publication_type": "preprint",
                         "description": (cff["abstract"] or "") + " Unpublished and not peer reviewed; cite the version by tag.",
                         "creators": [{"name": a} for a in cff["authors"]], "license": (cff["license"] or "").lower(),
                         "keywords": cff["keywords"], "version": tag,
                         "related_identifiers": [{"identifier": cff["repository"], "relation": "isSupplementTo", "scheme": "url"}] if cff["repository"] else []}}


def sections(text):
    """[(heading, body)] for the second-level headings of a record."""
    parts = re.split(r"^## (.*)$", text, flags=re.M)
    return [(parts[i].strip(), parts[i + 1]) for i in range(1, len(parts) - 1, 2)]


def designed_sections(text):
    """The sections whose heading says they were written, recorded, designed or fixed before a count, and the version each names.
    The words are `written before`, `recorded before`, `designed before`, `fixed before` and `designed and predicted`, whole words:
    a heading that says `fixed beforehand` or `what happened to the prediction` is a result's and is not taken."""
    out = []
    for heading, body in sections(text):
        m = re.match(r"Version (5\.\d+(?:\.\d+)?)\b", heading)
        if m and re.search(r"\b(written|recorded|designed|fixed) before\b|designed and predicted", heading, re.I):
            out.append((m.group(1), heading, body))
    return out


def result_sections(text):
    """The other sections of a version, whose heading names what was counted or found."""
    designed = set(v for v, _, _ in designed_sections(text))
    out = []
    for heading, body in sections(text):
        m = re.match(r"Version (5\.\d+(?:\.\d+)?)\b", heading)
        if m and m.group(1) not in designed and re.search(r"result|count|measure|held|fall|stopped|stands|catalogue|appear|zero|nothing", heading, re.I):
            out.append((m.group(1), heading))
    return out


def tag_of_version(version):
    try:
        tag = "v" + version
        commit, date = tag_info(tag)
        return tag, commit[:10], date
    except subprocess.CalledProcessError:
        return None, None, None


def preregistration(text, tag):
    lines = ["# Registration of the analysis of question Q-001: the rate at which replicon lineages appear",
             "",
             "Generated from the records of this repository at tag " + tag + " by `tools/deposit.py`, and not written by hand. "
             "Each section below is the text of the question's record as it stands, preceded by the tag, the commit and the date of the version that wrote it. "
             "That a section was written before a count is shown by the date of its tag and of the tag of the result that followed, not by this document.",
             "", "## What was written before a count, with the version that wrote it", "",
             "| Section | Version | Tag | Commit | Date of the commit |", "| --- | --- | --- | --- | --- |"]
    designed = designed_sections(text)
    for version, heading, _ in designed:
        t, c, d = tag_of_version(version)
        lines.append("| %s | %s | %s | %s | %s |" % (heading.replace("|", "/"), version, t or "no tag", c or "", d or ""))
    lines += ["", "## What followed, as the headings of the record name it", "", "| Section | Tag | Date of the commit |", "| --- | --- | --- |"]
    for version, heading in result_sections(text):
        t, c, d = tag_of_version(version)
        lines.append("| %s | %s | %s |" % (heading.replace("|", "/"), t or "no tag", d or ""))
    lines += ["", "## The sections themselves", ""]
    for version, heading, body in designed:
        lines += ["### " + heading, "", body.strip(), ""]
    return "\n".join(lines) + "\n"


def leak_check(zip_path):
    found = {}
    with zipfile.ZipFile(zip_path) as z:
        for info in z.infolist():
            if info.is_dir() or not info.filename.endswith(TEXT_SUFFIXES) or info.file_size > 50 * 1024 * 1024:
                continue
            try:
                body = z.read(info.filename).decode("utf-8", errors="ignore")
            except Exception:
                continue
            for e in set(EMAIL.findall(body)):
                found.setdefault(e, []).append(info.filename)
    return found


THIRD_PARTY = ("sources/", "analysis/archive/")


def classify_leaks(found):
    """(own, third): the addresses that appear in at least one file outside the folders of other people's papers and records, and the rest.
    The folders are `sources/` and `analysis/archive/`, which hold published articles, pasted reviews and records of other people's deposits."""
    own, third = {}, {}
    for e, files in found.items():
        # a path inside the zip begins with the archive's own folder name; it is dropped before the test
        paths = [f.split("/", 1)[1] if "/" in f else f for f in files]
        (third if all(p.startswith(THIRD_PARTY) for p in paths) else own)[e] = files
    return own, third


def sha256_file(path):
    h = hashlib.sha256()
    with open(path, "rb") as fh:
        for chunk in iter(lambda: fh.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def main(out):
    if os.path.abspath(out).startswith(ROOT):
        raise SystemExit("OUTDIR must be outside the repository")
    os.makedirs(out, exist_ok=True)
    tag = latest_tag()
    commit, date = tag_info(tag)
    cff = read_cff(io.open(os.path.join(ROOT, "CITATION.cff"), encoding="utf-8").read())
    with io.open(os.path.join(out, "zenodo.json"), "w", encoding="utf-8", newline="\n") as fh:
        fh.write(json.dumps(zenodo_metadata(cff, tag), ensure_ascii=False, indent=2) + "\n")
    name = "recurrent-abiogenesis-" + tag
    archive = os.path.join(out, name + ".zip")
    git("archive", "--format=zip", "--prefix=" + name + "/", "-o", archive, tag)
    digest = sha256_file(archive)
    with io.open(os.path.join(out, name + ".sha256"), "w", encoding="utf-8", newline="\n") as fh:
        fh.write(digest + "  " + name + ".zip\n")
    q1 = git("show", tag + ":questions/Q-001.md")
    with io.open(os.path.join(out, "PREREGISTRATION-Q-001.md"), "w", encoding="utf-8", newline="\n") as fh:
        fh.write(preregistration(q1, tag))
    leaks = leak_check(archive)
    with zipfile.ZipFile(archive) as z:
        n_files = sum(1 for i in z.infolist() if not i.is_dir())
    lines = ["# What is in this folder", "",
             "Made by `tools/deposit.py` from tag " + tag + " (commit " + commit[:10] + ", " + date + "). **Nothing has been sent anywhere.**", "",
             "- `zenodo.json`: the metadata of a deposit, from CITATION.cff. Draft: the type of the deposit and its licence are for the author to confirm.",
             "- `" + name + ".zip` and `" + name + ".sha256`: the tracked files at the tag, " + str(n_files) + " files, SHA-256 " + digest + ".",
             "- `PREREGISTRATION-Q-001.md`: the sections of question Q-001 written before a count, with their tags and dates, generated from the record.", "",
             "## Leak check of the archive", ""]
    own, third = classify_leaks(leaks)
    lines.append("%d e-mail addresses were found in the text files of the archive. %d are only in files of other people's published papers or records (`sources/`, `analysis/archive/`), "
                 "which are already public in them; %d are in at least one file outside those folders, and are listed." % (len(leaks), len(third), len(own)))
    lines.append("")
    if own:
        for e, files in sorted(own.items()):
            lines.append("- `" + e + "` in " + str(len(files)) + " file(s), among them " + ", ".join("`" + f + "`" for f in sorted(files)[:5]))
    else:
        lines.append("None is in a file outside those folders.")
    lines += ["", "## What stays for the author", "",
              "1. Whether to deposit at all. A deposit puts everything in the archive in front of the world, and what was deposited cannot be taken back; a later version can be added, the first stays.",
              "2. The type of the deposit, its licence and who is named, in `zenodo.json`.",
              "3. Where to register the analysis, if anywhere: the file above is a text to be pasted or attached, and the register's own form decides what it accepts.",
              "4. Whether to make the repository public first, since the deposit refers to it."]
    with io.open(os.path.join(out, "DEPOSIT-README.md"), "w", encoding="utf-8", newline="\n") as fh:
        fh.write("\n".join(lines) + "\n")
    print("wrote the folder " + out + ": " + name + ".zip (" + str(n_files) + " files), zenodo.json, PREREGISTRATION-Q-001.md, DEPOSIT-README.md")
    print("e-mail addresses found in the archive: " + str(len(leaks)))
    return 0


def self_test():
    bad = 0

    def case(name, good):
        nonlocal bad
        print("  %s %s" % ("ok  " if good else "FAIL", name))
        bad += not good

    cff = read_cff('title: "A title"\nabstract: >-\n  First line\n  second line.\nlicense: CC-BY-4.0\nauthors:\n  - given-names: "Ann"\n    family-names: "Doe"\nrepository-code: "https://example.org/r"\nkeywords:\n  - one\n  - two\nreferences:\n  - type: generic\n')
    case("the title, abstract, licence, author and keywords are read from a citation file",
         cff["title"] == "A title" and cff["abstract"] == "First line second line." and cff["license"] == "CC-BY-4.0" and cff["authors"] == ["Doe, Ann"] and cff["keywords"] == ["one", "two"])
    meta = zenodo_metadata(cff, "v1.0")["metadata"]
    case("the metadata names the author by name only", meta["creators"] == [{"name": "Doe, Ann"}] and "email" not in json.dumps(meta).lower() and meta["license"] == "cc-by-4.0")
    text = ("## The question\n\nx\n\n## Version 5.10: a prediction written before any table is opened\n\nbody A\n\n## Version 5.11: the result. Counted\n\nbody B\n\n"
            "## Version 5.12: a note\n\nbody C\n\n## Version 5.13: what happened to the prediction\n\nbody D\n\n## Version 5.14: the appearance stands by the criterion fixed beforehand\n\nbody E\n")
    case("a section whose heading says written before is found, and not the result",
         [v for v, _, _ in designed_sections(text)] == ["5.10"] and [v for v, _ in result_sections(text)] == ["5.11", "5.14"])
    case("a heading that says fixed beforehand or what happened to the prediction is not taken as written before",
         "5.13" not in [v for v, _, _ in designed_sections(text)] and "5.14" not in [v for v, _, _ in designed_sections(text)])
    case("a version with no tag is reported as such", tag_of_version("0.0.0-no-such") == (None, None, None))
    with tempfile.TemporaryDirectory() as d:
        z = os.path.join(d, "t.zip")
        with zipfile.ZipFile(z, "w") as zz:
            zz.writestr("a/readme.md", "write to someone@example.org or other@example.net")
            zz.writestr("a/data.bin", "bin@example.org")
            zz.writestr("a/clean.txt", "nothing here")
        found = leak_check(z)
        case("an e-mail address in a text file is found, with its file, and one in a binary file is not looked for", sorted(found) == ["other@example.net", "someone@example.org"] and found["someone@example.org"] == ["a/readme.md"])
    try:
        main(os.path.join(ROOT, "inside-the-repository"))
        refused = False
    except SystemExit:
        refused = not os.path.exists(os.path.join(ROOT, "inside-the-repository"))
    case("an output folder inside the repository is refused, and nothing is made", refused)
    own, third = classify_leaks({"a@x.org": ["r/sources/fulltext/p.xml"], "b@y.org": ["r/sources/fulltext/p.xml", "r/notes.md"], "c@z.org": ["r/analysis/archive/j/s.json"]})
    case("an address found only in other people's papers is told from one in a file of the project's own",
         sorted(third) == ["a@x.org", "c@z.org"] and sorted(own) == ["b@y.org"])
    print("Self-test: %d of 8 constructed cases as expected." % (8 - bad))
    return 1 if bad else 0


if __name__ == "__main__":
    if "--self-test" in sys.argv:
        sys.exit(self_test())
    if len(sys.argv) != 2:
        raise SystemExit(__doc__)
    sys.exit(main(sys.argv[1]))
