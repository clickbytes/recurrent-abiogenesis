# Analyses

Code and inputs for the computations reported in the manuscript. The point of this directory is that someone other than the authors can check a number without asking for anything.

## What is here

| | |
| --- | --- |
| `satellite_comparison.py` | Reproduces Section 23.1: the satellite RNA Ky against four deposited records |
| `results_satellite_comparison.txt` | Its output, with run date, interpreter version and input checksums |
| `data/*.fasta` | The five public records, as fetched. Committed so that a later run compares against the same bytes |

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

## What is still missing

The retrozyme comparison of Section 23.2 has no package and no code here. Its 212-sequence fragment set as used cannot be recovered; an equivalent can be rebuilt from the host genome and published supplementary data, and until that is done the figure of 202 of 212 stands as reported and unaudited.
