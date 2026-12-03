---
name: regrade
description: Use when changing a clue's certainty or discriminating power, a register record's level or signatures, or any field whose value the manuscript quotes as a count — including when the user says "przegraduj", "obniż ocenę", "ta przesłanka jest słabsza", or when an audit forces a grade down.
---

# Regrading

A grade change is **three edits, all in data**. None of them is code, and the validator says which of the three disagrees.

1. **The record.** `certainty` is A, B or C; `discriminates` is 2, 1 or 0. Fix the `## Grade` paragraph in the body too, which spells the meaning out in words, and say in the body why it moved.
2. **`manuscript/EXPECT.json`.** The `by_power` and `certainty_at_power_2` blocks for claims, **and the phrase in `phrases` that quotes the old count** (the check refuses a phrase that stands in the text only struck through); `total`, `natural` and `host_unknown` for the register.
3. **The sentence in the prose that quotes the count.** The `phrases` list in `EXPECT.json` names every such sentence, so a phrase that no longer appears fails the check instead of passing unnoticed.

## Then

- `python build.py` — this regenerates Figure 8 from the records, so the chart follows the grade. That is the entire reason the figure is generated rather than drawn.
- `python life.py diff <last-tag>` — confirms the change is the only one, and gives the line for the revision history.
- Add a row to `manuscript/supplements/H-revision-history.md` with the **Cut** column. A downgrade of our own evidence is `against`, even though making it is an improvement.

## Traps this has already fallen into

- **The section built on the old grade.** Clue 5.1 went A1 to A0 in version 2.2 and the concession had to be written into Section 8.1, because the section argued from the clue being discriminating. A regrade that leaves its section arguing the old strength is half done.
- **The mix at power 2.** `python life.py stat` prints how many clues discriminate fully and their certainties. Section 1.5, Section 19.2 and the Figure 8 brief state that mix, and `manuscript/EXPECT.json` holds its phrase; a regrade touching one of those clues changes all of them.
- **Signature cell against the text.** Register record G1 kept its `OR` flag for a whole version after the text in the same row withdrew it. Change the field and the prose together.
