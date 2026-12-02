# Known viroids, for the calibration of how often a hidden lineage still has a relative

Input of `analysis/relatedness_calibration.py` (question Q-049, its third step).

| File | What it is | SHA-256 |
| --- | --- | --- |
| `viroids.tsv.gz` | every record of the NCBI nucleotide database whose organism lies in the family *Pospiviroidae* (8,505 records) or *Avsunviroidae* (8,212) and whose length is 200 to 500 nucleotides, fetched through NCBI E-utilities on 2 December 2026: accession, family, the organism as the record's summary names it, length, sequence | `d644b3d110568731d5d6794d640e3327b10b5a07acf3996399ead52fefe0e00a` |

Fetched by `python analysis/relatedness_calibration.py --fetch`, which asks for `"FAMILY"[Organism] AND 200:500[SLEN]`. The database changes; the file is what it held that day.

**What was looked at before the prediction of version 5.110 was written:** the number of records in each family, and that they carry 87 different names of organism. No sequence was compared with any other.

**What the file is not.** A species here is the name a depositor or a curator gave a record. Records of one viroid sampled a thousand times and of another sampled five times stand side by side, which is why the calibration asks species and not records.
