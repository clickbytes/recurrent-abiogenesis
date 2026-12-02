#!/usr/bin/env python3
"""Write site/, the small site the release pipeline publishes.

    python tools/site.py              write site/ from build/
    python tools/site.py --self-test  the helper, each case also on a broken input

Run after `python build.py` (which writes the two HTML pages) and, for the PDFs,
after `python tools/pdf.py`. A file that is not in build/ is not linked. The index
is generated and carries no count except the version.
"""
import html
import os
import shutil
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "tools"))

TITLE = "Recurrent Abiogenesis on Earth"
QUESTION = "Is life still arising on Earth, and did it ever stop?"
STATUS = "Unpublished, not peer reviewed."
CLAIM = ("No independent origin has been observed, no rate of origin measured "
         "and no bound set.")
import readme  # noqa: E402

# one statement of the address: the first site published, for version 5.200,
# linked to an address typed here that was not the repository's
REPO = readme.REPO
RELEASES = REPO + "/releases"

# file name, link text, note; in the order shown
FILES = [
    ("paper.html", "The paper and supplements (one page)", ""),
    ("paper-reading.html", "Reading edition (one page)",
     "for reading, never to be cited: struck passages are left out"),
    ("paper.pdf", "The paper (PDF)", ""),
    ("paper-reading.pdf", "Reading edition (PDF)",
     "for reading, never to be cited: struck passages are left out"),
    ("companion.pdf", "The companion article (PDF)", ""),
    ("tldr.pdf", "Popular summary (PDF)",
     "a popular summary written by a language model"),
]
NAMES = [f[0] for f in FILES]


def index_html(version, present, title=TITLE):
    """The index page, from a version and the names of the files that exist."""
    if not version or not str(version).strip():
        raise ValueError("site: no version; the index cannot name it")
    esc = html.escape
    items = []
    for name, text, note in FILES:
        if name in present:
            tail = " <small>(%s)</small>" % esc(note) if note else ""
            items.append('<li><a href="%s">%s</a>%s</li>' % (esc(name), esc(text), tail))
    links = "\n".join(items) if items else "<li>No file was built.</li>"
    return """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>%(title)s</title>
<style>
body { font-family: Georgia, serif; max-width: 42em; margin: 2em auto; padding: 0 1em; line-height: 1.5; color: #222; }
h1 { font-size: 1.6em; }
small { color: #555; }
</style>
</head>
<body>
<h1>%(title)s</h1>
<p><strong>%(question)s</strong></p>
<p>%(status)s Version %(version)s.</p>
<p>%(claim)s</p>
<ul>
%(links)s
</ul>
<p><a href="%(repo)s">Repository</a> &middot; <a href="%(rel)s">Releases</a></p>
</body>
</html>
""" % dict(title=esc(title), question=esc(QUESTION), status=esc(STATUS),
           version=esc(str(version).strip()), claim=esc(CLAIM), links=links,
           repo=esc(REPO), rel=esc(RELEASES))


def build(out=None):
    import compile as comp
    version = comp.front_version()
    src = os.path.join(ROOT, "build")
    out = out or os.path.join(ROOT, "site")
    if os.path.isdir(out):
        shutil.rmtree(out)
    os.makedirs(out)
    present = []
    for name in NAMES:
        path = os.path.join(src, name)
        if os.path.isfile(path):
            shutil.copyfile(path, os.path.join(out, name))
            present.append(name)
    with open(os.path.join(out, "index.html"), "w", encoding="utf-8", newline="\n") as fh:
        fh.write(index_html(version, present))
    print("site/: index.html and %s" % (", ".join(present) or "no other file"))
    return 0


def _broken_index(version, present, title=TITLE):
    """The broken variant: links every file, does not escape, accepts no version."""
    links = "".join('<li><a href="%s">%s</a></li>' % (n, t) for n, t, _ in FILES)
    return "<title>%s</title>%s (%s)" % (title, links, version)


def self_test():
    bad = 0

    def case(name, fn, broken):
        nonlocal bad
        ok = fn(index_html)
        caught = not fn(broken)
        if not ok or not caught:
            bad += 1
        print("  %-4s %s%s" % ("ok" if ok and caught else "FAIL", name,
                               "" if caught else " (the broken variant passed)"))

    def raises(f):
        try:
            f("", ["paper.html"])
        except ValueError:
            return True
        return False

    case("a missing version is an error", raises, _broken_index)
    case("a file not present is not linked",
         lambda f: 'href="paper.pdf"' not in f("1.0", ["paper.html"])
         and 'href="paper.html"' in f("1.0", ["paper.html"]), _broken_index)
    case("the title is HTML-escaped",
         lambda f: "<b>" not in f("1.0", [], title="<b>x</b>")
         and "&lt;b&gt;" in f("1.0", [], title="<b>x</b>"), _broken_index)
    case("the version is named",
         lambda f: "Version 5.200" in f("5.200", []), _broken_index)
    case("the summary is marked as written by a language model",
         lambda f: "language model" in f("1", ["tldr.pdf"]), _broken_index)
    print("self-test %s" % ("FAILED" if bad else "passed"))
    return 1 if bad else 0


if __name__ == "__main__":
    if "--self-test" in sys.argv:
        sys.exit(self_test())
    sys.exit(build())
