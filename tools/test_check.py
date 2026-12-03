#!/usr/bin/env python3
"""Negative tests for every check in tools/check.py.

CLAUDE.md: "A check that has not been seen to fail is not a check. When adding
one, break an input on purpose, watch it fail with a message that names the
file and the cause, then restore."

The checks existed and none of them had ever been watched failing in a way
anyone could repeat. This file does it for each: it edits one real file in the
repository, runs the validator as a subprocess, asserts that the expected check
failed and that the message names the file, and then restores the file from the
copy it holds in memory. Every mutation is undone in a finally block, and the
run ends by asserting the validator is green again, so a crash mid-run cannot
leave the repository in a state that looks like a real defect.

    python tools/test_check.py

The build check is exercised last, because it is the only one that rewrites
build/ as a side effect; the run finishes by rebuilding so the tree is clean.
"""

import os
import re
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
PY = sys.executable


# Read and write bytes, not text. These tests edit real files in the
# repository and restore them, so the restoration has to be byte-exact: going
# through text mode would rewrite the line endings of any file that happens to
# use CRLF, which would show up as a spurious change in the next commit.
def read(rel):
    with open(os.path.join(ROOT, rel), "rb") as fh:
        return fh.read()


def write(rel, data):
    with open(os.path.join(ROOT, rel), "wb") as fh:
        fh.write(data)


def validator(sources_only=True):
    """Run the validator and return (exit code, combined output)."""
    cmd = [PY, "-I", "-X", "utf8", os.path.join("tools", "check.py")]
    if sources_only:
        cmd.append("--sources-only")
    p = subprocess.run(cmd, cwd=ROOT, capture_output=True, encoding="utf-8")
    return p.returncode, (p.stdout or "") + (p.stderr or "")


# Each case: a name, the file to break, a (find, replace) edit, the check that
# must fail, and a fragment the message must contain. The fragment is checked
# as well as the check name, because a check that fires with a message naming
# no file is no better than a crash.
CASES = [
    dict(check="questions", rel="research/functional-memory/questions/FM-Q03.md",
         find="needs: [data]", repl="needs: []", says="FM-Q03.md has an empty needs"),
    dict(check="questions", rel="research/functional-memory/questions/FM-Q03.md",
         find="needs: [data]", repl="needs: [datum]", says="FM-Q03.md needs 'datum'"),
    dict(check="questions", rel="research/functional-memory/questions/FM-Q03.md",
         find="id: FM-Q03", repl="id: FM-Q02", says="FM-Q03.md requires a matching"),
    dict(check="questions", rel="research/functional-memory/QUESTIONS.md",
         find="| FM-Q01 |", repl="| FM-Q999 |", says="declares FM-Q999 without"),
    dict(check="frontmatter",
         rel="claims/clue-01.01.md",
         find="certainty: A\n", repl="",
         says="clue-01.01.md"),
    # A clue in no conjecture must say why, and one that is in a conjecture must not still say
    # it is in none (version 5.65). Both cases depend on a fact about the data, that 1.3 is in no
    # conjecture and 1.1 is in W12, so they stop testing if those move; the second names its
    # own premise in `says`, and the first fails by removing a field and not by relying on it.
    dict(check="orphans",
         rel="claims/clue-01.03.md",
         find='no_conjecture_because: "', repl='note_only: "',
         says="clue-01.03.md is in no conjecture and gives no no_conjecture_because"),
    dict(check="orphans",
         rel="claims/clue-01.01.md",
         find="certainty: A\n", repl='certainty: A\nno_conjecture_because: "a reason that is now false"\n',
         says="clue-01.01.md says no conjecture rests on it"),
    dict(check="grades",
         rel="claims/clue-01.01.md",
         find="discriminates: 0", repl="discriminates: 2",
         # the grades message reports the two distributions rather than naming
         # the atom that moved; EXPECT.json is the file it points the reader to
         says="EXPECT.json"),
    dict(check="counts",
         rel="manuscript/EXPECT.json",
         find='"total": 21,', repl='"total": 20,',
         says="21"),
    # The index of objects is bound to the prose that quotes it.
    dict(check="counts", rel="entities/ENT-033.md",
         find="role: candidate", repl="role: control",
         says="candidates_beyond_formation"),
    dict(check="prose",
         rel="manuscript/17-register-of-what-ifs.md",
         find="Twenty-five conjectures follow from the hypothesis",
         repl="Some conjectures follow from the hypothesis",
         says="Twenty-five conjectures"),
    # The same sentence corrected as corrections are made here, struck and left standing: the
    # phrase is still in the file and is no longer what the paper says.
    dict(check="prose",
         rel="manuscript/17-register-of-what-ifs.md",
         find="Twenty-five conjectures follow from the hypothesis",
         repl="~~Twenty-five conjectures follow from the hypothesis~~ Some conjectures follow from the hypothesis",
         says="only struck through"),
    dict(check="refs",
         rel="decisions/D-0017.md",
         find="status: accepted", repl="status: accepted\nsupersedes: [D-9999]",
         says="D-9999"),
    dict(check="refs",
         rel="references.bib",
         find="readinglevel = {secondary}", repl="readinglevel = {second-hand}",
         says="reading level"),
    dict(check="refs",
         rel="references.bib",
         find="  sameas       = {obeliskhotspring2026},\n", repl="",
         says="one title"),
    dict(check="cites",
         rel="claims/clue-01.01.md",
         find="cites: [menez2018]", repl="cites: [nosuchkey2099]",
         says="nosuchkey2099"),
    # A duplicate bibliography key passed every check in v4.7 until it was
    # found by an entry count that came out one short.
    dict(check="cites",
         rel="references.bib",
         find="@article{tutolo2024,", repl="@article{haas2024,",
         says="entries under the key"),
    dict(check="decisions",
         rel="decisions/D-0009.md",
         find="status: superseded", repl="status: accepted",
         says="D-0008"),
    dict(check="questions",
         rel="questions/Q-004.md",
         find="status: open", repl="status: closed",
         says="Q-004.md"),
    # The levels cases have broken twice, both times because the edit depended
    # on the shape of the lines around it: once when v3.9 left the paper with
    # no record at level 4, and again when v4.3 inserted a field between the
    # two lines being matched. Every case below changes ONE token and depends
    # on nothing else in the file. M2 is a record with no source, so raising
    # its level is enough to fire the rule.
    dict(check="questions",
         rel="questions/Q-004.md",
         find="needs: [laboratory]", repl="needs: [bench]",
         says="not one of"),
    # Version 5.133.1: the status stands twice in a question, in the field and on a line of the text.
    dict(check="questions",
         rel="questions/Q-004.md",
         find="**Status:** open", repl="**Status:** proposed",
         says="in its status line"),
    dict(check="questions",
         rel="questions/Q-004.md",
         find="needs: [laboratory]", repl="needs: []",
         says="empty needs field"),
    # A record at level 4 must name a source, so this case needs a record that
    # names none. It used M2 until M2 gained sources in version 5.6.2 and the
    # case stopped testing: the third time a case here depended on a fact about
    # the data rather than on the rule. It then used R4, which had no source
    # because none was found, and R3 beside it; both gained one in version 5.203
    # and four cases stopped testing, the fourth time. These cases now make the
    # record they need, by the form of a record and not by what one holds: the
    # edit takes the level and the sources out of whatever is there.
    dict(check="levels",
         rel="register/R4.md", regex=True,
         find=r"^level: .*\n((?:.*\n)*?)cites: .*\n",
         repl=r'level: 4\n\1uncited_because: "made for this case"\n',
         says="R4.md claims evidentiary level 4"),
    dict(check="levels",
         rel="register/R3.md", regex=True,
         find=r"^cites: .*\n", repl="",
         says="R3.md cites no source and gives no uncited_because"),
    dict(check="levels",
         rel="register/M2.md",
         find="level: 3", repl="level: four",
         says="not one of"),
    dict(check="levels",
         rel="register/M2.md",
         find="novelty: undetermined", repl="novelty: strong",
         says="strong sense"),
    dict(check="levels",
         rel="register/M2.md",
         find="novelty: undetermined", repl="novelty: brand-new",
         says="brand-new"),
    # Two cases for the text check, one per defect it exists for. Both defects
    # reached a tagged version in v3.6 and stayed for three.
    dict(check="text",
         rel="questions/Q-004.md",
         find="# Q-004", repl="# Q-004 %s",
         says="Q-004.md"),
    dict(check="text",
         rel="manuscript/supplements/F-variants-of-the-hypothesis-and-the-one-this-pape.md",
         find="| --- | --- | --- |\n| V1 |",
         repl="| --- | --- | --- |\n\nA paragraph that does not belong here.\n\n| V1 |",
         says="F-variants"),
    dict(check="counts",
         rel="manuscript/EXPECT.json",
         find='"at_level_4": 0', repl='"at_level_4": 1',
         says="at_level_4"),
    # The companion is assembled from the same records, so a defect in its
    # prose must fail the build too. Added with the companion in v4.4.
    dict(check="text",
         rel="manuscript/companion/01-the-question-in-steps.md",
         find="## 1. The question, in steps", repl="## 1. The question, in steps %d",
         says="01-the-question-in-steps.md"),
    # The merged method directories, under the validator from v5.1.1. One
    # case per rule: a local link that leads nowhere, and a reference to a
    # record the main register does not hold.
    # One meaning per identifier (D-0027): a second record under an existing
    # identifier, and a record taking a retired one.
    dict(check="identifiers", rel="questions/Q-002.md",
         find="id: Q-002", repl="id: Q-001",
         says="both carry the identifier Q-001"),
    dict(check="identifiers", rel="decisions/D-0027.md",
         find="id: D-0027", repl="id: D-0025",
         says="D-0025, which is retired"),
    # The index of objects (D-0028): an alias claimed twice, a register id that
    # does not exist, a stage other than unassessed, and a register record
    # left out of the index.
    dict(check="entities", rel="entities/ENT-002.md",
         find="aliases: [register:G1, atlas:08]", repl="aliases: [register:G1, atlas:04]",
         says="atlas:04"),
    dict(check="entities", rel="entities/ENT-001.md",
         find="aliases: [register:C1]", repl="aliases: [register:C1, register:Z9]",
         says="register:Z9"),
    dict(check="entities", rel="entities/ENT-001.md",
         find="stage: unassessed", repl="stage: alive",
         says="ENT-001.md has stage 'alive'"),
    # A stage in the fields with no basis in the text (D-0030, point 3).
    dict(check="entities", rel="entities/ENT-001.md",
         find="stage: unassessed", repl="stage: lineage",
         says="gives no matching basis"),
    dict(check="entities", rel="entities/ENT-019.md",
         find="aliases: [register:R4]", repl="aliases: [fm:Z99]",
         says="register record R4 has no entry"),
    dict(check="research",
         rel="research/functional-memory/README.md",
         find="](QUESTIONS.md)", repl="](NO-SUCH-FILE.md)",
         says="NO-SUCH-FILE.md"),
    dict(check="research",
         rel="research/functional-memory/README.md",
         find="# Functional memory before template replication",
         repl="# Functional memory before template replication (see Q-999)",
         says="Q-999"),
    dict(check="paths",
         rel="manuscript/27-the-track-measuring-acquisition-of-competence.md",
         find="`analysis/exposure.py`", repl="`analysis/does-not-exist.py`",
         says="does-not-exist.py"),
    dict(check="paths", sources_only=False,
         rel="analysis/README.md",
         find="](exposure.py)", repl="](missing-calculation.py)",
         says="analysis/README.md links to missing-calculation.py"),
    dict(check="paths", sources_only=False,
         rel="analysis/README.md",
         find="](exposure.py)", repl="](README.md)",
         says="analysis/README.md has no link to analysis/exposure.py"),
    dict(check="paths", sources_only=False,
         rel="CLAUDE.md",
         find="](analysis/README.md)", repl="](README.md)",
         says="CLAUDE.md has no link to analysis/README.md"),
    # D-0032: every clue says how its statement stands against what was read of its
    # source. Each break is made on the name of the field or of the section and not
    # on a value, so that it keeps testing when a clue is compared again.
    dict(check="frontmatter", rel="claims/clue-01.01.md",
         find="\nstatement: ", repl="\nstatemen: ",
         says="clue-01.01.md (clue) lacks statement"),
    dict(check="statement", rel="claims/clue-01.01.md",
         find="\nstatement: ", repl="\nstatement: surely ",
         says="clue-01.01.md has statement 'surely"),
    dict(check="statement", rel="claims/clue-01.01.md",
         find="## Against the source", repl="## Against a source",
         says="clue-01.01.md says nothing under"),
    # clue 9.2 cites nothing by its nature: its source is this paper's own reasoning
    dict(check="statement", rel="claims/clue-09.02.md",
         find="\nstatement: ", repl="\nstatement: found\nwas: ",
         says="clue-09.02.md gives its statement as 'found' and cites no source"),
    dict(check="statement", rel="manuscript/EXPECT.json",
         find='"statement": {', repl='"statement_was": {',
         says="EXPECT.json has no statement block"),
    # Version 5.33: the same rule for the 21 records of the register.
    dict(check="frontmatter", rel="register/C1.md",
         find="\nstatement: ", repl="\nstatemen: ",
         says="C1.md (record) lacks statement"),
    dict(check="statement", rel="register/C1.md",
         find="\nstatement: ", repl="\nstatement: surely ",
         says="C1.md has statement 'surely"),
    dict(check="statement", rel="register/C1.md",
         find="## Against the source", repl="## Against a source",
         says="C1.md says nothing under"),
    # A record that cites nothing can only hold `not compared`. R3 cited nothing until
    # version 5.203; the case now takes its source away and marks it found.
    dict(check="statement", rel="register/R3.md", regex=True,
         find=r"^cites: .*\n((?:.*\n)*?)statement: .*\n",
         repl=r'uncited_because: "made for this case"\n\1statement: found\n',
         says="R3.md gives its level and its signatures as 'found' and cites no source"),
    # The count of the records in EXPECT.json, whatever it stands at: the case once
    # looked for the number itself and stopped testing when the number moved.
    dict(check="statement", rel="manuscript/EXPECT.json", regex=True,
         find=r'("record": \{\s*"found": )\d+', repl=r"\g<1>9999",
         says="for the records, EXPECT.json says"),
    # Version 5.34: the same rule for the 52 entries of the index of objects. An entry known
    # only from a register record can only be `not compared`, and an entry placed on a step
    # cannot be.
    dict(check="frontmatter", rel="entities/ENT-001.md",
         find="\nstatement: ", repl="\nstatemen: ",
         says="ENT-001.md (entity) lacks statement"),
    dict(check="statement", rel="entities/ENT-001.md",
         find="\nstatement: ", repl="\nstatement: surely ",
         says="ENT-001.md has statement 'surely"),
    dict(check="statement", rel="entities/ENT-022.md",
         find="## Against the source", repl="## Against a source",
         says="ENT-022.md says nothing under"),
    dict(check="statement", rel="entities/ENT-001.md",
         find="\nstatement: ", repl="\nstatement: found\nwas: ",
         says="ENT-001.md gives its placement on the axis of D-0030 as 'found' and names neither the atlas nor the track"),
    dict(check="statement", rel="entities/ENT-022.md",
         find="\nstatement: ", repl="\nstatement: not compared\nwas: ",
         says="ENT-022.md is placed on a step and was compared with nothing"),
    dict(check="statement", rel="manuscript/EXPECT.json",
         find='"not compared": 18', repl='"not compared": 19',
         says="for the entries, EXPECT.json says"),
    # Version 5.43: the bibliography is compared with what Europe PMC said of each DOI on 1 December 2026,
    # and not tested once by a script, as in version 5.27. Each break is made on a real entry.
    dict(check="bibliography", rel="references.bib",
         find='@article{abrahao2018,\n  author       = {Abrahao, J. et al},\n  title        = {Tailed giant Tupanvirus possesses the most complete translational apparatus of the known virosphere},\n  year         = {2018},', repl='@article{abrahao2018,\n  author       = {Abrahao, J. et al},\n  title        = {Tailed giant Tupanvirus possesses the most complete translational apparatus of the known virosphere},\n  year         = {1901},',
         says='abrahao2018 gives the year 1901 and Europe PMC gives'),
    dict(check="bibliography", rel="references.bib",
         find='@article{abrahao2018,\n  author       = {Abrahao, J. et al},\n  title        = {Tailed giant Tupanvirus possesses the most complete translational apparatus of the known virosphere},', repl='@article{abrahao2018,\n  author       = {Abrahao, J. et al},\n  title        = {A title of another publication altogether},',
         says="the title of abrahao2018 shares too few words with Europe PMC's title"),
    dict(check="bibliography", rel="references.bib",
         find='@article{abrahao2018,\n  author       = {Abrahao, J. et al},\n  title        = {Tailed giant Tupanvirus possesses the most complete translational apparatus of the known virosphere},\n  year         = {2018},\n  note         = {Abrahao, J. et al. (2018). Tailed giant Tupanvirus possesses the most complete translational apparatus of the known virosphere. Nat. Commun. 9, 749.},\n  readinglevel = {full text},\n  doi          = {10.1038/s41467-018-03168-1},', repl='@article{abrahao2018,\n  author       = {Abrahao, J. et al},\n  title        = {Tailed giant Tupanvirus possesses the most complete translational apparatus of the known virosphere},\n  year         = {2018},\n  note         = {Abrahao, J. et al. (2018). Tailed giant Tupanvirus possesses the most complete translational apparatus of the known virosphere. Nat. Commun. 9, 749.},\n  readinglevel = {full text},\n  doi          = {10.1128/jvi.00593-16},',
         says='carry one DOI'),
    # Version 5.43: the level of a register record is written twice and the two may not differ. R2 carried
    # 3 in its field and 2-3 in its section until version 5.21.
    dict(check="levels", rel="register/R2.md",
         find="level: 2-3", repl="level: 3",
         says="R2.md gives level '3' in its field and its Level section begins '2-3'"),
    # Version 5.36: the questions may not wait on each other in a cycle. Q-017 stood in one with
    # Q-001 until this version; the case puts the edge back.
    dict(check="questions", rel="questions/Q-017.md",
         find="blocks: [Q-001]\nblocked_by: []", repl="blocks: [Q-001]\nblocked_by: [Q-001]",
         says="wait on each other in a cycle"),
    # Version 5.35: the numbers in the paper's own sentences. Each break is on a field name or a
    # value that is unique to one number, so that it keeps testing when another is added.
    dict(check="numbers", rel="manuscript/NUMBERS.json",
         find='"text": "138 pM in summer and 57 pM in winter"',
         repl='"text": "138 pM in summer and 58 pM in winter"',
         says="N-01 gives text that is not in section 25.2"),
    dict(check="numbers", rel="manuscript/NUMBERS.json",
         find='"state": "found in part"', repl='"state": "surely"',
         says="N-01 has state 'surely'"),
    dict(check="numbers", rel="manuscript/NUMBERS.json",
         find='"origin": "audit-derived"', repl='"origin": "guess"',
         says="N-01 has origin 'guess'"),
    dict(check="numbers", rel="manuscript/NUMBERS.json",
         find='"origin": "audit-derived",', repl='"origin_": "audit-derived",',
         says="N-01 lacks origin"),
    dict(check="numbers", rel="manuscript/NUMBERS.json",
         find='"section": "9.1"', repl='"section": "9.9"',
         says="N-15 names section 9.9"),
    dict(check="numbers", rel="manuscript/NUMBERS.json",
         find='"sources/abstracts/assessment-2026-12-01.json"',
         repl='"sources/abstracts/assessment-2026-12-02.json"',
         says="N-18 compares with sources/abstracts/assessment-2026-12-02.json, which does not exist"),
    dict(check="numbers", rel="manuscript/EXPECT.json",
         find='"sections": ["25.2", "3.5", "9.1"]', repl='"sections": ["25.2", "3.5"]',
         says="the numbers cover sections"),
    # The list of ways a result can be inexact (D-0036). Each case breaks a value that one entry alone holds.
    dict(check="precision", rel="manuscript/PRECISION.json",
         find='"title": "One event",\n    "stage": "analysis"',
         repl='"title": "One event",\n    "stage": "somewhere"',
         says="one-event has stage 'somewhere'"),
    dict(check="precision", rel="manuscript/PRECISION.json",
         find='"phrase": "N1 failed: two of four."', repl='"phrase": "N1 failed: three of four."',
         says="the-method-missed-what-is-known quotes words that are not in questions/Q-038.md"),
    dict(check="precision", rel="questions/Q-038.md",
         find="N1 failed: two of four.", repl="N1 failed: 2 of 4.",
         says="the-method-missed-what-is-known quotes words that are not in questions/Q-038.md"),
    dict(check="precision", rel="manuscript/PRECISION.json",
         find='"file": "questions/Q-008.md"', repl='"file": "questions/Q-908.md"',
         says="the-past-cannot-be-rerun names questions/Q-908.md, which does not exist"),
    dict(check="precision", rel="manuscript/PRECISION.json",
         find='"file": "questions/Q-005.md"', repl='"file": "OPEN_QUESTIONS.md"',
         says="kinds-no-method-could-see quotes OPEN_QUESTIONS.md, which is not a source"),
    dict(check="precision", rel="manuscript/PRECISION.json",
         find='"how": "",\n    "would_check": "Blank samples carried through collection',
         repl='"how": "By hope.",\n    "would_check": "Blank samples carried through collection',
         says="contamination-at-collection says it was never looked for and then says how it was"),
    dict(check="precision", rel="manuscript/PRECISION.json",
         find='"key": "not-reviewed",\n    "title": "Not reviewed",',
         repl='"key": "not-reviewed",\n    "titel": "Not reviewed",',
         says="not-reviewed lacks title"),
    dict(check="precision", rel="manuscript/PRECISION.json",
         find='"key": "one-event"', repl='"key": "not-reviewed"',
         says="not-reviewed is used twice"),
    dict(check="precision", rel="manuscript/PRECISION.json",
         find='"needs": [\n      "author",\n      "person"\n    ]',
         repl='"needs": [\n      "author",\n      "nobody"\n    ]',
         says="not-reviewed has needs"),
    dict(check="statement", rel="manuscript/EXPECT.json",
         find='"not compared": ', repl='"not compared": 1',
         says="by state the atoms give"),
    # D-0032's neighbour, version 5.32: a heading no renderer reads stays in its record and reaches
    # no output. Each case renames a heading, and the check must name the file and the heading.
    # None is built on a question heading: those are rendered whole by design (atoms.SECTIONS).
    dict(check="sections", rel="claims/clue-01.01.md",
         find="## Grade", repl="## Grade note",
         says="clue-01.01.md carries '## Grade note'"),
    dict(check="sections", rel="register/M2.md",
         find="## Kill criterion", repl="## Kill criteria",
         says="M2.md carries '## Kill criteria'"),
    dict(check="sections", rel="conjectures/W-01.md",
         find="## Test\n", repl="## Testing\n",
         says="W-01.md carries '## Testing'"),
    dict(check="sections", rel="claims/clue-01.01.md",
         find="kind: clue", repl="kind: claim",
         says="clue-01.01.md is of kind 'claim', which atoms.SECTIONS does not describe"),
    # Outstanding work is a kind of record (version 5.201). Each break is made on the name of a field or on a value
    # every migrated task holds, and on T-0001, the last item of the old list; none depends on what that item says or on its status, which changed when the migrated tasks were reviewed (T-0321).
    dict(check="frontmatter", rel="tasks/T-0001.md",
         find="\nraised: ", repl="\nraisd: ",
         says="T-0001.md (task) lacks raised"),
    dict(check="tasks", rel="tasks/T-0001.md",
         find="\nstatus: ", repl="\nstatus: finished\nwas: ",
         says="T-0001.md has status 'finished'"),
    dict(check="tasks", rel="tasks/T-0001.md",
         find="\nsort: ", repl="\nsort: x",
         says="T-0001.md has sort 'x"),
    dict(check="tasks", rel="tasks/T-0001.md",
         find="\nneeds: [", repl="\nneeds: [datum, ",
         says="T-0001.md needs 'datum'"),
    dict(check="tasks", rel="tasks/T-0001.md",
         find="\nneeds: [", repl="\nneeds: []\nwas: [",
         says="T-0001.md has an empty needs field"),
    dict(check="tasks", rel="tasks/T-0001.md",
         find="\nchecked: ", repl="\nchecked: maybe\nwas: ",
         says="T-0001.md has checked 'maybe'"),
    dict(check="tasks", rel="tasks/T-0001.md",
         find="\ntitle: \"", repl="\ntitle: \"" + "a title that runs on " * 7,
         says="T-0001.md has a title of"),
    dict(check="tasks", rel="tasks/T-0001.md",
         find="\nchecked: ", repl="\nchecked: yes\nquestions: [Q-999]\nwas: ",
         says="T-0001.md names question Q-999, which does not exist"),
    dict(check="tasks", rel="tasks/T-0001.md",
         find="## The item", repl="## The thing",
         says="T-0001.md has no '## The item'"),
    dict(check="identifiers", rel="tasks/T-0001.md",
         find="\nid: T-0001", repl="\nid: T-0999",
         says="carries the identifier T-0999; the file of a task is named after its identifier"),
    dict(check="text", rel="tasks/T-0001.md",
         find="# T-0001 ", repl="# T-0001 %s ",
         says="T-0001.md"),
]

# Three generated files the build check did not really compare until version
# 5.13: each is altered directly, and the check must notice.
STALE_OUTPUT_CASES = [
    dict(check="build", sources_only=False, rel="build/BRIEF.md",
         find="# Brief:", repl="# Brief (stale copy):", says="build/BRIEF.md"),
    dict(check="build", sources_only=False, rel="build/references.md",
         find="# References", repl="# References (stale copy)", says="build/references.md"),
    dict(check="build", sources_only=False, rel="figures/figure-08-register.svg",
         find="</svg>", repl="<!-- stale --></svg>", says="figure-08-register.svg"),
    dict(check="build", sources_only=False, rel="figures/figure-07-programme.svg",
         find="</svg>", repl="<!-- stale --></svg>", says="figure-07-programme.svg"),
    dict(check="build", sources_only=False, rel="build/paper-reading.md",
         find="**Reading edition.**", repl="**Reading edition (stale copy).**",
         says="build/paper-reading.md"),
    dict(check="build", sources_only=False, rel="EVIDENCE_GAPS.md",
         find="# Evidence gaps:", repl="# Evidence gaps (stale copy):", says="EVIDENCE_GAPS.md"),
    # A hand-edited README is regenerated and reported by name; a template naming a marker
    # that does not exist stops the build with the marker's name.
    dict(check="build", sources_only=False, rel="README.md",
         find="## Citing", repl="## Citing (edited by hand)", says="README.md"),
    # TODO.md is generated from tasks/ (version 5.201): a hand edit is regenerated and reported by name.
    dict(check="build", sources_only=False, rel="TODO.md",
         find="# Outstanding work", repl="# Outstanding work (edited by hand)", says="TODO.md"),
    dict(check="build", sources_only=False, rel="tools/readme-template.md",
         find="<!-- readme:read -->", repl="<!-- readme:nowhere -->",
         says="the template names the marker 'nowhere'"),
]

BUILD_CASE = dict(
    check="build",
    rel="manuscript/02-the-null-model.md",
    find="## 2. The null model",
    repl="## 2. The null model (deliberately altered by tools/test_check.py)",
    says="build",
)


def failed_checks(output):
    """The set of check names that reported a failure."""
    names = set()
    for line in output.splitlines():
        if "FAIL" in line:
            parts = line.split("FAIL", 1)[1].split()
            if parts:
                names.add(parts[0])
    return names


def broken_copy(case, original):
    """The file with the case's edit made once, or None when the edit finds nothing to change.

    An edit is a text to find and its replacement. With regex=True it is a regular expression
    over lines, so that a case can make the situation it tests out of the form of a record."""
    find, repl = case["find"].encode("utf-8"), case["repl"].encode("utf-8")
    if case.get("regex"):
        broken, n = re.subn(find, repl, original, count=1, flags=re.M)
        return broken if n and broken != original else None
    return original.replace(find, repl, 1) if find in original else None


def run_case(case, sources_only=True):
    rel = case["rel"]
    original = read(rel)
    broken = broken_copy(case, original)
    if broken is None:
        return False, ("%s: the text to break is not in %s any more, so this "
                       "case tests nothing" % (case["check"], rel))
    try:
        write(rel, broken)
        code, out = validator(sources_only=sources_only)
        fired = failed_checks(out)
        if code == 0:
            return False, "%s: the validator passed with %s broken" % (case["check"], rel)
        if case["check"] not in fired:
            return False, ("%s: expected that check to fail; what failed was %s"
                           % (case["check"], ", ".join(sorted(fired)) or "nothing"))
        # The lines of the check under test, by the name in the check column and
        # not by a word anywhere in the message: a `counts` message about the
        # entities was once taken for the message of the `entities` check. One
        # break may make that check say several things; the expected fragment
        # has to be in one of them.
        mine = [l for l in out.splitlines()
                if "FAIL" in l and l.split("FAIL", 1)[1].split()[:1] == [case["check"]]]
        line = next((l for l in mine if case["says"] in l), mine[0] if mine else "")
        if case["says"] not in line:
            return False, ("%s: message does not mention %r\n      %s"
                           % (case["check"], case["says"], line.strip()))
        return True, line.strip()
    finally:
        write(rel, original)


def main():
    code, _ = validator()
    if code != 0:
        print("The validator is already failing; fix the repository before "
              "running these tests.")
        return 2

    width = max(len(c["check"]) for c in CASES + [BUILD_CASE])
    bad = 0
    for case in CASES + STALE_OUTPUT_CASES:
        passed, detail = run_case(case, sources_only=case.get("sources_only", True))
        print("  %-7s %-*s %s" % ("seen" if passed else "NOT SEEN",
                                  width, case["check"], detail))
        bad += 0 if passed else 1

    # The build check compares the committed build against the sources, so it
    # cannot run under --sources-only, and it rewrites build/ when it fires.
    passed, detail = run_case(BUILD_CASE, sources_only=False)
    print("  %-7s %-*s %s" % ("seen" if passed else "NOT SEEN",
                              width, "build", detail))
    bad += 0 if passed else 1
    subprocess.run([PY, "-I", "build.py"], cwd=ROOT, capture_output=True)

    code, out = validator(sources_only=False)
    if code != 0:
        print("\nThe repository did not come back clean. Failures:")
        print(out)
        return 2

    print("\n%d of %d cases, covering every check, have now been seen to fail with a message that "
          "names the file." % (len(CASES) + len(STALE_OUTPUT_CASES) + 1 - bad, len(CASES) + len(STALE_OUTPUT_CASES) + 1))
    if bad:
        print("%d case(s) did not demonstrate their check." % bad)
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
