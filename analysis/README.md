# Analyses

Run the commands below from the repository root with Python 3 and the standard library. The manuscript section gives the question and assumptions. The script and its inputs show how to check the number.

## Which command checks which result

| Manuscript | Implementation and command | Inputs and what can be verified |
| --- | --- | --- |
| [Section 23.1, satellite comparison](../manuscript/23-the-author-s-own-analyses-and-what-they-cost-the.md) | [satellite_comparison.py](satellite_comparison.py) · `python analysis/satellite_comparison.py` | Five archived [FASTA records](data/). Compare all four result rows with the [saved run](results_satellite_comparison.txt), which includes the date, interpreter version and input checksums. |
| [Section 23.2, retrozyme comparison](../manuscript/23-the-author-s-own-analyses-and-what-they-cost-the.md) | [retrozyme_matching.py](retrozyme_matching.py) · `python analysis/retrozyme_matching.py` | Runs a self-test on constructed fragments. The original set of 212 assembled fragments is lost, so the historical count cannot be reproduced. |
| [Section 3.3](../manuscript/03-the-privilege-of-evolution.md) and [Supplement B](../manuscript/supplements/B-the-error-load-calculation.md), error load | [error_load.py](error_load.py) · `python analysis/error_load.py` | The [one-row example](data/error_rates_template.csv) gives 0.9975. The full 50-row table is missing. With this checkout the command prints the schema and expected aggregates. |
| [Section 9.1](../manuscript/09-line-6-we-would-not-see-it.md) and [companion §4.2](../manuscript/companion/04-what-would-measure-it.md), exposure | [exposure.py](exposure.py) · `python analysis/exposure.py` | Recomputes the survey table and the illustrative constant-volume, constant-detection-probability cases from the values in the script. The worked example gives 0.024 litre-hours at assumed detection probability 1. The empirical detection probability is unknown. |
| [Section 4.2](../manuscript/04-measured-rates-of-birth.md) and [Section 22, question Q-001](../manuscript/22-open-questions-and-what-has-already-been-asked.md), first detections of one element | [obelisk_appearance.py](obelisk_appearance.py) · `python analysis/obelisk_appearance.py` | [Two sheets of a table and a variant file from the survey's deposit, and the archive's run table](obelisk-appearance/README.md), all committed with checksums. Compare with the [saved run](obelisk-appearance/results.txt): 1 appearance and 2 losses in 68.6 donor-years at risk; versions 5.16 to 5.18 recorded 4, then 3, then 2 appearances, before three of the table's zeros were found to hold reads, and the script prints those readings too. `--self-test` runs ten synthetic cases, labelled as such. The 97 donors outside the table are assumed negative on the survey's statement, no detection floor was measured, and the cross-check printed at the end leaves open whether a 0 in the table is zero reads |
| [Section 4.2](../manuscript/04-measured-rates-of-birth.md) and [Section 22, question Q-001](../manuscript/22-open-questions-and-what-has-already-been-asked.md), the reads behind two first detections | [obelisk_read_count.py](obelisk_read_count.py) · `python analysis/obelisk_read_count.py` | The deposit's reference sequence, the [checksums of fourteen read files and every read kept from them](obelisk-appearance/reads/README.md). Compare with the [saved run](obelisk-appearance/reads/results.txt): 46, 11, 2, 0, 9, 0 and 0 fragments in the seven runs. `--self-test` runs six synthetic cases, labelled as such. The read files are 5.38 GB and are not committed; the extraction command and their MD5 sums are, and the script cannot check that the extraction missed nothing |
| [Section 19.2b](../manuscript/19-strength-of-the-case-limitations-and-conclusions.md), the figures a clue quotes against the text held of its sources | [clue_numbers.py](clue_numbers.py) · `python analysis/clue_numbers.py` | The clue records and every abstract under [sources/abstracts/](../sources/abstracts/README.md), read through the same parsers as the build; `--self-test` runs eight constructed cases, labelled as such. Compare with the [saved run](clue-numbers/results.txt): 35 of 81 clues quote a figure in what they say was observed, and 22 of those quote at least one figure that is in no text held. A pass of this kind in version 5.11 was never saved, which is why this one is. It generates corrections owed and judges nothing: a figure absent from an abstract may stand in the full text, and a full text is not held here as a file, so clues 3.3, 3.4, 6.2 and 6.6 are false positives of that kind |
| [Section 22, question Q-037](../manuscript/22-open-questions-and-what-has-already-been-asked.md) and [clue 4.1](../claims/clue-04.01.md), revisions of the virus catalogue | [ictv_revisions.py](ictv_revisions.py) · `python analysis/ictv_revisions.py analysis/ictv-revisions/msl` | [The twelve master species lists of the ICTV, 2015 to 2025, with their SHA-256 sums in the script](ictv-revisions/README.md); `--fetch DIR` downloads them and `--self-test` runs eleven constructed cases, labelled as such; `--unplaced DIR` prints the report of Q-043, the species with no taxon at a rank, with its [saved run](ictv-revisions/results-unplaced.txt). The lists are 11 MB and are not committed. Compare with the [saved run](ictv-revisions/results.txt): 49 divisions against 17 unions above the genus, two realms divided and none joined, and 1.27 percent of species a release changing placement above the genus. A species is followed by name or through the committee's own table of renames, so the pair 2020 to 2021 follows 63 percent of species and the rest are not counted; the lists record placements and not reasons, and no proposal was read |
| [Section 22, question Q-046](../manuscript/22-open-questions-and-what-has-already-been-asked.md), the satellite RNA of 2009 against its helper virus | [helper_comparison.py](helper_comparison.py) · `python analysis/helper_comparison.py` | Local alignment of the 318 internal positions of DQ975201.1, both strands, against the three genomic RNAs of CMV-Fny ([FASTA records](data/)), at the thresholds written in Q-046 before the run: 40 columns at 85 percent, or an ungapped window of 40 with 34 identical. `--self-test` runs six constructed cases, labelled as such. Compare with the [saved run](helper-comparison-results.txt): no candidate precursor. |
| [Section 22, question Q-016](../manuscript/22-open-questions-and-what-has-already-been-asked.md), extension in cis in living cells | [cis_extension_count.py](cis_extension_count.py) · `python analysis/cis_extension_count.py DIR RUN [RUN ...]` | Counts, in the public reads of wild-type *E. coli* (PRJNA640168), the reads that carry the mark of an extension in cis at the 3' end and, as the control that public data allow, at the 5' end, as the prediction written in version 5.37 specified. `--fetch DIR` downloads the genome and two runs and prints sizes and checksums; `--self-test` runs nine constructed cases, labelled as such. The reads are not committed. What the control does not cover is stated in the script's docstring and in Q-016. Saved run: [cis-extension-count-results.txt](cis-extension-count-results.txt), version 5.49, one of the two runs. |
| [Figures 1, 3, 6, 7](../manuscript/03-the-privilege-of-evolution.md) and [Figure 8](../manuscript/19-strength-of-the-case-limitations-and-conclusions.md) | [make_figures.py](make_figures.py) · `python analysis/make_figures.py` | Regenerates the five [SVG files](../figures/). The positions in Figure 1 are the authors' schematic. The cells in Figure 8 count the [graded claims](../claims/). Figures 3, 6 and 7 read the numbers of Section 8.1, the headings of Section 16 and the programme of Section 18.1, and the exposure of each published search from `exposure.py`; the script stops if a sentence it reads has moved. Figures 2, 4 and 5 are not drawn: each lacks an input (TODO.md). |

For counts of records, use `python life.py stat`. The document build checks the counts and phrases declared in [EXPECT.json](../manuscript/EXPECT.json). Run the relevant analysis separately before quoting its output. For the theoretical factorisation of the origination rate and its unknown parameters, see [Section 25](../manuscript/25-a-model-of-the-rate.md). The separate functional-memory model and its saved output are indexed under [research branches](../README.md#research-branches).

For the sample behind the third example in Jain et al., Fig. S20C, the [Q-028 provenance check](jain-s20c-provenance.md) gives the original spreadsheet cells, two ENA accessions, file hashes and the limits of the comparison.

The [supporting archive](archive/README.md) contains saved inputs and working tools for this and earlier source checks.

For [Q-032 on mineral surface function](archive/mineral-function/README.md), run `python analysis/archive/mineral-function/compare.py` to reproduce both film-activity ratios from the authors' workbook.

## Re-running the satellite comparison

The five inputs are committed so the comparison can be run offline against the same bytes. The comparison was first performed in an earlier iteration whose analysis package was lost (Section 23.4). It has now been rebuilt from the specification alone — global alignment minimising substitutions and single-nucleotide indels at unit cost, ties broken diagonal first, then gap in the reference, then gap in Ky — and every reported figure came out identical:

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

`error_load.py` is the harness for it. Run with no table, it prints the column schema, the sources to fill it from, and expected aggregates including 50 estimates across 28 entities, the per-class medians, the six values above one error per genome that must all be per-infection rates, and the eleven per-copy measurements whose top two are 1.00 and 0.70.

With a filled table, `python analysis/error_load.py path/to/table.csv` prints the class summaries and reports each implemented check as `ok` or `MISMATCH`. The `unit` column carries the most weight, because Supplement B records that the axis mixes per-copy, per-infection and per-generation rates; it should be filled row by row from the source and never inferred from the class.

## Site selection, version 4.7

`gdzie-szukac-poczatku-2026-11-30.md` — where to direct a first field observation, and the conditions under which the answer would change. Written against version 4.6 and the functional-memory branch; searched 260 research files, the bibliography and the audits.

**Inputs.** Two sheets of the deposit `10.6084/m9.figshare.23907951.v1`, downloaded and checksummed: MD5 `20984e398efb492fe6f0f12c1f18ab65` for S1 and `51613c8772961e2ff4543a31c77bb55a` for S2. The document records the sheet, the columns and the row numbers behind every figure it quotes, so each can be re-read without re-deriving which cell it came from.

**What can be verified from it.** The September 2022 figures in Q-031's table; that the phosphate-to-chloride ratio rose about 2.03 times at LC2 and fell to 0.86 at LC4, which simple dilution would not do; and that the sensor sheet holds 2,942 readings from 13 series over nine days with every September reading from Goodenough.

**What it does not do.** It does not assign any setting a probability of abiogenesis, and it says so. It concerns boundary formation, not heredity. The exposure illustration — 59 independent episodes at a recognition probability of 0.5 to bring the bound on *p* below 0.10 — holds for a defined class of visible transitions at fixed parameters and sets no bound for a class whose detectability is unknown.

## Functional-memory K02 verification

The [K02 report](../research/functional-memory/reports/k02-single-gel-renewal.md) compares relative sinking speed at the last hourly midpoint shared by nine particle trajectories. Run `python research/functional-memory/analysis/fm006/biogel_sinking.py <source-workbook.xlsx>` on the original Alcolombri Source Data 1 linked in that report. The script checks the input checksum. The [independent rerun](../research/functional-memory/analysis/fm006/biogel-sinking-verification.txt) records the source version, command, output and publisher-correction check. It verifies the descriptive comparison, not renewal of a gel's active material. The workbook is downloaded separately and is not modified by the script.

## Functional-memory FM-007 material/function audit

The [FM-007 calculation](../research/functional-memory/analysis/fm007/README.md) reads the original, committed Chung Fig. 2 workbook. Run `python research/functional-memory/analysis/fm007/reanalyse_chung2020.py`. It checks the source hash, recomputes group-level isotope and activity ratios, records the source's dispersion formulas and evaluates a separately labelled conditional old-material illustration. It does not infer a paired trajectory, whole-carrier replacement fraction or natural origin. [Polish results](../research/functional-memory/FM-007-PL.md) and [source audit](../research/functional-memory/SOURCES-FM007.md).
