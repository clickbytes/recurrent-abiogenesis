# Reads of a second obelisk, delta, in ten runs

Inputs of `analysis/obelisk_delta_count.py`. Run from the repository root:

```sh
python analysis/obelisk_delta_count.py
python analysis/obelisk_delta_count.py --self-test
```

**The element.** Cluster `000005` of the survey's table of clustered obelisks, which the table names delta: seven sequences of 785 nucleotides, held in `analysis/calibration/obelisks.tsv.gz` (source and checksum in that folder's README). The seeds are the 31-mers of all seven, on both strands of each circle, 2,748 of them.

**The runs.** The ten metatranscriptomes of donors 4016 and 4022 of BioProject PRJNA398089, the two donors in whom the survey assembled the element (question Q-001, version 5.118).

**How the reads are kept.** By `python analysis/obelisk_fetch_count.py --element delta --work DIR RUN ...`, which fetches each read file whole from `https://ftp.sra.ebi.ac.uk/vol1/fastq/`, compares its MD5 with the archive's, keeps every read that holds an exact 31-mer of the element in `matching/RUN_M.txt` with its header line, and deletes the read file. `files.tsv` gives size and MD5 of each file as fetched, beside the archive's.

~~**Nothing had been fetched when this was written,** on 2 December 2026: the design and what is expected are in Q-001 under version 5.119.~~ The result is in Q-001 under version 5.122.

**What was fetched.** Nineteen read files of the ten runs, 5.80 GB, on 2 December 2026, by `python analysis/obelisk_fetch_count.py --element delta --work DIR` with the ten runs named in `analysis/obelisk_delta_count.py`. `files.tsv` gives size and MD5 of each as fetched beside the archive's own, and they agree for all nineteen. Thirteen attempts ended short or were refused by the archive and were repeated whole, never resumed. One run, SRR5949389, has a single read file in the archive and is counted on it. The read files are not kept here; the reads that hold a 31-mer of the element are, in `matching/`, and `results.txt` is the saved run.

**Added in version 5.123.** `batch.tsv` is five columns of the cohort's metadata table, `metadata/hmp2_metadata_2018-08-20.csv` at `https://g-227ca.190ebd.75bc.data.globus.org/ibdmdb/` (9,074,342 bytes, SHA-256 `656b7bd97660ddb875548805e30bede31f2d1208293f7170d2d5755e33862ec9`, fetched again on 2 December 2026): for each of its 835 metatranscriptome rows the sample, the participant, the laboratory's identifier, the date the sample was received and the number of the order it was processed under. Written by `python analysis/obelisk_delta_count.py --reduce-batch FILE.csv`; its SHA-256 is `6b8b76c6f649590d3a02c7ed1ae81d6463c2b6ee656c239371a44572255862a8`. `neighbours.tsv`, written by `--batch`, names the other donors' samples received on the same date under the same order as the sample of the appearance.

**Added in version 5.125.** Ten read files of five further runs, 2.26 GB, fetched on 2 December 2026 by the same command: the other donors' samples received on the date of the appearance, named in `neighbours.tsv`. `files.tsv` now holds 29 rows and all agree with the archive's size and MD5; one attempt ended short and was repeated whole. None of the ten holds a read with a 31-mer of the element, so their kept files are empty. `batch-results.txt` and `identity-results.txt` are the saved runs of `--batch` and `--identity`.

| File | SHA-256 |
| --- | --- |
| `matching/SRR5949414_1.txt` | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` |
| `matching/SRR5949414_2.txt` | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` |
| `matching/SRR5949420_1.txt` | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` |
| `matching/SRR5949420_2.txt` | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` |
| `matching/SRR5949421_1.txt` | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` |
| `matching/SRR5949421_2.txt` | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` |
| `matching/SRR5949606_1.txt` | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` |
| `matching/SRR5949606_2.txt` | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` |
| `matching/SRR5949607_1.txt` | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` |
| `matching/SRR5949607_2.txt` | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` |
| `matching/SRR5949168_1.txt` | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` |
| `matching/SRR5949168_2.txt` | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` |
| `matching/SRR5949183_1.txt` | `32ddb95f64992b9ae08a3bed14c10a5bd06199a8246d5fe27f28f1d76d43c779` |
| `matching/SRR5949183_2.txt` | `0db63cdf4e0f361c1355e1640f5eee3a992c221b67bccb5f23565fcd6236915d` |
| `matching/SRR5949244_1.txt` | `60c75c3be8cebde8339148d612e2f41d6b2f33973bce46a090228c5866af1063` |
| `matching/SRR5949244_2.txt` | `fb5babc324d02cf228e9dfb64702b0b3e8e8d6bed14c76deaf998dec7c6d7f10` |
| `matching/SRR5949306_1.txt` | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` |
| `matching/SRR5949306_2.txt` | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` |
| `matching/SRR5949345_1.txt` | `39f54260c2dd1781be1737d0a3975791397161cabab0a65a02b6be0cb6afe7b2` |
| `matching/SRR5949345_2.txt` | `16fe88d14db911a12ed81b8e3d2109c0e555d50386419c827c49f03d58ca30e0` |
| `matching/SRR5949365_1.txt` | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` |
| `matching/SRR5949365_2.txt` | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` |
| `matching/SRR5949389_1.txt` | `96a680decb89eb1d78f2ecc72ea5d2db01c6a969413186a72c8808ff9e36ae95` |
| `matching/SRR5949418_1.txt` | `a33f265f7c43633aec9cf38ff5a35704d3db27886adfa092426509eebb6a863b` |
| `matching/SRR5949418_2.txt` | `d7b2be10584040c0efc1d127e52be00f72ee452ec8c7220bc10c4c2cc957ff2c` |
| `matching/SRR5949419_1.txt` | `ef3d1e61212502796e035563c09e27de0cda632aae4d898fa68db7fc07a10dc1` |
| `matching/SRR5949419_2.txt` | `9a58aad99b882175e76aa6179586f0c667d495303764d3e55e7dd97c019affcc` |
| `matching/SRR5949451_1.txt` | `59c9d8dc7001f402e925c8605f8c347b488c74d221d0f9f6c00faf4728f7f22d` |
| `matching/SRR5949451_2.txt` | `6515425e634bb0bc77bbf22a17b593481609037518393d9946df8b9360038339` |
