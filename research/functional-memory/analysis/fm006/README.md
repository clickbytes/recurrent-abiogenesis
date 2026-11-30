# Reproducing the FM-006 reanalysis

From the repository root run the following command. It uses the Python standard library and reads the files in this checkout. Standard output is the complete JSON result.

```sh
python -B research/functional-memory/analysis/fm006/reanalyse.py
```

Compare the parsed output to [results.json](results.json). The script checks the byte count and SHA-256 of each bundled source against the [manifest](source-manifest.json) before computing results. The manifest also identifies the exact externally hosted PDFs and Word supplement used for the transcriptions. The English [research report](../../FM-006.md) and [reading ledger](../../SOURCES-FM006.md) identify the scientific units and the limits of each comparison.

## C09, Machatzke et al.

The original [workbook](sources/machatzke-source.xlsx) is read-only. The versioned [authors' code archive](sources/machatzke-code-v1.0.0.zip) and [run metadata](sources/ena-PRJNA1424544.tsv) are retained for provenance. The recalculation reads figure-source OD600 traces, without running the authors' sequencing code. The unit is the preparation trace. Each condition has three traces. The paper calls them biological replicates of a turbidity measurement. Plate, day and cross-condition pairing cannot be independently reconstructed here. Time points in a trace are repeated measurements.

- **Figure 6a.** The sheet name is `Figure 6 ` (trailing space). Rows 2–42 contain explicit times in B, from 0 to 20 minutes in half-minute increments. C:E, H:J and M:O contain the three G8N14G8, G10A20 and N30 traces respectively. For each threshold, find the first reading strictly below it. Report the previous and current time as the crossing interval. A trace still above at the last observation is right-censored. The event is loss of bulk turbidity by this operational rule. It does not directly measure loss of a molecule or the death of a droplet.
- **Cadence sensitivity.** C:E have continuous readings through row 62. B has no stored time after row 42. For these three G8N14G8 traces only, extending the published 30-second cadence gives a conditional 30-minute endpoint. The primary calculation uses only labelled times. Figure 6b cells T3:T5 display 30 for each trace. Source means that contain capped values cannot be interpreted as means of observed crossing times.
- **Figure 5h.** Sheet `Figure 5`, B3:B43 contains the common time axis used here. AL:AN and AP:AR contain the edge and central ten-adenine traces. We report the first below-threshold reading, together with the sample SD across the three preparations. In particular, BR6 caches 12.1667 from the formula `AVERAGE(11.5,12.5,12.5)`. BT6:BV6 list 12, 11 and 12.5, and BS6 uses those latter numbers with a population-SD formula. We report both sources and compute variability directly from the traces. A difference of one sampling interval can depend on how a crossing is defined.
- **Sequence provenance.** PRJNA1424544 contains pellet, supernatant and reference libraries. The three runs and FASTQ checksums are recorded in the TSV. They are different fractions or reference material, without replicate libraries for each fraction in this deposit. Counts of reads cannot supply the missing temporal or genealogical information.

## K02, Baltar et al.

[baltar-fig4.csv](baltar-fig4.csv) is a **manual digitisation of plotted means**, with one row per surface station visit. Panels A and C cover 10 March and 21 April 2015. Pair the white (in situ) and grey (reduced pH) bars within each visit. Exclude depth profiles B/D and avoid double-counting the surface at station 1. All plotted surface stations in A/C are included. The caption specifies SD and three replicates. Individual fluorescence values were unavailable. The reported between-station SD describes spatial spread of the paired differences. It is distinct from the within-bar SD or an uncertainty on the regional mean.

To repeat the digitisation, render PDF page 6 (page index 5) at 2 pixels per PDF point with PDFium. Crop to pixel box (75, 80, 1150, 760), with the origin at the upper left. Read the tops of each bar away from the central error bar, using the panel-specific 0 and 60 percent gridline rows shown in the CSV. For each bar use `60 × (y_zero − y_bar) / (y_zero − y_sixty)`. The paired difference is the decrease in bar-top y divided by the grid spacing and multiplied by 60. Moving either bar top by one pixel changes its estimate by about 0.23 percentage points. Independent one-pixel displacements of both bar tops in opposite directions change the paired difference by up to 0.46 points with calibration fixed. The reported values are approximate. [Original article, figure 4](https://doi.org/10.1016/j.marchem.2016.05.014)

## K06, mineral transfer

[vinogradoff-S1.csv](vinogradoff-S1.csv) transcribes the DHA row and analytical SD for FO2, FO7 and FO45 in supplementary table S1 (PDF page 4). These columns have formaldehyde and olivine with no added glycolaldehyde. The unflagged uncertainty is from two derivatisations injected twice. These are analytical repeats. Distinct time samples are not a longitudinal reactor series. De Jong's SI §1.3 (page 1) specifies 0.6 mL × 35 mM = 21 µmol for the standard recipient batch. The calculations use the source mean and assume full recovery and zero new production. The resulting volumes describe conditional mass balance. The cited concentration is a working dose. Its minimum effective value remains unknown. [Vinogradoff et al.](https://doi.org/10.1016/j.epsl.2023.118558) · [de Jong et al.](https://doi.org/10.1002/anie.202504659)


The separate [Matreux figure 4 workbook](sources/matreux-fig4.xlsx) stores normalised isoleucine (I) and asparagine (N) in Fig4b!A2:B37. Compute both row-wise ratios and take each maximum over the 36 plotted sections from three repeats. The extrema check direction, not mean treatment effects. Row 14 gives N/I = 0.732187 / 0.0305943. Row 25 gives I/N = 5.40673 / 1.28422. Neither column is DHA. [Article and figure caption](https://doi.org/10.1038/s41586-024-07193-7)
