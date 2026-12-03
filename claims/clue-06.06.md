---
id: "6.6"
kind: clue
thread: T-06
certainty: C
discriminates: 1
strength: S2
status: recorded
statement: found
introduced: v1.7-or-earlier
cites: [bowers2017]
sources:
  - "Method property"
  - "Bowers et al. 2017"
---

## What was observed

~~Genome pipelines reject assemblies that lack expected marker genes and set aside sequences with no database match.~~ **Corrected in version 5.31 against the full text, which this source makes open.** The reporting standards for genomes of uncultivated bacteria and archaea grade an assembly into four tiers by completeness and contamination, both estimated from single-copy marker genes, and reserve the top tier for genomes that "encode the 23S, 16S, and 5S rRNA genes, and tRNAs for at least 18 of the 20 possible amino acids"; everything less complete "should be reported as 'low-quality drafts'". **Nothing is rejected for lacking a marker gene.** Decontamination tools "remove contaminant sequences from query genomes based on user-defined contaminant databases", which keys on matching a database and not on failing to match one. The standards "will soon become core standards required for submission" to the public archives.

## How it reads under the hypothesis

~~The filter removes exactly what a new origin would look like.~~ **Corrected in version 5.31.** A hereditary entity that is not a cell has no rRNA genes and no tRNAs, so this framework cannot grade it at all rather than removing it. The further consequence, which is what the clue now claims: objects outside the framework are deposited without its metadata or not deposited, so the archives under-represent them.

## The standard explanation

~~Most rejected material is artefact, and treating it otherwise would flood every study with noise.~~ **Corrected in version 5.31.** Standards for cell genomes do not reach things that are not cells, which is a boundary of scope and not a blind spot, and such objects are deposited under other frameworks, as the virus catalogue of clue 4.1 shows.

## Grade

Certainty ~~**B**: published and not contradicted, resting on one study or specimen~~ **C**: disputed, or an inference of ours from published data. **Regraded in version 5.8.** The source cited in version 5.6.1 was read to its Table 1: it sets quality tiers by marker genes and does not say that assemblies lacking them are rejected, and nothing read says that sequences with no database match are set aside. The observation as worded is this paper's inference about how pipelines behave. Discriminating power **2**: the standard view does not predict this, or predicts it only with an added assumption. **Regraded from C2 to C1 in version 5.31**, when the source was read in full: the corrected observation, that standards for cell genomes grade by cell markers, is predicted by both views. What the two views predict differently is the consequence named above, whether the archives under-represent what falls outside the framework, and that is discriminating power 1 and not 2.

## Against the source

Compared in version 5.31 with the full text of `bowers2017`, read as open XML from Europe PMC (PMC6436528). The corrected observation is in the source's own words, quoted in it. Not in the source, and struck: that assemblies are rejected for lacking marker genes, and that sequences with no database match are set aside. The source's subject is genomes of uncultivated bacteria and archaea, so it reaches non-cellular entities only at the boundary of its scope, which is what the clue now says. Version 5.24 marked this clue `not found` against the abstract; the full text confirms that reading and supplies what the clue should say instead.

**Figures checked on 3 December 2026 (version 5.203, task T-0192; a pass that marks and does not correct).** `bowers2017` is now held. The 23 and the 16 are not counts: they stand in the names of genes, in the sentence the clue quotes, "encode the 23S, 16S, and 5S rRNA genes, and tRNAs for at least 18 of the 20 possible amino acids". Found.

## What would end it

As corrected it says that standards for cell genomes do not reach things that are not cells. It ends if searches that keep what has no match, as the searches for viroid-like RNA do, turn up nothing that cannot be placed.
