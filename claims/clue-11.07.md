---
id: "11.7"
kind: clue
thread: T-11
certainty: A
discriminates: 0
strength: S2
status: recorded
statement: found in part
introduced: v1.9
cites: [lee2023, gago2009]
sources:
  - "Lee et al. 2023"
  - "Gago et al. 2009"
---

## What was observed

Of 11,378 viroid-like circular RNAs recovered from 5,131 metatranscriptomes, ~~about 89 percent show no detectable sequence similarity to any known viroid-like agent.~~ **Corrected in version 5.203 (task T-0353):** 10,181 show no detectable sequence similarity to known viroids, which is 89.5 percent by this paper's division. They fall into ~~more than 4,400 clusters at 90 percent identity~~ 4,409 species-level clusters (abstract of `lee2023`; the body gives 4,823 clusters at 90 percent average nucleotide identity for the combined data), and no tree joining the clusters was built.

## How it reads under the hypothesis

Many shallow, unrelated groups and no trunk: the pattern expected if such replicons begin often and go nowhere.

## The standard explanation

At about one error per 400 nucleotides per copy, similarity can be erased quickly, so one old origin predicts the same scatter. Sampling is also shallow.

## Grade

Certainty **A**: undisputed in the literature. Discriminating power **0**: both views predict it equally.

## Against the source

Compared in version 5.24 with the abstract of `lee2023`. Found: 11,378 viroid-like circular RNAs in 4,409 clusters, from 5,131 metatranscriptomes; the abstract adds 1,344 plant transcriptomes, which the clue leaves out. Not in the abstract: the 89 percent without detectable similarity, the 90 percent identity of the clusters, and that no tree was built. **Version 5.170:** searched in the open copy of the article (PMC9911046), not read through. The 90 percent identity of the clusters: found, as 4,823 clusters at 90 percent in the results. The 89 percent: found as two numbers, 10,181 "unrelated to known viroids" of 11,378, which is 89.5 percent. That no tree was built: found as an absence, the only tree being of the protein of the delta antigen. The statement stays *found in part*.

**Figures checked on 3 December 2026 (version 5.203, task T-0192; a pass that marks and does not correct).** `lee2023` was fetched again (read and not kept, the same checksum as before). The 89 percent is not printed in it. The paper gives the counts, "The search yielded 11,378 viroid-like cccRNAs spanning 4,409 species-level clusters" and "10,181 were detected by alignment-free methods, that is, showed no detectable sequence similarity to known viroids.", and 10,181 of 11,378 is 89.5 percent, which this clue gives as *about 89*. The source says *known viroids* where the clue says *any known viroid-like agent*. The body's "we identified 4,823 ANI90 clusters" is as the clue has it. The mark stays *found in part*.

## What would end it

It carries no weight to lose: one old origin predicts the same scatter, and the count of clusters follows the threshold at which they are cut (question Q-013, version 5.133).

**Read in full on 3 December 2026 (task T-0209; a marking pass that does not correct).** `lee2023` read in full (searched by number): 11,378 viroid-like circular RNAs, 10,181 of them (89.5 percent) with no detectable similarity to known viroids, and no tree but that of the HDV antigen. **'More than 4,400 clusters at 90 percent' is found in part:** 4,409 'species-level clusters' is in the abstract only; the body gives 4,823 ANI90 clusters for the combined data. `gago2009` is not open. The mark stays *found in part*.
