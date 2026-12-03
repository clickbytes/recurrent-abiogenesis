---
id: "2.6"
kind: clue
thread: T-02
certainty: C
discriminates: 0
strength: none
status: recorded
statement: found
no_conjecture_because: "An analogy from artificial life, graded C with no discriminating power. It says only that self-replication is not peculiar to chemistry, and no conjecture rests on an analogy."
introduced: v1.7-or-earlier
cites: [aguerayarcas2024]
sources:
  - "Aguera y Arcas et al. 2024"
---

## What was observed

~~Self-replicating programs arise from random code with no fitness function.~~ **Corrected in version 5.203 (task T-0354):** Self-replicating programs tend to arise from random code with no explicit fitness function, in about 40 percent of the runs of the preprint's main setting; the runs compete for scarce resources, which the preprint calls an implicit competition.

## How it reads under the hypothesis

The appearance of replicators is a general property of interacting systems.

## The standard explanation

A digital analogy with no chemistry in it.

## Grade

Certainty **C**: disputed, or an inference of ours. Discriminating power **0**: both views predict it equally.

## Against the source

Compared in version 5.69 with the abstract of `aguerayarcas2024`, which is the arXiv abstract held in `sources/abstracts/identifiers-12-2026-12-01/datacite-arxiv-2406.19108.json`. Found: that "when random, non self-replicating programs are placed in an environment lacking any explicit fitness landscape, self-replicators tend to arise". Nothing of the clue is left out. The abstract also reports a limit the clue does not: "a counterexample of a minimalistic programming language where self-replicators are possible, but so far have not been observed to arise".

**Read against its text on 3 December 2026 (version 5.203, task T-0344; a pass that marks and does not correct).** `aguerayarcas2024` was reached as its preprint (see `sources/fulltext/README.md`). "arise from random code" is its abstract: "when random, non self-replicating programs are placed in an environment lacking any explicit fitness landscape, self-replicators tend to arise". "No fitness function" drops a word: "there is no explicit fitness function that drives complexification or self-replicators to arise", and the next sentence names an implicit competition for scarce resources. *Arise* is *tend to*: "We see how roughly 60% of the runs fail to produce self-replicators". The mark stays *found*; what the clue leaves out is *explicit* and the fraction of runs.

## What would end it

It is an analogy and carries no weight to lose. It would gain some if a chemical system without a designed set of instructions did the same.
