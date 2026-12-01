---
id: "6.6"
kind: clue
thread: T-06
certainty: C
discriminates: 2
strength: S2
status: recorded
statement: not found
introduced: v1.7-or-earlier
cites: [bowers2017]
sources:
  - "Method property"
  - "Bowers et al. 2017"
---

## What was observed

Genome pipelines reject assemblies that lack expected marker genes and set aside sequences with no database match.

## How it reads under the hypothesis

The filter removes exactly what a new origin would look like.

## The standard explanation

Most rejected material is artefact, and treating it otherwise would flood every study with noise.

## Grade

Certainty ~~**B**: published and not contradicted, resting on one study or specimen~~ **C**: disputed, or an inference of ours from published data. **Regraded in version 5.8.** The source cited in version 5.6.1 was read to its Table 1: it sets quality tiers by marker genes and does not say that assemblies lacking them are rejected, and nothing read says that sequences with no database match are set aside. The observation as worded is this paper's inference about how pipelines behave. Discriminating power **2**: the standard view does not predict this, or predicts it only with an added assumption.

## Against the source

Compared in version 5.24 with the abstract of `bowers2017`, retrieved for this comparison. It presents two standards for reporting genome sequences, with estimates of completeness and contamination. That pipelines reject assemblies lacking expected marker genes, and set aside sequences with no database match, is not in the abstract.
