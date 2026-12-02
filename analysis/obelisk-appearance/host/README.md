# Organisms per sample, for the question of whether the element or its host appears

Inputs of `analysis/obelisk_cooccurrence.py` (question Q-017). Both are public tables of the cohort of BioProject PRJNA398089, fetched on 2 December 2026 from the cohort's own distribution, `https://g-227ca.190ebd.75bc.data.globus.org/ibdmdb/`.

| File | What it is | SHA-256 |
| --- | --- | --- |
| `taxonomic_profiles.tsv.gz` | `products/HMP2/MGX/2018-05-04/taxonomic_profiles.tsv.gz`, as fetched: the relative abundance of each organism in each of 1,638 metagenomes, as the cohort's own pipeline (MetaPhlAn2) gave it; 572 rows are species | `5728531a6a1236371be6795b1da84ff5f6dd029035179d24d3c3be72d814e72c` |
| `metadata_reduced.tsv` | six of the 490 columns of `metadata/hmp2_metadata_2018-08-20.csv` (9,074,342 bytes; SHA-256 `656b7bd97660ddb875548805e30bede31f2d1208293f7170d2d5755e33862ec9`), every row: which metagenome and which metatranscriptome are of one stool sample. Written by `python analysis/obelisk_cooccurrence.py --reduce FILE`; the full file is not kept | `c597037a24231d8e3f9a2c5fbf3b30207ffefb09981a4cf4f71a749b406784f6` |

**What was looked at before the prediction of version 5.103 was written:** the names of the columns, the number of rows of each kind, and how many metatranscriptome runs have a metagenome of the same sample in the table (742 of 762). No abundance was read.

**What these tables are not.** They are the cohort's own processing and were not recomputed here. An organism is in the table only if the method's marker database knows it and the sample holds enough of it. And a metagenome and a metatranscriptome with one sample name are taken to be of one stool sample, on the metadata's word.
