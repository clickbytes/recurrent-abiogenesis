#!/usr/bin/env python3
"""A popular summary of about five pages, written by an outside agent and checked here.

    python tools/tldr.py                write build/tldr.md and print build/tldr.pdf
    python tools/tldr.py --check FILE   check a text that is already written, and stop
    python tools/tldr.py --self-test    the checks, each also on a text that must fail

Run after `python build.py`. The agent is OpenCode, run without a window
(`opencode run`), with the model named in TLDR_MODEL; it is given one file made
here from build/BRIEF.md and the two abstracts, and the instructions in
tools/tldr-prompt.md. Nothing else of the repository is shown to it and it is run
in an empty directory.

Why the checks. A summary written by a model is the kind of text this project has
been burnt by: three briefings written by hand each asserted something the records
had withdrawn. This one is read by nobody before a release, on the author's
decision of 2 December 2026, so what can be checked by a script is checked:

    every number in it stands in what the agent was given
    three sentences on the state of the evidence stand in it word for word
    a short list of words that oversell is absent
    its length and shape are as asked, and the print is at most five pages

What cannot be checked is whether its sentences are true. The page says so above
its first line, in words written here and not by the agent, and names the paper as
the text that binds. A summary that fails is not released; the paper is.

build/tldr.md and build/tldr.pdf are neither tracked nor checked by the build: two
runs of an agent never give the same text.
"""
import os
import re
import shutil
import subprocess
import sys
import tempfile

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BUILD = os.path.join(ROOT, "build")
SOURCES = [("The project's generated brief", "build/BRIEF.md"),
           ("Abstract of the main paper", "manuscript/00a-abstract.md"),
           ("Abstract of the lead article", "manuscript/companion/00a-abstract.md")]
REQUIRED = ["No independent origin of life has been observed.",
            "No rate of origin has been measured and no bound has been set.",
            "This work has not been peer reviewed."]
FORBIDDEN = ["proves", "proven", "proof", "breakthrough", "groundbreaking", "revolutionary",
             "discovery", "discovered"]
WORDS = (1100, 1700)
SECTIONS = (4, 7)
PAGES = 5
DEFAULT_MODEL = "opencode/deepseek-v4.1-flash-free"
NUMBER = re.compile(r"(?<![\w.])\d[\d,]*(?:\.\d+)?(?![\w]|\.\d)")


def read(rel):
    with open(os.path.join(ROOT, rel), encoding="utf-8") as fh:
        return fh.read()


def bundle():
    """The one file the agent is given."""
    parts = []
    for title, rel in SOURCES:
        parts.append("=" * 20 + " %s (%s) " % (title, rel) + "=" * 20 + "\n\n" + read(rel).strip())
    return "\n\n".join(parts) + "\n"


def numbers(text):
    """The numbers of a text as written, thousands separators removed; single digits left out."""
    found = set()
    for m in NUMBER.finditer(text):
        n = m.group(0).replace(",", "").rstrip(".")
        if len(n.replace(".", "")) >= 2:
            found.add(n)
    return found


def problems(text, source):
    """Everything wrong with a summary, as sentences; empty when it may be released."""
    bad = []
    body = text.strip()
    if not body.startswith("# "):
        bad.append("it does not begin with a title on a line beginning '# '")
    if len(re.findall(r"^# ", body, re.M)) != 1:
        bad.append("it has %d titles; one is asked for" % len(re.findall(r"^# ", body, re.M)))
    sections = len(re.findall(r"^## ", body, re.M))
    if not SECTIONS[0] <= sections <= SECTIONS[1]:
        bad.append("it has %d sections under '## ' headings; %d to %d are asked for"
                   % (sections, SECTIONS[0], SECTIONS[1]))
    words = len(re.findall(r"[A-Za-z0-9'’-]+", body))
    if not WORDS[0] <= words <= WORDS[1]:
        bad.append("it has %d words; %d to %d are asked for" % (words, WORDS[0], WORDS[1]))
    for sentence in REQUIRED:
        n = body.count(sentence)
        if n != 1:
            bad.append("the sentence '%s' stands in it %d times; once, word for word, is asked for"
                       % (sentence, n))
    for word in FORBIDDEN:
        if re.search(r"\b%s\b" % re.escape(word), body, re.I):
            bad.append("it uses the word '%s'" % word)
    strange = sorted(numbers(body) - numbers(source), key=lambda n: (len(n), n))
    if strange:
        bad.append("these numbers are not in what the agent was given: %s" % ", ".join(strange))
    if re.search(r"^\s*\|.*\|\s*$", body, re.M):
        bad.append("it holds a table")
    if re.search(r"!\[|\]\(|https?://", body):
        bad.append("it holds an image or a link")
    return bad


def front_version():
    found = re.search(r"^Version (\d+(?:\.\d+)+)\.", read("manuscript/00-front.md"), re.M)
    if not found:
        raise SystemExit("manuscript/00-front.md: no line beginning 'Version N.N.' was found")
    return found.group(1)


def framed(text, model, version):
    """The summary with the lines above and below it that are written here, not by the agent."""
    title, _, rest = text.strip().partition("\n")
    return "\n".join([
        title,
        "",
        "**A popular summary of *Recurrent Abiogenesis on Earth*, version %s.** It was written by "
        "a language model (`%s`) from the project's generated brief and two abstracts. A script "
        "checked that its numbers stand in that material and that three sentences on the state of "
        "the evidence stand in it word for word. **Nobody read it before it was released, and no "
        "script can check that its sentences are true.** Where it and the paper differ, the paper "
        "is right: `paper.pdf`, in the same release." % (version, model),
        "",
        "---",
        "",
        rest.strip(),
        "",
        "---",
        "",
        "*Written for version %s. The paper, its supplements and the record of everything it got "
        "wrong are in the same release.*" % version,
        "",
    ])


def ask(model, prompt, source):
    """One reply of the agent, as text. Raises SystemExit if it gives none."""
    exe = shutil.which("opencode")
    if not exe:
        raise SystemExit("opencode is not installed, so no summary is written "
                         "(npm install -g @opencode/cli)")
    with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as empty:
        given = os.path.join(empty, "material.md")
        with open(given, "w", encoding="utf-8", newline="\n") as fh:
            fh.write(source)
        # The instructions go in a file as well: a command line of many lines does not
        # survive the launcher on every system, and the first run here was answered as
        # if only its first paragraph had arrived.
        asked = os.path.join(empty, "instructions.md")
        with open(asked, "w", encoding="utf-8", newline="\n") as fh:
            fh.write(prompt + "\n")
        try:
            r = subprocess.run([exe, "run", "--standalone", "--model", model, "-f", asked, "-f", given,
                                "Follow instructions.md exactly, using only material.md. "
                                "Reply with the summary only."],
                               cwd=empty, capture_output=True, timeout=900)
        except subprocess.TimeoutExpired:
            raise SystemExit("the agent did not answer within 15 minutes")
    out = r.stdout.decode("utf-8", "replace").replace("\r\n", "\n").strip()
    if r.returncode != 0 or not out:
        tail = re.sub(r"\x1b\[[0-9;]*m", "", r.stderr.decode("utf-8", "replace")).strip()
        raise SystemExit("the agent gave no summary (exit code %d): %s"
                         % (r.returncode, tail.splitlines()[-1][:300] if tail else "no message"))
    # a reply wrapped in a code fence is the text inside it
    fenced = re.match(r"^```(?:markdown|md)?\n(.*)\n```$", out, re.S)
    return (fenced.group(1) if fenced else out).strip() + "\n"


def write():
    import assemble
    import pdf
    model = os.environ.get("TLDR_MODEL") or DEFAULT_MODEL
    version = front_version()
    source = bundle()
    prompt = read("tools/tldr-prompt.md").strip()
    text, bad = "", []
    for attempt in (1, 2):
        said = prompt if attempt == 1 else (
            prompt + "\n\nYour previous reply was thrown away by the script, for these reasons:\n- "
            + "\n- ".join(bad) + "\nWrite it again in full, with these put right.")
        text = ask(model, said, source)
        bad = problems(text, source)
        print("attempt %d with %s: %s" % (attempt, model, "passes" if not bad else
                                          "%d thing(s) wrong" % len(bad)))
        for b in bad:
            print("  " + b)
        if not bad:
            break
    if bad:
        with open(os.path.join(BUILD, "tldr.rejected.md"), "w", encoding="utf-8", newline="\n") as fh:
            fh.write(text)
        raise SystemExit("no summary is released: the agent's text failed the checks twice "
                         "(kept as build/tldr.rejected.md, which is not tracked)")
    page = framed(text, model, version)
    md, html, out = (os.path.join(BUILD, n) for n in ("tldr.md", "tldr.print.html", "tldr.pdf"))
    with open(md, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(page)
    with open(html, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(assemble.to_html(page.split("\n", 1)[0].lstrip("# ").strip(), page))
    try:
        exe = pdf.browser()
        _, cut = pdf.cut_off(exe, html)
        if cut:
            raise SystemExit("build/tldr.pdf not printed: %s" % "; ".join(cut))
        size, pages = pdf.print_page(exe, html, out)
    finally:
        os.remove(html)
    if pages > PAGES:
        os.remove(out)
        raise SystemExit("no summary is released: the print has %d pages and %d are allowed"
                         % (pages, PAGES))
    print("build/tldr.pdf %d bytes, %d pages" % (size, pages))
    return 0


def self_test():
    ok = True
    source = "Of 81 clues, 48 are found. The archive holds 1,234 entries and 41.6 percent of clusters."
    filler = " ".join(["word"] * 1150)
    good = ("# A title\n\n## One\n\n" + REQUIRED[0] + "\n\n## Two\n\n" + REQUIRED[1] + "\n\n## Three\n\n"
            + REQUIRED[2] + "\n\n## Four\n\nOf 81 clues, 48 are found, and 1234 entries are held. "
            + filler + "\n")

    def case(name, text, want):
        nonlocal ok
        bad = problems(text, source)
        hit = (not bad) if want is None else any(want in b for b in bad)
        ok = ok and hit
        print("%s  %s: %s" % ("PASS" if hit else "FAIL", name, "; ".join(bad)[:110] or "nothing wrong"))

    case("a summary as asked passes", good, None)
    case("a number not in the material is caught", good.replace("48 are found", "49 are found"),
         "not in what the agent was given: 49")
    case("a decimal not in the material is caught", good + "It is 41.7 percent.\n", "41.7")
    case("a required sentence reworded is caught",
         good.replace(REQUIRED[0], "No independent origin of life was observed."), "0 times")
    case("a required sentence twice is caught", good + REQUIRED[2] + "\n", "2 times")
    case("a word that oversells is caught", good + "This proves it.\n", "the word 'proves'")
    case("too short is caught", good.replace(filler, "word"), "words")
    case("too few sections is caught", good.replace("## Four\n\n", ""), "sections")
    case("a table is caught", good + "\n| a | b |\n", "a table")
    case("a link is caught", good + "\nSee https://example.org\n", "a link")
    fr = framed(good, "m/x", "9.9")
    shape = fr.startswith("# A title\n") and "Nobody read it before it was released" in fr and "version 9.9" in fr
    ok = ok and shape
    print("%s  the frame keeps the title first and says who wrote it and that nobody read it"
          % ("PASS" if shape else "FAIL"))
    nums = numbers("In 2026, 1,234 of 5 were 41.6 percent; version 5.19.1 and 7.") == {"2026", "1234", "41.6"}
    ok = ok and nums
    print("%s  numbers: thousands joined, single digits and version strings left out"
          % ("PASS" if nums else "FAIL"))
    print("ALL PASS" if ok else "SOME FAILED")
    return 0 if ok else 1


def main():
    if "--self-test" in sys.argv:
        return self_test()
    if "--check" in sys.argv:
        path = sys.argv[sys.argv.index("--check") + 1]
        with open(path, encoding="utf-8") as fh:
            bad = problems(fh.read(), bundle())
        for b in bad:
            print(b)
        print("passes" if not bad else "%d thing(s) wrong" % len(bad))
        return 1 if bad else 0
    return write()


if __name__ == "__main__":
    sys.exit(main())
