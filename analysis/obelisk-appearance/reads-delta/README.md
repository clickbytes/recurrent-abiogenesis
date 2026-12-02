# Reads of a second obelisk, delta, in ten runs

Inputs of `analysis/obelisk_delta_count.py`. Run from the repository root:

```sh
python analysis/obelisk_delta_count.py
python analysis/obelisk_delta_count.py --self-test
```

**The element.** Cluster `000005` of the survey's table of clustered obelisks, which the table names delta: seven sequences of 785 nucleotides, held in `analysis/calibration/obelisks.tsv.gz` (source and checksum in that folder's README). The seeds are the 31-mers of all seven, on both strands of each circle, 2,748 of them.

**The runs.** The ten metatranscriptomes of donors 4016 and 4022 of BioProject PRJNA398089, the two donors in whom the survey assembled the element (question Q-001, version 5.118).

**How the reads are kept.** By `python analysis/obelisk_fetch_count.py --element delta --work DIR RUN ...`, which fetches each read file whole from `https://ftp.sra.ebi.ac.uk/vol1/fastq/`, compares its MD5 with the archive's, keeps every read that holds an exact 31-mer of the element in `matching/RUN_M.txt` with its header line, and deletes the read file. `files.tsv` gives size and MD5 of each file as fetched, beside the archive's.

**Nothing had been fetched when this was written,** on 2 December 2026: the design and what is expected are in Q-001 under version 5.119.
