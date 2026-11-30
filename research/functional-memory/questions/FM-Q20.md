---
id: FM-Q20
kind: question
title: "Can noncopying carriers sustain function after their material is replaced?"
status: open
needs: [access]
threads: []
---

- [x] Check both OD thresholds on the labelled time axis through 20 min. For the three G8N14G8 traces the workbook also contains twenty further readings each without time labels. [Cells and cadence sensitivity](../analysis/fm006/README.md)
- [x] Recover the timestamps for those readings and the event or censoring codes behind the 30-min summaries. Done in main-record version 5.9: the Methods give a 30-minute run at 30 s, and no G8N14G8 trace falls below 0.12 in its 61 readings, so the 30-min summaries are right-censored at the end of the run.
- [ ] Test replacement of the functional carrier, which requires a separate measurement and is the question itself.

**Attempt of 1 December 2026 (main record version 5.7.1), failed.** One web search for the paper's methods, naming the four authors, OD600, the half-minute cadence and PMC13031873, returned nothing on this paper. The workbook itself was read cell by cell in version 5.4.4 and holds no time for any row after 42; the unlabelled rows number 8, 20 and 22 across traces, so they do not share one clock. What would complete it: the Methods section of the paper read in full for the duration of the turbidity run, or the instrument export from the authors.

**Done in main-record version 5.8, 1 December 2026, for the first half of this step.** The Methods were read in full (`machatzke2026` in `references.bib`): a 30-minute run at 30 s intervals, 61 readings, matching the 61 values held by seven of the nine traces. The step stays unchecked because its second half is not done: the paper does not say what the 30-min entries of panel 6B code, and two traces hold 49 and 63 readings.
