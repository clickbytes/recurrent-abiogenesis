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
| `lp_SNPs.vcf` | The survey's variant calls for the element in this cohort: 59 called sites, 29 runs, with depth by run | `Obelisk_MS_Oct2024/revisions/Lloyd_price_VCF_072424.tar.gz` in the same deposit (archive SHA-256 `a6a9e2c1dc5d33d24a4ad16337445d227b0a7e462c8f133e866f965c93532e37`), fetched 1 December 2026, as received | `738e757c4e4b98fd1f1ded1e7f31813f5ec3ff01d7955275e5a9195a9746f0be` |
| `reads/` | Reads of the element counted in four runs: the reference, the checksums of the read files, and every matching read. Read by `analysis/obelisk_read_count.py`, whose counts this script takes | see [reads/README.md](reads/README.md) | |
| `results.txt` | The output of the script on these inputs | generated | |

The donor of a run is read from its sample alias (`M2077C2_MTX` is donor 2077, visit 2). The script asserts that donor and date agree between the two files for every listed run.

**What the inputs do not contain.** The content of Obelisk-alpha is given only for the 43 listed runs of seven donors. For the other 97 donors the script takes it to be zero in every sample, on the survey's statement that seven donors yielded reads of the element; that is not recomputed. Four runs of the seven listed donors are in the archive and not in the table; their content is unknown and they are left out. No measured detection floor exists for any of these samples: "calibrated" here means only that the earlier sample had enough reads for a Poisson probability of 0.95 of at least one read.

**What the cross-check shows.** The deposit's per-donor summary is not reproduced by its per-sample sheet for any of the seven donors. Its read totals differ from the archive's by up to a fifth, so it was computed on other counts, and after scaling for that the means agree for four donors and differ for three. For donor 3034, one of the two first detections, the summary gives a mean of 3 reads per sample where one positive sample among six implies about 2. A content of 0 in the per-sample sheet may therefore be a small count and not an absence. Nothing here can tell; counting reads in the runs themselves can, and Q-001 states that test and its prediction.

**What the variant file shows (version 5.17).** Its 29 runs are the 28 the table gives as positive and one the table gives as 0: SRR5950426, donor 2068, 5 October 2015, with depth at 27 of the 59 called sites and at most 4. The three positive runs with the fewest reads by the table, about 12 to 13 each, have depth at 34 to 49 sites and at most 4 to 6. So that run held reads of the element, and the script counts it as present with its content unknown. The other 14 runs the table gives as 0 are not in the variant file. What put a run into that file is not stated, so their absence from it does not show they held no reads.

**An archive that holds names and no content.** `Obelisk_MS_Oct2024/revisions/Obelisk_MS_data_1_Jan2024.tar.gz` in the same deposit (SHA-256 `831ba56b2945b7027760a52e336bde0c85fddc8dd61ce6ab577bae7fb1605202`, fetched 1 December 2026) unpacks to 5,867 files of zero bytes and one with content. Among the empty ones are the working files for this cohort that would say which runs were searched and at what depth: `Lloyd-Price_used.SRAs`, `Lloyd-Price.otu`, `average.depth`. The deposit's listing puts the full copies inside `preprint/figure_1_110723.tar.gz`, which is 216 GB and was not fetched.

**What the reads show (version 5.18).** Of the table's fifteen zeros, three have now been examined against other evidence, and two held reads of the element: SRR5950426 by the variant file, and SRR5949222 by counting, with two fragments. The third, SRR5949148, is empty. The other twelve are untested, and the one return and the three losses the script reports rest on three of them.

**What three more runs show (version 5.20).** Six of the table's fifteen zeros are now examined and three held reads. SRR5949284, the zero on which a loss and a return in donor 2025 both rested, holds nine fragments, so that donor carried the element in all three of its samples. SRR5949586 and SRR5950377 hold none. One appearance and two losses remain, and each of the three rests on a zero that was counted and found empty.
