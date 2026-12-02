#!/usr/bin/env python3
"""Print the built documents to PDF with a browser that is already installed.

    python tools/pdf.py           the PDFs below
    python tools/pdf.py --only=paper-main,companion      some of them
    python tools/pdf.py --find    name the browser that would be used, and stop
    python build.py --pdf         build, then print

Nothing is installed for this. A Chromium-based browser (Edge, Chrome, Brave,
Chromium) run without a window prints a page to PDF, and one of them is on
most machines. Set LIFE_BROWSER to the path of one to choose it, and
LIFE_BROWSER_ARGS to further arguments for it, separated by spaces: a hosted
runner's browser aborts in its sandbox and wants --no-sandbox, which is asked
for there and nowhere else.

What is printed: paper.pdf (everything, as build/paper.html), paper-reading.pdf (the reading
edition), the same text in three parts (paper-main, paper-supplements, paper-history) and
companion.pdf.

The PDFs are neither tracked nor checked. A PDF carries the moment it was
made, so two runs never give the same bytes; what tools/check.py compares
with the sources is build/paper.html, of which paper.pdf is a print. Print
after `python build.py`, not instead of it.
"""

import os
import pathlib
import re
import shutil
import subprocess
import sys
import tempfile

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import assemble
import atoms

ROOT = atoms.ROOT
BUILD = os.path.join(ROOT, "build")
EXTRA = os.environ.get("LIFE_BROWSER_ARGS", "").split()


def candidates():
    """Where a Chromium-based browser usually is, most common first."""
    if os.name == "nt":
        roots = [os.environ.get(k) for k in ("ProgramFiles(x86)", "ProgramFiles", "LOCALAPPDATA")]
        tails = [("Microsoft", "Edge", "Application", "msedge.exe"),
                 ("Google", "Chrome", "Application", "chrome.exe"),
                 ("BraveSoftware", "Brave-Browser", "Application", "brave.exe"),
                 ("Chromium", "Application", "chrome.exe")]
        return [os.path.join(root, *tail) for tail in tails for root in roots if root]
    found = ["/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
             "/Applications/Microsoft Edge.app/Contents/MacOS/Microsoft Edge",
             "/Applications/Chromium.app/Contents/MacOS/Chromium"]
    for name in ("chromium", "chromium-browser", "google-chrome", "google-chrome-stable",
                 "microsoft-edge", "brave-browser"):
        path = shutil.which(name)
        if path:
            found.append(path)
    return found


def browser():
    chosen = os.environ.get("LIFE_BROWSER")
    if chosen:
        if not os.path.isfile(chosen):
            raise SystemExit("LIFE_BROWSER names a file that does not exist: %s" % chosen)
        return chosen
    looked = candidates()
    for path in looked:
        if os.path.isfile(path):
            return path
    raise SystemExit("No Chromium-based browser found, so no PDF can be printed. Looked in:\n  "
                     + "\n  ".join(looked)
                     + "\nSet LIFE_BROWSER to the path of Edge, Chrome, Brave or Chromium.")


def pages(pdf_bytes):
    """Page objects in a PDF as this kind of browser writes it; 0 if they cannot be seen."""
    return len(re.findall(rb"/Type\s*/Page(?![a-zA-Z])", pdf_bytes))


# Laid out by the browser at the width of the printable area: every table,
# image or block of code that reaches past the right edge of the text, or holds
# more than it shows. On paper such an element is cut off without a word. The
# first PDF this tool printed lost most of the register table that way.
PROBE = """
<script>
window.addEventListener('load', function () {
  var edge = document.body.getBoundingClientRect().right + 1;
  var bad = [];
  document.querySelectorAll('table, img, svg, pre').forEach(function (el) {
    var r = el.getBoundingClientRect();
    var over = Math.max(r.right - edge, el.scrollWidth - el.clientWidth);
    if (over > 1) {
      var h = el.previousElementSibling;
      while (h && !/^H[1-4]$/.test(h.tagName)) h = h.previousElementSibling;
      bad.push(el.tagName.toLowerCase() + ' wider than the page by ' + Math.round(over) +
               ' px, after the heading: ' + (h ? h.textContent.slice(0, 70) : '(none)'));
    }
  });
  var out = document.createElement('pre');
  out.id = 'probe';
  out.textContent = 'PROBE ' + document.querySelectorAll('table').length + '\\n' +
      bad.join('\\n') + '\\nPROBE-END';
  document.body.appendChild(out);
});
</script>
"""
PAPER_WIDTH = 672  # px: A4 is 793.7 px at 96 px per inch, less two margins of 16 mm


def cut_off(exe, html_path):
    """(tables seen, [elements that would be cut off on paper]) for one built page.

    The print rules are applied to a copy of the page by replacing their
    `@media print` wrapper, because a headless browser lays a page out for the
    screen. The copy sits beside the page, whose figures it refers to.
    """
    html = atoms.read_text(html_path)
    if "@media print {" not in html:
        raise SystemExit("%s carries no print rules; tools/assemble.py writes them"
                         % os.path.relpath(html_path, ROOT))
    copy = os.path.join(os.path.dirname(html_path), "layout.print.html")
    atoms.write_text(copy, html.replace("@media print {", "@media all {")
                               .replace("</body>", PROBE + "</body>"))
    try:
        with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as profile:
            r = subprocess.run([exe, "--headless", "--disable-gpu", "--no-first-run"] + EXTRA + [
                                "--user-data-dir=" + profile,
                                "--window-size=%d,1200" % PAPER_WIDTH,
                                "--virtual-time-budget=8000", "--dump-dom",
                                pathlib.Path(copy).resolve().as_uri()],
                               capture_output=True, timeout=600)
    finally:
        os.remove(copy)
    # the browser writes the page back with this platform's line endings
    found = re.search(r'<pre id="probe">PROBE (\d+)\r?\n(.*?)PROBE-END</pre>',
                      r.stdout.decode("utf-8", "replace"), re.S)
    if not found:
        raise SystemExit("%s: the browser returned no layout (exit code %d), so nothing "
                         "says whether the PDF would be cut off"
                         % (os.path.relpath(html_path, ROOT), r.returncode))
    return int(found.group(1)), [l.strip() for l in found.group(2).splitlines() if l.strip()]


def print_page(exe, html_path, pdf_path):
    """Print one HTML file to one PDF and return (bytes, pages). Raises SystemExit on failure."""
    if os.path.exists(pdf_path):
        os.remove(pdf_path)  # so that an old file is never taken for this run's
    url = pathlib.Path(html_path).resolve().as_uri()
    # A profile of its own: without one the browser hands the job to a window
    # the user already has open, and prints nothing.
    with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as profile:
        args = [exe, "--headless", "--disable-gpu", "--no-first-run"] + EXTRA + [
                "--no-default-browser-check", "--disable-extensions",
                "--user-data-dir=" + profile,
                # no header or footer of the browser's own: the page numbers and
                # the running title come from the page's print rules
                "--no-pdf-header-footer", "--print-to-pdf-no-header",
                # bookmarks from the headings, in browsers that can
                "--generate-pdf-document-outline",
                "--print-to-pdf=" + os.path.abspath(pdf_path), url]
        try:
            r = subprocess.run(args, capture_output=True, timeout=900)
        except subprocess.TimeoutExpired:
            raise SystemExit("%s: the browser did not finish printing within 15 minutes"
                             % os.path.relpath(pdf_path, ROOT))
    if not os.path.isfile(pdf_path):
        tail = r.stderr.decode("utf-8", "replace").strip().splitlines()[-3:]
        raise SystemExit("%s: the browser wrote no file (exit code %d)\n  %s"
                         % (os.path.relpath(pdf_path, ROOT), r.returncode, "\n  ".join(tail)))
    with open(pdf_path, "rb") as fh:
        data = fh.read()
    if not data.startswith(b"%PDF"):
        raise SystemExit("%s: what the browser wrote is not a PDF" % os.path.relpath(pdf_path, ROOT))
    return len(data), pages(data)


def jobs():
    """What is printed: (file name, title, the page to print or the documents to make one from).

    The whole and the reading edition are printed from the pages the build checks. The three
    parts are made here from the same assembled text, so that the main text is a book of its
    own and the revision history, which is most of the supplements, can be left unprinted.
    """
    def text(name):
        return atoms.read_text(os.path.join(BUILD, name))

    refs = text("references.md")
    sups_main, history = assemble.split_supplement(text("supplements.md"), "H")
    title = "Recurrent Abiogenesis on Earth"
    return [
        ("paper", title, os.path.join(BUILD, "paper.html")),
        ("paper-reading", title + ": reading edition", os.path.join(BUILD, "paper-reading.html")),
        ("paper-main", title + ": main text", [text("paper.md"), "\n---\n", refs]),
        ("paper-supplements", title + ": supplements", [sups_main]),
        ("paper-history", title + ": revision history", [history]),
        ("companion", text("companion.md").split("\n", 1)[0].lstrip("# ").strip() or "Companion",
         [text("companion.md")]),
    ]


def main():
    exe = browser()
    if "--find" in sys.argv:
        print(exe)
        return 0
    only = None
    for arg in sys.argv[1:]:
        if arg.startswith("--only="):
            only = set(arg[len("--only="):].split(","))
    for needed in ("paper.html", "paper-reading.html", "paper.md", "supplements.md",
                   "references.md", "companion.md"):
        if not os.path.isfile(os.path.join(BUILD, needed)):
            raise SystemExit("build/%s is missing. Run `python build.py` first." % needed)
    print("Printing with %s" % exe)

    def one(html_path, name):
        tables, cut = cut_off(exe, html_path)
        if cut:
            stale = os.path.join(BUILD, name + ".pdf")
            if os.path.exists(stale):
                os.remove(stale)  # an older print must not pass for this build's
            raise SystemExit("build/%s.pdf not printed: %d of the page's elements would be cut "
                             "off at the edge of the paper.\n  %s"
                             % (name, len(cut), "\n  ".join(cut)))
        size, n = print_page(exe, html_path, os.path.join(BUILD, name + ".pdf"))
        print("build/%-20s %8d bytes, %s pages; %d tables, none wider than the page"
              % (name + ".pdf", size, n or "an unknown number of", tables))

    for name, title, source in jobs():
        if only and name not in only:
            continue
        if isinstance(source, str):
            one(source, name)
            continue
        page = os.path.join(BUILD, name + ".print.html")
        atoms.write_text(page, assemble.to_html(title, *source))
        try:
            one(page, name)
        finally:
            os.remove(page)
    return 0


if __name__ == "__main__":
    sys.exit(main())
