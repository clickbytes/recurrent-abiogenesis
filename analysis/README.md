# Analyses

Code and inputs for the computations reported in the manuscript. The point of this directory is that someone other than the authors can check a number without asking for anything.

## What is here

| | |
| --- | --- |
| `satellite_comparison.py` | Reproduces Section 23.1: the satellite RNA Ky against four deposited records. **Runs and reproduces** |
| `results_satellite_comparison.txt` | Its output, with run date, interpreter version and input checksums |
| `data/*.fasta` | The five public records, as fetched. Committed so that a later run compares against the same bytes |
| `retrozyme_matching.py` | Implements the staged matching of Section 23.2. **Self-test only**: the method is auditable, the inputs are missing |
| `error_load.py` | Harness for Section 3.3 and Supplement B. **Schema and checks only**: the 50 rows were never carried into this document set |
| `data/error_rates_template.csv` | One row, the viroid, as a worked example of the schema. Its product is 0.9975, which is the 1.00 the manuscript reports |

Two of the three scripts cannot produce their result yet, and both say so when run rather than failing quietly. That is deliberate: a script that states precisely which input it lacks is a smaller obstacle than a sentence in a supplement saying the work is outstanding.

## Re-running the satellite comparison

```sh
# fetch the records (only needed if data/ is empty)
for acc in DQ975201.1 M30588.1 D10037.1 D10038.1 Z75876.1; do
  curl -s -A "seqfetch/1.0" \
    "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=nuccore&id=${acc}&rettype=fasta&retmode=text" \
    -o "data/${acc}.fasta"
  sleep 0.4
done

python satellite_comparison.py
```

No dependencies beyond the standard library.

## What the reproduction established

The comparison was first performed in an earlier iteration whose analysis package was lost (Section 23.4). It has now been rebuilt from the specification alone — global alignment minimising substitutions and single-nucleotide indels at unit cost, ties broken diagonal first, then gap in the reference, then gap in Ky — and every reported figure came out identical:

| Record | Reported | Reproduced |
| --- | --- | --- |
| M30588.1, satellite WL | 96.43% full, 96.23% internal | 324/336 = 96.43%, 306/318 = 96.23% |
| D10037.1 | 96.13%, 95.91% | 323/336 = 96.13%, 305/318 = 95.91% |
| D10038.1 | 82.97%, 82.10% | 307/370 = 82.97%, 289/352 = 82.10% |
| Z75876.1 | 95.58%, 95.33% | 324/339 = 95.58%, 306/321 = 95.33% |

Against the nearest record the difference is **11 substitutions and one single-nucleotide indel**, which confirms the correction made in an earlier pass: the source paper's text says ten substitutions, while its own figure and the deposited sequences give eleven.

Two details worth recording because they test the specification rather than the result:

- The substitutions fall at Ky positions 33, 34, 89, 160, 192, 209, 285, 290, 292, 317 and 328. Positions 33 and 34 were noted in the earlier figure, and they come out at the same places here.
- The indel is placed at position 224. Within the run of four thymines spanning 224 to 227 its position is arbitrary, and the earlier description said so; the tie-break order fixed in the specification resolves it to the leftmost column deterministically. That is the stated rule behaving as stated, not a disagreement.

The denominators for D10038.1 and Z75876.1 exceed the Ky length because reference insertions inside the retained region are counted as columns, which the specification requires.

## The retrozyme comparison, and why its number is in a different category

`retrozyme_matching.py` implements the staged matching described in the dossier — exact match, then one, two and three substitutions, then single-nucleotide indels within the same budget of three operations, whole fragments only, both strands — and its self-test fires each stage on constructed cases, so the logic can be checked today.

What it cannot do is reproduce 202 of 212, and the reason is worth stating precisely because an earlier wording got it wrong. The 212 fragments were **contigs assembled from RNA-seq reads** in an iteration whose assembly was not kept. Assembly is not deterministic across software and parameters: a re-assembly from the same reads returns a different set of contigs, of different lengths, in a different number. So this is not a case of a lost file that could in principle be regenerated. The specific set is gone, and with it the denominator.

What survives is the conclusion rather than the count. Assemble from the same public reads, run this script against the complete host genome, and report the proportion matched. A figure near 95 percent would support the published reading; a much lower one would not. Either way the result is a new measurement that happens to address the same question, not a reproduction.

Two inputs are needed: the read accessions, which the dossier records as two RNA-seq datasets under one BioSample, and the host genome, which is public.

## Supplement B's missing table

`error_load.py` is the harness for it. Run with no table, it prints the column schema, the sources to fill it from, and every aggregate the filled table must reproduce — 50 estimates across 28 entities, the per-class medians, the six values above one error per genome that must all be per-infection rates, and the eleven per-copy measurements whose top two are 1.00 and 0.70.

Run against a table, it recomputes everything and reports each check as `ok` or `MISMATCH`, so the filled table either reproduces Section 3.3 or names the statement that fails. The `unit` column carries the most weight, because Supplement B records that the axis mixes per-copy, per-infection and per-generation rates; it should be filled row by row from the source and never inferred from the class.
