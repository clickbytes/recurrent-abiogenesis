---
name: record
description: Use when adding or editing a claim, question, conjecture, register record, thread or decision in this repository — including when the user says "dopisz twierdzenie", "dodaj pytanie", "zapisz to jako rekord", or asks for something to be recorded rather than discussed.
---

# Adding a record

Records are the source of truth; the manuscript's tables are rendered from them. **Never add a claim, conjecture or register row to the prose** — add the record and rebuild.

## Where each kind lives, and what it must carry

| Kind | Folder, file name | Required fields |
|---|---|---|
| clue | `claims/clue-LL.NN.md`, LL being the line | `id, kind, thread, certainty, discriminates, strength, status, statement` |
| thread | `threads/T-NN.md` | `id, kind, name, line, status` |
| question | `questions/Q-NNN.md` | `id, kind, title, status, threads` |
| conjecture | `conjectures/W-NN.md` | `id, kind, clues` |
| register record | `register/<ID>.md` | `id, kind, entity, origin, level, signatures` |
| decision | `decisions/D-NNNN.md` | `id, kind, title, status, introduced` |

Also set `introduced:` to the version that adds it, `cites:` on a clue, and `uncited_because:` whenever `cites` is empty. `tools/check.py` holds the authoritative list in its `REQUIRED` table.

## Body structure, because the renderer reads it by heading

- **clue**: `## What was observed`, `## How it reads under the hypothesis`, `## The standard explanation`, `## Grade`, `## Against the source`

**A clue is compared with its source before it is recorded** (D-0032). `statement:` is one of `found`, `found in part`, `differs`, `not found`, `not compared`, and `## Against the source` says what text the statement was compared with, in which version, and what in the statement is not in that text. A quotation there is the source's own words. `not compared` is an honest value and `found` on a guess is not: the validator refuses any value but `not compared` on a clue that cites no source read at least as a search extract. A clue that `differs` is not thereby corrected; the correction is its own pass.
- **conjecture**: `## What if`, `## Rests on`, `## Test`, `## Standing today`
- **register record**: `## Entity`, `## Size`, `## Signatures`, `## Level`, `## Kill criterion`
- **question**: `## What would close it`, `## Where it stands`, `## Steps`, `## Caveat`, optionally `## Discussion` (used verbatim in Section 22) and `## Unblocks`
- **decision**: `## Context`, `## Decision`, `## Consequence`

A heading the renderer does not know stays in the record and never reaches the manuscript, which is a silent loss. Check the marker handlers in `tools/assemble.py` before inventing one.

## Citations

Every clue needs `cites:` with keys from `references.bib`. Find a key with `python life.py cites <key>`, or `python life.py uncited` for entries nothing cites yet. If the source is the method itself or this paper's own reasoning, leave `cites: []` and give `uncited_because:` — the validator requires one or the other.

If the source is not in `references.bib`, add it there first, with `readinglevel` set to how far it was actually read: `full-text`, `abstract`, `search-extract` or `secondary`. **Where a title or the authors are not in hand, leave those fields out rather than inventing them** — three entries do exactly that.

## Counts the prose asserts

A new clue, conjecture or register record changes a number the manuscript states. Update `manuscript/EXPECT.json` **and** the sentence quoting it; the validator names whichever of record, expectation and sentence disagrees. For a clue this also moves Figure 8, which `build.py` regenerates from the records.

## Close

`python build.py --check` green, then `python life.py show <id>` and read it back. A record whose references do not resolve in both directions is almost always a mistyped id.
