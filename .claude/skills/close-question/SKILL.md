---
name: close-question
description: Use when a question under questions/ is answered, settled, abandoned or reopened — including when the user says "to jest już odpowiedziane", "zamknij to pytanie", or when an audit answers one.
---

# Closing or answering a question

## The four statuses, and the one that is usually right

| Status | Meaning | Steps |
|---|---|---|
| `proposed` | raised, no literature pass of its own | at least one unchecked |
| `open` | work can start | at least one unchecked |
| `answered` | **settled as posed, residual task remains** | may have unchecked |
| `closed` | nothing left | none unchecked |

`answered` exists because the validator refused two questions marked `closed` that still carried unfinished work — a defect in the schema rather than in the data. **Most answered questions are `answered`, not `closed`.** Q-002 and Q-003 were answered in literature we had not read, and each still has a residual task.

## Procedure

1. Tick the steps that are done. Do not delete a step that was not done; if it is no longer worth doing, say so in the step text.
2. Set the status from the table. `tools/check.py` enforces the steps-to-status relation and will refuse an inconsistent pair.
3. Rewrite `## Where it stands` with the verdict, and **lead with what it cost us** if it cost anything. Q-011 says the earlier formulation was wrong in both halves, which is the model.
4. If the answer changes a rule, criterion or falsifier, that is also a **decision** — see the `record` skill — and the question should name it.
5. If the answer contradicts a claim, correct the claim in the same pass; use the `regrade` skill when a grade moves.
6. `python tools/questions.py` regenerates `OPEN_QUESTIONS.md`, and `build.py` re-renders Section 22 from the same records. **Never edit either by hand.**
7. Row in `manuscript/supplements/H-revision-history.md` with the **Cut** column.
8. If the question has rows in `analysis/forecasts/`, write which branch came out in the column `outcome` of each of its rows; `python analysis/forecasts.py` then prints a Brier score. A forecast nobody scores was a guess. This step stood as a task (T-0046) until 3 December 2026, where nothing made anyone follow it.

## Reopening

A reopened question keeps its id, returns to `open`, and its body records both the earlier verdict and why it did not hold. Q-011 is the model: it was answered, the answer split in two, and both halves are stated rather than one replacing the other.

## Blocking

`blocks` and `blocked_by` are checked references, and they set the work order that `python life.py blocked` prints. When an answer reveals that one question must precede another, record it: Q-020 was given `blocks: [Q-001]` the moment it became clear that no rate can be estimated before detection is calibrated.
