## 9. Method, data and record

**Sources and units.** Q-036 identifies a primary source and a figure, table or results passage for each of the 16 cases. Six originally drawn from the second manuscript were checked against their primary texts, then against available supplements and the lake-study spreadsheets. For cases 09 and 14 the main texts are archived in `sources/fulltext/`. The case 09 estimate uses Supplementary Table 3. No individual trajectory links the sampled aliquots.

**Reproduction.** Case 09's published constants reproduce the saved turnover calculation. For case 14, the workbooks and maps in Dryad version 422652 reproduced the three-FR report, the 16-series comparison, the ceiling calculation and the pre-feeding analysis. The six FR workbooks held locally match the download. Q-036 records the commands, workbook checksums and scope of each comparison. Only FR2 provides the adjustment for the recipient's pre-feeding turbidity. The material composition itself was not held fixed.

**Programs.** `analysis/vesicle_memory.py` computes the resemblance of wells by transfers back, for one series or for all sixteen, the ceiling, and the path through the carried reading; `analysis/droplet_turnover.py` computes the turnover of the droplets. Both run on the standard library of Python, both have a self-test on constructed cases, and their saved outputs are beside them. The guide `analysis/README.md` gives the command and the input of each.

**The order of the work.** Each prediction was written into the record and committed before the data it concerns were read, and each result was written beside it, whichever way it came out. What was worked out after a result was seen is marked exploratory where it stands. The programs were run on constructed data, where the answer is known, before they were run on the deposit.

**The record.** Question Q-036 of the compendium holds every pass in the order it was made, including what went wrong: a first reading of the spreadsheets that took the wrong columns, a claim withdrawn, a lead withdrawn. The tables of this document are set from that record by the build.

**What is lacking.** `EVIDENCE_GAPS.md`, generated from the records, lists what the case does not show, the work never performed, the sources not read in full, and every way in which a result used here may be inexact.
