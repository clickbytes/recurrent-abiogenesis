"""Tests of tools/grader.py (version 5.67): the sheet for a second reader of the register.

What must hold, and a case for each that is run on a broken copy and required to fail there:
  * the sheet names every record once;
  * the sheet is blind: no record's level, novelty or statement mark reaches it. This is tested with sentinel values placed in those
    fields, so that it holds whatever the data are, and not with the data as they stand today;
  * the key does carry the level;
  * the definitions read from the manuscript are four levels, four meanings of new without the sentence that follows them, and at
    least eight signatures.
Run after touching tools/grader.py.   python tools/test_grader.py
"""
import copy
import os
import re
import subprocess
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import atoms  # noqa: E402
import grader  # noqa: E402

SENTINELS = ("ZZLEVEL9", "ZZNOV9", "ZZSTAT9")


def sentinel_records():
    out = []
    for path, fm, body in atoms.load("register"):
        fm = copy.deepcopy(fm)
        fm["level"], fm["novelty"], fm["statement"] = SENTINELS
        out.append((path, fm, body.replace("## Level", "## Level\n\nZZLEVEL9\n\n## Held back", 1)))
    return out


def leaks(text):
    return [s for s in SENTINELS if s in text]


def main():
    bad = 0

    def case(name, ok, detail=""):
        nonlocal bad
        print("  %-7s %s %s" % ("passed" if ok else "FAILED", name, detail))
        bad += 0 if ok else 1

    real = atoms.load("register")
    text = grader.sheet()
    case("the sheet names every record once",
         all(text.count("\n## %s: " % fm["id"]) == 1 for _, fm, _ in real) and text.count("\n## ") >= len(real))

    case("the sheet is blind to level, novelty and statement mark", not leaks(grader.sheet(sentinel_records())))
    # the same assertion on a copy that leaks must fail, or the assertion shows nothing
    leaking = grader.sheet(sentinel_records()) + "\n".join(fm["level"] for _, fm, _ in sentinel_records())
    case("the blindness test is seen to fail on a leaking copy", bool(leaks(leaking)))

    k = grader.key(sentinel_records())
    case("the key carries the level and novelty", "ZZLEVEL9" in k and "ZZNOV9" in k)
    case("the key is not the sheet", not leaks(grader.sheet(sentinel_records())) and leaks(k) == ["ZZLEVEL9", "ZZNOV9"])

    levels, meanings, sigs = grader.levels(), grader.meanings(), grader.signatures()
    case("four levels are read from Section 1.4", len(levels) == 4 and [n for n, _, _ in levels] == ["1", "2", "3", "4"])
    case("four meanings of new, without the sentence after them", len(meanings) == 4 and all("Conflating" not in s for _, s in meanings))
    case("at least eight signatures are read from Supplement D.1", len(sigs) >= 8)

    cases = grader.steps_cases()
    steps = grader.steps_sheet(cases)
    step_key = grader.steps_key(cases)
    from assemble import assemble
    article, _, _ = assemble(os.path.join("manuscript", "companion"))
    current_table = article.split("### 2.2 The table", 1)[1].split("### 2.3 What it says", 1)[0]
    article_names = [row[0] for row in grader._table_rows(current_table[current_table.index("| Candidate") :].strip(), 7)]
    case("the steps worksheet follows the 16 article cases in order",
         re.findall(r"^## \d{2}\. (.+)$", steps, re.M) == article_names and len(article_names) == 16)
    case("each case has primary sources and all four empty answer fields",
         steps.count("\nSources: ") == 16 and
         all(steps.count("\n- " + field) == 16 for field in
             ("Observation unit:", "Stage assessment", "Justification and source location:",
              "Missing measurement for the next step:")) and steps.count("____________________") == 64)
    marked_cases = [(name, sources, *SENTINELS, "ZZEVIDENCE", "ZZMISSING") for name, sources, *_ in cases]
    case("steps worksheet is blind to unit, stage and entry rule",
         steps == grader.steps_sheet(marked_cases) and not leaks(grader.steps_sheet(marked_cases)))
    case("steps key contains the marked grades", leaks(grader.steps_key(marked_cases)) == list(SENTINELS))
    case("saved reviewer package and separate key match their generators",
         all(atoms.read_text(os.path.join(grader.ROOT, path)) == expected for path, expected in
             ((grader.WORKSHEET_PATH, steps), (grader.STEPS_KEY_PATH, step_key))))

    def cli(*args):
        return subprocess.check_output(
            [sys.executable, os.path.join(grader.ROOT, "life.py"), "grader", *args],
            encoding="utf-8")

    case("legacy grader CLI still prints its original sheet and key",
         cli() == text and cli("--key") == grader.key())
    case("steps CLI prints only the selected steps output",
         cli("--steps") == steps and cli("--steps", "--key") == step_key)

    print("\n%d case(s) failed." % bad if bad else "\nAll cases passed.")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
