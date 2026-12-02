## 9. Method, data and record

**Sources read.** The two papers behind the measured rows were read from the beginning of the main text to its end, from the copies NCBI E-utilities returned, which are kept: `sources/fulltext/sokolskyi2026-PMC13325874.xml` (Sokolskyi and Baum 2026, doi 10.1021/acs.langmuir.6c00275) and `sources/fulltext/tenasolsona2018-PMC5966463.xml` (Tena-Solsona and others 2018, doi 10.1038/s41467-018-04488-y). Neither supplement was read, beyond one table of the second. Every quotation in Sections 1, 3 and 4 was compared by script with those texts. The other rows of the table of Section 2 rest on entries of the compendium's index of objects, each with its mark, or on the author's second manuscript, as the table says row by row.

**Data.** The vesicle readings and transfer maps are the spreadsheets deposited at Dryad, doi 10.5061/dryad.fbg79cp99, version 422652. They are not kept in the repository; a rerun needs the archive to serve that version. The droplet paper's data are not deposited, and the calculation of Section 3.2 uses the constants of its Supplementary Table 3, whose lines are kept in `sources/fulltext/`.

**Programs.** `analysis/vesicle_memory.py` computes the resemblance of wells by transfers back, for one series or for all sixteen, the ceiling, and the path through the carried reading; `analysis/droplet_turnover.py` computes the turnover of the droplets. Both run on the standard library of Python, both have a self-test on constructed cases, and their saved outputs are beside them. The guide `analysis/README.md` gives the command and the input of each.

**The order of the work.** Each prediction was written into the record and committed before the data it concerns were read, and each result was written beside it, whichever way it came out. What was worked out after a result was seen is marked exploratory where it stands. The programs were run on constructed data, where the answer is known, before they were run on the deposit.

**The record.** Question Q-036 of the compendium holds every pass in the order it was made, including what went wrong: a first reading of the spreadsheets that took the wrong columns, a claim withdrawn, a lead withdrawn. The tables of this document are set from that record by the build.

**What is lacking.** `EVIDENCE_GAPS.md`, generated from the records, lists what the case does not show, the work never performed, the sources not read in full, and every way in which a result used here may be inexact.
