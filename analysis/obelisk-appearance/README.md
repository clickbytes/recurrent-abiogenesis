# First detections of Obelisk-alpha in one cohort

Inputs and the saved result of `analysis/obelisk_appearance.py`, which answers the narrowed form of Q-001. Run from the repository root:

```sh
python analysis/obelisk_appearance.py
python analysis/obelisk_appearance.py --self-test
```

| File | What it is | Source | SHA-256 |
| --- | --- | --- | --- |
| `alpha_by_run.tsv` | Sheet 1 of Supplementary Table 1 of the Obelisk survey: for seven donors, the relative content of Obelisk-alpha in each listed metatranscriptome, with its date. 43 runs | `Obelisk_MS_Oct2024/revisions/submission/tables.tar.gz` in the public deposit purl.stanford.edu/wb363nt3637 (archive SHA-256 `aed27978448545448cde29fb9bf3f36ba80bc4d6c266567a404d60cb18e1eb79`), fetched 1 December 2026. Blank lines removed; nothing else changed | `2cad2cfe9710f33f9fc25d54a239ef223834f81a761c963ca1aa1277362aefb7` |
| `ena_read_run.tsv` | The run table of BioProject PRJNA398089: run, sample, alias, library source and strategy, read count, base count, collection date, for 2979 runs of which 762 are metatranscriptomes | ENA portal API, `filereport?accession=PRJNA398089&result=read_run`, fetched 1 December 2026, as received | `5db321869adf849a25ab4e7e22ec396ce8f4c568ee8a0b2e9908d3662437e1f0` |
| `reads_by_donor.tsv` | Sheet 2 of the same supplementary table: per donor, the mean and deviation of reads of the element and of all reads, in RNA and in DNA. 17 rows, 7 of them this cohort. Used only for the cross-check | the same archive, fetched 1 December 2026. Blank lines removed; nothing else changed | `54089d022f6a840fa4e30e6cf47fb904b15bb49f86468fea46623791053b5a37` |
| `results.txt` | The output of the script on these inputs | generated | |

The donor of a run is read from its sample alias (`M2077C2_MTX` is donor 2077, visit 2). The script asserts that donor and date agree between the two files for every listed run.

**What the inputs do not contain.** The content of Obelisk-alpha is given only for the 43 listed runs of seven donors. For the other 97 donors the script takes it to be zero in every sample, on the survey's statement that seven donors yielded reads of the element; that is not recomputed. Four runs of the seven listed donors are in the archive and not in the table; their content is unknown and they are left out. No measured detection floor exists for any of these samples: "calibrated" here means only that the earlier sample had enough reads for a Poisson probability of 0.95 of at least one read.

**What the cross-check shows.** The deposit's per-donor summary is not reproduced by its per-sample sheet for any of the seven donors. Its read totals differ from the archive's by up to a fifth, so it was computed on other counts, and after scaling for that the means agree for four donors and differ for three. For donor 3034, one of the two first detections, the summary gives a mean of 3 reads per sample where one positive sample among six implies about 2. A content of 0 in the per-sample sheet may therefore be a small count and not an absence. Nothing here can tell; counting reads in the runs themselves can, and Q-001 states that test and its prediction.
