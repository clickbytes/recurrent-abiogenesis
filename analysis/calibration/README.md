# Known viroids, for the calibration of how often a hidden lineage still has a relative

Input of `analysis/relatedness_calibration.py` (question Q-049, its third step).

| File | What it is | SHA-256 |
| --- | --- | --- |
| `viroids.tsv.gz` | every record of the NCBI nucleotide database whose organism lies in the family *Pospiviroidae* (8,505 records) or *Avsunviroidae* (8,212) and whose length is 200 to 500 nucleotides, fetched through NCBI E-utilities on 2 December 2026: accession, family, the organism as the record's summary names it, length, sequence | `d644b3d110568731d5d6794d640e3327b10b5a07acf3996399ead52fefe0e00a` |

Fetched by `python analysis/relatedness_calibration.py --fetch`, which asks for `"FAMILY"[Organism] AND 200:500[SLEN]`. The database changes; the file is what it held that day.

**What was looked at before the prediction of version 5.110 was written:** the number of records in each family, and that they carry 87 different names of organism. No sequence was compared with any other.

**What the file is not.** A species here is the name a depositor or a curator gave a record. Records of one viroid sampled a thousand times and of another sampled five times stand side by side, which is why the calibration asks species and not records.

## The obelisks, for the same calibration on the class a cohort of people would catalogue (version 5.114)

| File | What it is | SHA-256 |
| --- | --- | --- |
| `obelisks.tsv.gz` | four columns of `Supplementary_table_1_stringent_Obelisk_clustering_011724.tsv`, every row: the identifier, the name, the member's identity to the centroids of its two clusters as the survey gives it, and the sequence. The table is in `Obelisk_MS_Oct2024/preprint/Clustered_Obelisks.tar.gz` of the deposit purl.stanford.edu/wb363nt3637 (3,719,160 bytes, SHA-256 `c0cbbe44d118374769f4500019dcfb7ffcb63502105c8dc346019bd6c9fc3a9a`, fetched 2 December 2026). Written by `python analysis/relatedness_calibration.py --reduce-obelisks ARCHIVE` | `ed330092ae0fe537d16f113c0c79a6e35b5ea77a94929739a766dd62daee695b` |

The identifier names two clusters: its first number is the member's cluster at 80 percent identity, and its first two numbers its cluster at 95 percent. Both clusterings are the survey's own and were made before this project asked anything of them.

**What was looked at before the prediction of version 5.114 was written:** the names of the columns; that there are 7,202 obelisks in 1,744 clusters at 80 percent and 2,158 at 95 percent; that 774 clusters at 80 percent have one member and 369 have five or more; and that the sequences are 700 to 1,740 nucleotides, 1,002 at the median. No sequence was compared with any other.

## Where each obelisk was assembled, for a first catalogue of the class in a cohort (version 5.117)

| File | What it is | SHA-256 |
| --- | --- | --- |
| `obelisk_runs.tsv.gz` | two columns of the same table of the same archive, every row: the identifier, and the survey's `experiment_ID`, which names the run the obelisk was assembled from. Written by `python analysis/obelisk_catalogue.py --reduce-runs ARCHIVE` | `d56d67c2ecc41e3ec6a634dccdf37166a1d03677208ad74117b37076604af27e` |

**What was looked at before the prediction of version 5.117 was written:** the first three values of that column, which are of Obelisk-alpha in runs of two donors of the cohort of Q-001; the shapes of its values, of which 6,281 begin `circle_SRR`, 810 `circle_ERR`, 20 `circle_DRR`, ten `hGMB_` with a donor and a run, and 48 name no run; and that the survey's wider table of 14,235 has clusters numbered apart from these and is not used. The column was not joined to the cohort's runs.
