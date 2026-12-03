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
| register record | `register/<ID>.md` | `id, kind, entity, origin, level, signatures, novelty, statement` |
| decision | `decisions/D-NNNN.md` | `id, kind, title, status, introduced` |
| task | `tasks/T-NNNN.md`, made by `python life.py new task` | `id, kind, title, status, sort, needs, raised, section, checked` |
| entry of the index of objects | `entities/ENT-NNN.md` | see `REQUIRED` in `tools/check.py` |

Also set `introduced:` to the version that adds it, `cites:` on a clue, and `uncited_because:` whenever `cites` is empty. A clue that no conjecture lists also needs `no_conjecture_because:` (version 5.65), and the validator refuses one that a conjecture does list and that still carries it. `tools/check.py` holds the authoritative list in its `REQUIRED` table.

## Body structure, because the renderer reads it by heading

- **clue**: `## What was observed`, `## How it reads under the hypothesis`, `## The standard explanation`, `## Grade`, `## Against the source`

**A clue, a register record and an entry of the index of objects are each compared with their source before they are recorded** (D-0032; a record with no source can only be `not compared`, and so can an entry known only from a register record; an entry placed on a step cannot be). The paragraph below is written for the clue and holds for the other two.

**A clue is compared with its source before it is recorded** (D-0032). `statement:` is one of `found`, `found in part`, `differs`, `not found`, `not compared`, and `## Against the source` says what text the statement was compared with, in which version, and what in the statement is not in that text. A quotation there is the source's own words. `not compared` is an honest value and `found` on a guess is not: the validator refuses any value but `not compared` on a clue that cites no source read at least as a search extract. A clue that `differs` is not thereby corrected; the correction is its own pass.
- **conjecture**: `## What if`, `## Rests on`, `## Test`, `## Standing today`
- **register record**: `## Entity`, `## Size`, `## Signatures`, `## Level`, `## Kill criterion`
- **question**: `## What would close it`, `## Where it stands`, `## Steps`, `## Caveat`, and an opening, either `## The question` or `## Discussion`. Section 22 gives the opening and the three sections that say where it stands; **Supplement L gives every `## ` section of the record whole, whatever it is called**, so a dated section or a note is rendered without being listed anywhere
- **decision**: `## Context`, `## Decision`, `## Consequence`

**A heading no renderer reads is refused by the validator** (the `sections` check, from version 5.32): it would stay in the record and never reach the manuscript, which is a silent loss, and 25 of 45 question files held 103,322 characters of it before the check existed. `atoms.SECTIONS` is the one table of where each section of each kind comes out. Questions render every heading whole, so a new heading there needs nothing; for any other kind, add the heading to that table and to the renderer that reads it, in the same change. Decisions, threads and entities are declared as rendered by nothing, which is a gap and not a rule.

## Citations

Every clue needs `cites:` with keys from `references.bib`. Find a key with `python life.py cites <key>`, or `python life.py uncited` for entries nothing cites yet. If the source is the method itself or this paper's own reasoning, leave `cites: []` and give `uncited_because:` — the validator requires one or the other.

If the source is not in `references.bib`, add it there first, with `readinglevel` set to how far it was actually read: `full text`, `abstract`, `search extract` or `secondary`, written so (the validator refuses a hyphen). **When a source is read further, its level is raised in the same pass**, with a line in its `annotation` saying when and against which record. **Where a title or the authors are not in hand, leave those fields out rather than inventing them** — three entries do exactly that.

## Counts the prose asserts

A new clue, conjecture or register record changes a number the manuscript states. Update `manuscript/EXPECT.json` **and** the sentence quoting it; the validator names whichever of record, expectation and sentence disagrees. For a clue this also moves Figure 8, which `build.py` regenerates from the records.

## Close

`python build.py --check` green, then `python life.py show <id>` and read it back. A record whose references do not resolve in both directions is almost always a mistyped id.
