---
id: "7.5"
kind: clue
thread: T-07
certainty: B
discriminates: 0
strength: S3
status: recorded
statement: found
introduced: v1.7-or-earlier
cites: [szollosi2013]
sources:
  - "Szollosi et al. 2013"
---

## What was observed

Gene trees record transfers from lineages that are extinct or unsampled. In one study of 36 cyanobacteria, 28% of transfers carried that signature.

## How it reads under the hypothesis

Genomes hold genes from vanished lineages, some of which could be LUCA's neighbours.

## The standard explanation

The vanished donors were ordinary relatives within the same tree.

## Grade

Certainty ~~**A**: undisputed in the literature~~ **B**: published and not contradicted, resting on one study. **Regraded from A to B in version 5.202 (task T-0005):** the figure rests on one study of 36 cyanobacteria, which calls its analysis preliminary and writes that the accuracy of its method has not been assessed (read in full in version 5.137, under *Against the source*), and Section 1.5 gives B to a finding resting on one study. Discriminating power ~~**1**: both views predict it but predict different further consequences~~ **0**: both views predict it equally. **Regraded from A1 to A0 in version 5.137**, when the grade was set against what would end the clue (question Q-030): its source was read in full for this pass. The model takes every donor to be a species of the same tree, one that branched from it and was lost or not sampled: a transfer of this kind is "a gene returning to S after exiting it via speciation or transfer to unrepresented species", S being the tree of the sampled species, and the genes analysed are "473 single-copy gene families present in the genome of at least 34 of 36 cyanobacteria". A donor this method can see is a relative on either view. The clue names no further consequence on which the two views differ, which is the condition of the grade it held.

## Against the source

Compared in version 5.24 with the abstract of `szollosi2013`: in 36 cyanobacteria "nearly a third of transfer events (28%) appear to have topological signatures of evolution along extinct species".

**Version 5.137:** compared with the open full text, held in `sources/fulltext/szollosi2013-PMC3622898.xml`; its main text was read through and its appendix was not. Found: "Transfers between branches that do not overlap in time, for which the gene tree topologies explicitly record evolution outside the represented tree, correspond to 27.8% of all transfers." What the clue does not say: the paper calls this "a preliminary analysis" and writes that "the accuracy of our method to infer correct reconciliations and gene topologies has not been assessed"; the genes are families that nearly all of the 36 genomes share; and "only a moderate fraction of transfers originates from outside the cyanobacteria", for "About a fifth of these (5.9% of all transfers) branch above the root". The clue's certainty of A was not looked at in this pass, and its figure rests on this one study.

## What would end it

It cannot reach a neighbour of another origin: a gene tree records a donor only if the gene is related to genes in the tree, so every donor it sees is a relative. It ends as a clue for such neighbours on that ground.

**Version 5.137:** the source, read in full, says the same of its own method: its donors are branches of the same tree. The clue was regraded from A1 to A0.
