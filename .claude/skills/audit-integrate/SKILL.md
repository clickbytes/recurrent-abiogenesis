---
name: audit-integrate
description: Use when the user pastes a literature audit, a research review, a reply from another agent, or any outside assessment of this project's claims — including when they paste it with no instructions, or say only "mam takie coś", "przeanalizuj to", "co o tym myślisz". Integrates it into the records in the order that protects the work: what it overturns first, what it adds second.
---

# Integrating an outside audit

This has been done three times — versions 2.3, 2.6 and 3.2 — and each time the hard part was the order, not the content. **What the audit overturns goes in before what it proposes.** Otherwise the attractive new direction gets written up and the refutation becomes a footnote, which is the failure this project exists to avoid.

Three of the four most valuable results this project has came from an audit contradicting it.

## Step 1 — separate the audit into four piles before editing anything

Read it once and sort every substantive point:

| Pile | What goes in it |
|---|---|
| **Overturns** | a claim of ours the audit shows to be false or unsupported |
| **Narrows** | a claim that survives in a weaker form, with the weaker form stated |
| **Adds** | a question, direction, conjecture or source we did not have |
| **Stale** | a criticism of a state we have already left |

Check the stale pile against the repository rather than assuming. The v3.2 audit said `TODO.md` described v2.5; it had been brought current one version earlier. **Say so plainly in the reply** — an audit is not authoritative about our state just because it is right about the literature.

## Step 2 — write the corrections first

For each item in **Overturns** and **Narrows**:

- Edit the section in `manuscript/` that makes the claim. Strike through and date, never delete: `~~old claim~~ **Corrected in version X.Y.**` followed by what is now the case.
- If the claim was load-bearing — a falsifier, a criterion, a rule — the correction is a **decision**, not an edit. Add `decisions/D-NNNN.md` with Context, Decision, Consequence, and `supersedes:` where it replaces one. See `.claude/skills/record`.
- If a record's field is now wrong (a grade, a signature, a level), change the field, and remember a grade change is three edits: see `.claude/skills/regrade`.
- Name the cost. D-0014 widened the programme beyond strict S2 and says so in its Consequence; an integration that hides a cost is worse than one that refuses the change.

## Step 3 — then add what it brought

- New questions as `questions/Q-NNN.md`, `status: proposed` if they have had no literature pass of their own, `open` if they have. Set `blocks`/`blocked_by` — a question that reorders the work must say so, as Q-020 does for Q-001.
- New conjectures as `conjectures/W-NN.md` with `clues:` naming real claim ids, and update `manuscript/EXPECT.json` plus the sentence in Section 17 that counts them.
- Every source the audit used, into `references.bib`, **with the reading level it actually had**. If the audit read something secondhand, the entry says `readinglevel = {secondary}`. In v3.2 ten entries were added, all secondary, and that is the weakest part of that version — the next audit's first block should be verifying them.
- Where a source has no title or authors in hand, leave those fields out. Never invent them.

## Step 4 — record the balance, not the summary

Add a section to `manuscript/supplements/H-revision-history.md` for the version, as a table with a **Cut** column: `against`, `for`, or `neutral`. The ratio across the whole history is what a reader is told to weigh the authors' judgement by, so it has to be honest per row.

Use `python life.py diff <previous-tag>` to produce the list of records added and fields changed. Do not write the row from memory.

## Step 5 — keep the audit

Put the pasted text under `sources/audit/` and point at it from the supplement that reports the pass, so every verdict traces to the entry that produced it.

## Step 6 — close

`python build.py --check` green, then one commit whose message **leads with what was overturned**, then the version bump (`.claude/skills/version-bump`).

## What not to do

- Do not accept a proposed direction without stating what it costs in scope. A direction that widens the question is progress on a different question.
- Do not let a new conjecture enter while a comparison already named in the programme is undone (D-0011).
- Do not treat "the audit found no such study" as "no such study exists" unless the audit recorded its queries.
