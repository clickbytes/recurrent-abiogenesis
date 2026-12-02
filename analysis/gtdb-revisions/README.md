# Divisions and unions when the taxonomy of bacteria was rebuilt from genomes

Input and saved run for the last step of question Q-037.

## Input

One file of the first release, number 80, of the Genome Taxonomy Database, fetched on 2 December 2026 and not committed:

| Address | Bytes | SHA-256 |
| --- | --- | --- |
| `https://data.gtdb.ecogenomic.org/releases/release80/80.0/bac_metadata_r80.tsv` | 115,122,674 | `b72e2060dfdb35ff88e8942299cc890661fecdc0376c3035c995825917f377e1` |

It has a row for each of 94,759 genomes. Two of its columns are read: `ncbi_taxonomy`, the taxonomy the genome carried at NCBI, and `gtdb_taxonomy`, the one the database gives it.

    python analysis/gtdb_revisions.py FILE.tsv     the count
    python analysis/gtdb_revisions.py --self-test  ten constructed cases, labelled as such

## Saved run

`results.txt`. The design, the floor and the reading rule were written and committed as version 5.154, before the file was fetched, and question Q-037 holds them with the prediction. Everything in the run below the line that says so was added after the result had been seen and is not part of the test.

## What can and cannot be checked from it

The count of the test: 117 taxa divided and 114 joined over four ranks. That the floor fixed beforehand cannot see a taxon joined from many small ones, which a second rule, added afterwards, can. Not checked here: whether the taxonomy at NCBI is a taxonomy by phenotype, which it is only in part.
