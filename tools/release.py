#!/usr/bin/env python3
"""Gather what a release of one version holds, into dist/, and say what it is.

    python tools/release.py                 gather for the version on the front page (a draft)
    python tools/release.py --decide        print `release` or `nothing`, or refuse with the reason
    python tools/release.py --expect-new    gather, and refuse unless the decision is `release`
    python tools/release.py --version       print the version the front page states
    python tools/release.py --self-test     the helpers, each also on a broken input

A release is made by a push to the main branch that carries a new version, and the
pipeline creates the tag. Pull requests and pushes to `next` only build a draft.
The version is the line `Version N.N.` of manuscript/00-front.md. The decision:

    version has no tag, has history rows, is not below the highest tag   -> release
    version is tagged and the paper, supplements and article are as     -> nothing
      at that tag
                                                                           (tooling only)
    version is tagged and one of them differs from the tag              -> refused
    version has no tag and no history rows                               -> refused
    version has no tag and is below the highest tag                      -> refused

Run after `python build.py --pdf`. Nothing here builds, prints or publishes: it copies
what the build made, writes the notes from the revision history and lists every file with
its SHA-256. `.github/workflows/release.yml` runs it and publishes dist/;
`.github/workflows/ci.yml` runs it for a draft.

The notes are the rows of Supplement H for the version, as written there. Nothing that
describes this project to an outside reader is written by hand, and a release is read by
outside readers before anything else is.

What goes in, and why each is there so that nothing that matters stays behind:

    paper.pdf            the whole: main text, supplements, the revision history; the binding
                         edition, with every withdrawn claim struck and dated
    paper-reading.pdf    the same without the struck passages and the history; for reading,
                         never for citing
    companion.pdf        the lead article, from the same records
    BRIEF.md             the state in computed numbers, leading with what was overturned
    EVIDENCE_GAPS.md     what the case does not show and the work never performed
    OPEN_QUESTIONS.md    the questions, with what would close each
    inputs.tsv           the inputs that are not committed, with sizes and checksums
    NOTES.md             the release notes
    MANIFEST.txt         version, commit, and every file above with its SHA-256

The records, the code, the simulations and the sources held are the repository at the
tag, which the release carries as its source archive.
"""
import hashlib
import os
import re
import shutil
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DIST = os.path.join(ROOT, "dist")

FILES = [
    ("build/paper.pdf", "paper.pdf"),
    ("build/paper-reading.pdf", "paper-reading.pdf"),
    ("build/companion.pdf", "companion.pdf"),
    ("build/BRIEF.md", "BRIEF.md"),
    ("EVIDENCE_GAPS.md", "EVIDENCE_GAPS.md"),
    ("OPEN_QUESTIONS.md", "OPEN_QUESTIONS.md"),
    ("tools/inputs.tsv", "inputs.tsv"),
]
# Written by an outside agent and checked by tools/tldr.py, which releases nothing
# that fails; so it may be absent, and the notes then say that it is.
OPTIONAL = [("build/tldr.pdf", "tldr.pdf")]


def read(rel):
    with open(os.path.join(ROOT, rel), encoding="utf-8") as fh:
        return fh.read()


def front_version(front):
    """The version the front page states, as '5.196'."""
    found = re.search(r"^Version (\d+(?:\.\d+)+)\.", front, re.M)
    if not found:
        raise SystemExit("manuscript/00-front.md: no line beginning 'Version N.N.' was found")
    return found.group(1)


def history_block(history, version):
    """The rows of the revision history for one version, without the heading."""
    lines = history.split("\n")
    heading = "#### Version %s" % version
    starts = [i for i, l in enumerate(lines) if l.strip() == heading]
    if len(starts) != 1:
        raise SystemExit("manuscript/supplements/H-revision-history.md: %d headings read '%s'; "
                         "a release needs exactly one, with the rows of what changed"
                         % (len(starts), heading))
    body = []
    for l in lines[starts[0] + 1:]:
        if l.startswith("#"):
            break
        body.append(l)
    text = "\n".join(body).strip()
    if "|" not in text:
        raise SystemExit("manuscript/supplements/H-revision-history.md: '%s' has no rows" % heading)
    return text


def cuts(block):
    """How many rows of a version cut against, for, or neither."""
    count = {"against": 0, "for": 0, "neutral": 0}
    for l in block.split("\n"):
        cells = [c.strip() for c in l.strip().strip("|").split("|")]
        if len(cells) >= 2 and cells[-1] in count:
            count[cells[-1]] += 1
    return count


def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as fh:
        for chunk in iter(lambda: fh.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def commit():
    r = subprocess.run(["git", "-c", "safe.directory=*", "rev-parse", "HEAD"], cwd=ROOT,
                       capture_output=True, text=True)
    return r.stdout.strip() if r.returncode == 0 and r.stdout.strip() else "unknown"


def notes(version, block, head, summary=False):
    c = cuts(block)
    tldr = ("`tldr.pdf` is a popular summary of five pages at most, **written by a language model "
            "and read by nobody before this release**; a script checked its numbers against the "
            "project's brief and that three sentences on the state of the evidence stand in it "
            "word for word, and where it and the paper differ the paper is right."
            if summary else
            "There is no popular summary (`tldr.pdf`) in this release: the agent that writes it "
            "was not reached, or its text failed the checks.")
    return "\n".join([
        "Version %s of *Recurrent Abiogenesis on Earth*, built from commit `%s`." % (version, head),
        "",
        "**What changed in this version**, as the revision history records it. "
        "Each row is marked for whether it cut against the hypothesis or a claim of this paper, "
        "for it, or neither: %d against, %d for, %d neutral."
        % (c["against"], c["for"], c["neutral"]),
        "",
        block,
        "",
        "**What is attached.** `paper.pdf` is the whole paper with its supplements and revision "
        "history, and is the edition to cite: every withdrawn claim stays in it, struck and dated. "
        "`paper-reading.pdf` leaves the struck passages and the history out and is for reading only. "
        "`companion.pdf` is the lead article, from the same records. `BRIEF.md` is the state in "
        "computed numbers; `EVIDENCE_GAPS.md` is what the case does not show and the work never "
        "performed; `OPEN_QUESTIONS.md` is the questions with what would close each. `inputs.tsv` "
        "lists the inputs that are not committed, with checksums. `MANIFEST.txt` gives the SHA-256 "
        "of every file. The records, code, simulations and sources are the source archive below.",
        "",
        tldr,
        "",
        "Not peer reviewed. These notes are generated by `tools/release.py`.",
        "",
    ])


def parse_version(text):
    """'5.18.1' -> (5, 18, 1); None if it does not parse."""
    if not re.fullmatch(r"\d+(?:\.\d+)+", text):
        return None
    return tuple(int(p) for p in text.split("."))


def git(*args):
    return subprocess.run(["git", "-c", "safe.directory=*"] + list(args), cwd=ROOT,
                          capture_output=True)


def existing_tags():
    r = git("tag", "--list", "v*")
    if r.returncode != 0:
        raise SystemExit("git tag --list failed: %s" % r.stderr.decode("utf-8", "replace").strip())
    return [t.strip() for t in r.stdout.decode("utf-8").split("\n") if t.strip()]


# What a reader is given, as tracked text: the paper, its supplements (which hold every
# record: a question answered or a clue regraded shows there and not in the main text)
# and the lead article. The page and the PDFs are made from these.
CONTENT = ["build/paper.md", "build/supplements.md", "build/companion.md"]


def paper_changed_since(tag):
    """Whether any committed text of CONTENT at HEAD differs from the one at the tag."""
    for path in CONTENT:
        now = git("show", "HEAD:%s" % path)
        then = git("show", "%s:%s" % (tag, path))
        if now.returncode != 0 or then.returncode != 0:
            raise SystemExit("could not read %s at HEAD and at %s: %s"
                             % (path, tag, (now.stderr + then.stderr).decode("utf-8", "replace").strip()))
        if now.stdout != then.stdout:
            return True
    return False


def has_history_rows(version):
    try:
        history_block(read("manuscript/supplements/H-revision-history.md"), version)
    except SystemExit:
        return False
    return True


def decide(version, tags, paper_changed, history_rows):
    """`release` or `nothing`, or SystemExit saying why the push is refused. Pure."""
    tag = "v" + version
    if tag in tags:
        if paper_changed:
            raise SystemExit("the paper changed and the version did not (%s is already tagged and "
                             "the paper, its supplements or the article differ from it); close a version: the version line "
                             "and a row in the revision history" % tag)
        return "nothing"
    if not history_rows:
        raise SystemExit("version %s has no tag and no heading '#### Version %s' with rows in "
                         "manuscript/supplements/H-revision-history.md; write the rows first"
                         % (version, version))
    mine = parse_version(version)
    known = [parse_version(t[1:]) for t in tags]
    known = [k for k in known if k]
    if mine and known and mine < max(known):
        raise SystemExit("version %s has no tag and is lower than the highest tag v%s"
                         % (version, ".".join(str(n) for n in max(known))))
    return "release"


def decision():
    version = front_version(read("manuscript/00-front.md"))
    tags = existing_tags()
    tag = "v" + version
    changed = paper_changed_since(tag) if tag in tags else False
    return decide(version, tags, changed, has_history_rows(version))


def gather(expect_new=False):
    if expect_new:
        if decision() != "release":
            raise SystemExit("nothing to release: this version is already tagged")
    version = front_version(read("manuscript/00-front.md"))
    block = history_block(read("manuscript/supplements/H-revision-history.md"), version)
    missing = [src for src, _ in FILES if not os.path.isfile(os.path.join(ROOT, src))]
    if missing:
        raise SystemExit("not gathered, these are missing: %s. Run `python build.py --pdf` first."
                         % ", ".join(missing))
    if os.path.isdir(DIST):
        shutil.rmtree(DIST)
    os.makedirs(DIST)
    for src, name in FILES:
        shutil.copyfile(os.path.join(ROOT, src), os.path.join(DIST, name))
    summary = False
    for src, name in OPTIONAL:
        if os.path.isfile(os.path.join(ROOT, src)):
            shutil.copyfile(os.path.join(ROOT, src), os.path.join(DIST, name))
            summary = True
    head = commit()
    with open(os.path.join(DIST, "NOTES.md"), "w", encoding="utf-8", newline="\n") as fh:
        fh.write(notes(version, block, head, summary))
    names = sorted(os.listdir(DIST))
    with open(os.path.join(DIST, "MANIFEST.txt"), "w", encoding="utf-8", newline="\n") as fh:
        fh.write("version %s\ncommit %s\n\n" % (version, head))
        for name in names:
            path = os.path.join(DIST, name)
            fh.write("%s  %10d  %s\n" % (sha256(path), os.path.getsize(path), name))
    print("dist/ holds version %s from commit %s:" % (version, head[:7]))
    for name in names + ["MANIFEST.txt"]:
        print("  %-22s %9d bytes" % (name, os.path.getsize(os.path.join(DIST, name))))
    return 0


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

    hist = "# H\n\n#### Version 9.2\n\n| Change | Cut |\n| --- | --- |\n| a | against |\n| b | neutral |\n\n#### Version 9.1\n\n| Change | Cut |\n| --- | --- |\n| c | for |\n"

    def right_block():
        b = history_block(hist, "9.2")
        assert "| a | against |" in b and "| c | for |" not in b, "the block of 9.2 holds the wrong rows"
        assert cuts(b) == {"against": 1, "for": 0, "neutral": 1}, "cuts miscounted: %r" % cuts(b)

    case("history block of one version, and its cuts", right_block, False)
    case("a version with no heading is refused", lambda: history_block(hist, "9.3"), True)
    case("a heading written twice is refused",
         lambda: history_block(hist + "\n#### Version 9.2\n\n| x | for |\n", "9.2"), True)
    case("a heading with no rows is refused",
         lambda: history_block("#### Version 9.4\n\nnothing\n\n#### Version 9.3\n", "9.4"), True)

    def right_front():
        assert front_version("title\n\nVersion 5.18.1. Hypothesis paper.\n") == "5.18.1"

    case("the version on the front page", right_front, False)
    case("a front page with no version is refused", lambda: front_version("title\n"), True)

    def notes_hold():
        n = notes("9.2", history_block(hist, "9.2"), "abc")
        assert "1 against, 0 for, 1 neutral" in n and "| a | against |" in n

    case("the notes carry the rows and the count", notes_hold, False)

    def notes_say_summary():
        without = notes("9.2", history_block(hist, "9.2"), "abc")
        with_it = notes("9.2", history_block(hist, "9.2"), "abc", summary=True)
        assert "There is no popular summary" in without and "read by nobody" not in without
        assert "read by nobody before this release" in with_it and "There is no popular" not in with_it

    case("the notes say whether a summary is attached, and that nobody read it", notes_say_summary, False)
    tags = ["v5.8", "v5.9", "v5.10", "v5.18.1"]

    def d(version, tags=tags, changed=False, rows=True):
        return lambda: decide(version, tags, changed, rows)

    def want(fn, word):
        def run():
            got = fn()
            assert got == word, "got %r, wanted %r" % (got, word)
        return run

    case("a new version above every tag is released", want(d("5.19"), "release"), False)
    case("a new version with no tags at all is released", want(d("1.0", tags=[]), "release"), False)
    case("a tagged version with the paper unchanged releases nothing",
         want(d("5.10"), "nothing"), False)
    case("a tagged version with the paper changed is refused", d("5.10", changed=True), True)
    case("a new version without history rows is refused", d("5.19", rows=False), True)
    case("a new version below the highest tag is refused", d("5.11"), True)
    case("5.10 is above 5.9 by components, not as text", want(d("5.10", tags=["v5.9"]), "release"), False)
    case("5.9 is below 5.10 by components", d("5.9", tags=["v5.10"]), True)
    case("5.18.1 is above 5.18 and below 5.19",
         want(d("5.18.1", tags=["v5.18"]), "release"), False)
    case("tags that do not parse are ignored",
         want(d("5.2", tags=["v5.1", "vfoo", "v9x"]), "release"), False)

    def order():
        assert parse_version("5.10") > parse_version("5.9")
        assert parse_version("5.18.1") > parse_version("5.18")
        assert parse_version("5.x") is None and parse_version("") is None

    case("the order of versions", order, False)

    print("ALL PASS" if ok else "SOME FAILED")
    return 0 if ok else 1


def main():
    if "--self-test" in sys.argv:
        return self_test()
    if "--version" in sys.argv:
        print(front_version(read("manuscript/00-front.md")))
        return 0
    if "--decide" in sys.argv:
        print(decision())
        return 0
    return gather(expect_new="--expect-new" in sys.argv)


if __name__ == "__main__":
    sys.exit(main())
