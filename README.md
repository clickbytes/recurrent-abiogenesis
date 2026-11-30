# Recurrent Abiogenesis on Earth

A hypothesis paper and its working apparatus. **Not peer reviewed.** No experiments or fieldwork; three analyses of existing data, one of which is reproduced here with code.

The question: is life still arising on Earth, and did it ever stop? The paper poses it as a bound on a rate rather than a verdict, and spends most of its length on what would settle it and on what its own evidence cannot do.

## The documents

| File | What it is |
| --- | --- |
| `paper.md` | Main text. 26 sections: the hypothesis, the null model it argues against, fourteen lines of clues, the register of conjectures, the search programme, the designed experiment, the model of the rate, and the paper's own analyses |
| `supplements.md` | Supplements A to H: the clue index, the error-load specification, the register of candidate entities, the criteria of assessment, the variants of the hypothesis considered and rejected, the literature search against the paper's own novelty claims, and the revision history |
| `references.md` | Reference list, with the reading status of each entry: full text, abstract only, or secondary |
| `analysis/` | Code and inputs for the computations. See `analysis/README.md` |
| `sources/` | The compiling author's dossiers, kept as sources. Supplement C's catalogue of 71 cases lives here |

Start with the abstract in `paper.md`. It states the claim, then the four results that run against it.

## What this paper is careful about

Three habits are worth knowing before reading, because they explain its shape.

**No clue is evidence.** Every observation it collects has a standard explanation that has not been excluded. By its own grading, 29 of 81 discriminate nothing between the hypothesis and the standard view, and only 9 discriminate fully. The register is a statement about the state of knowledge, not a case.

**It records what goes against it.** Of seven historical candidates for an independent origin examined to a conclusion, none survived. Both analyses the authors performed moved their own best material towards ordinary descent. A literature search against twelve questions it had called unasked found four already answered. All of this is in the text rather than left to a critic.

**Its corrections are the record.** `supplements.md` H lists 47 substantive changes across eight passes, each marked for the direction it cut: 12 against the hypothesis, 6 for it. A reader weighing the authors' judgement should use that ratio rather than any single section.

## Reproducing the numbers

```sh
cd analysis
python satellite_comparison.py     # reproduces Section 23.1 in full
python retrozyme_matching.py       # self-test; inputs for Section 23.2 are missing
python error_load.py               # schema and expected aggregates for Section 3.3
```

Standard library only. `analysis/README.md` explains what each one establishes and what it cannot.

## The state of things

**Reproduced.** The satellite RNA comparison of Section 23.1, rebuilt from five public accessions and the stated alignment rule, matching every reported figure to the second decimal place.

**Not reproducible as a number.** The retrozyme comparison of Section 23.2. Its 212 fragments were contigs assembled from reads in an earlier iteration; a re-assembly does not return the same set, so the conclusion can be re-derived but the count cannot. Labelled accordingly.

**Audited.** Six of the paper's questions were put to a full literature audit in version 2.6. It overturned four of the paper's claims, corrected one of its calculations, and supplied a measurement the paper said did not exist. `supplements.md` I records it, and `supplements.md` H.0 lists each change with the direction it cut: ten against the hypothesis, two for it.

**Outstanding.** `TODO.md` is the working list, ordered by what unblocks what and marked for whether an item needs work, a decision, or an answer from outside. Supplement H.6 in `supplements.md` is the authoritative record, with the version that raised each item. The item that could have changed the method is now answered: the number of roots represented by sampled RNA is recoverable in principle though no test has uniformly high power, the total historical number is not identifiable at all, and counting entities estimates neither. What comes first now is the one measurement the hypothesis needs, with its datasets named.

## Working on it

The next step the paper argues for needs no laboratory: the rate at which replicon lineages appear and disappear in longitudinal sample series, specified as a procedure in Section 22.3. It is the quantity the hypothesis most needs, the data are public, and it has never been measured — including in the very cohort where the paper's best candidate class was found, where persistence was reported and acquisition was not.

Section 24 lists 25 deficiencies in seven kinds, ordered so that the first in each could be begun immediately. Section 22 lists twelve questions with what the literature already says about each.
