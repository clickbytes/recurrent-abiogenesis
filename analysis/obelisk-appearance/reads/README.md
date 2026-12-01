# Reads of Obelisk-alpha counted in four runs

Inputs and the saved result of `analysis/obelisk_read_count.py`. Run from the repository root:

```sh
python analysis/obelisk_read_count.py
python analysis/obelisk_read_count.py --self-test
```

**What was fetched.** The eight read files of four runs of BioProject PRJNA398089, from `https://ftp.sra.ebi.ac.uk/vol1/fastq/SRR594/`, on 1 December 2026, 2.68 GB in all. `files.tsv` gives the size and MD5 of each as fetched beside the archive's own record, and they agree for all eight. The files themselves are not kept here.

**How the reads were kept.** The reference is the record `Obelisk_000001_000001_000001 alpha full_nt`, 1167 nt, in `alpha_sanguinis.fa` (from `Obelisk_MS_Oct2024/revisions/alpha_sanguinis.fa` in the deposit purl.stanford.edu/wb363nt3637, fetched 1 December 2026, as received, SHA-256 `3e2db39a50e56e3d842d665711e8a5d6cd4ddfe2f8d2b1151d12fa809eb33128`). Its 31-mers on both strands of the circle, 2334 of them, were written one per line to a file of seeds, and for each read file:

```sh
gzip -dc RUN_M.fastq.gz | grep -B1 -F -f seeds.txt > matching/RUN_M.txt
```

So `matching/RUN_M.txt` holds every read whose sequence contains at least one exact 31-mer of the element, with its header line, groups separated by a line of two hyphens. The script rebuilds the seeds from the reference and checks every kept read against them again.

| File | SHA-256 |
| --- | --- |
| `matching/SRR5949120_1.txt` | `cff4cea9366878848fe142718dd03cee11a27502e53080e981f142a8387043c7` |
| `matching/SRR5949120_2.txt` | `164cd28bdfc80cdb66dfcae97086fe6a6e3033a82fb5b68d2fa335e558486511` |
| `matching/SRR5949435_1.txt` | `7bad64182b553a96b3414c4743085e4ca866e395fe51b318a2cdc2f7b82b262d` |
| `matching/SRR5949435_2.txt` | `76c8d4f043f036eed4b6ef20590cb44210987c0e1e8e959cbe2e4c3b5b2e4f03` |
| `matching/SRR5949222_1.txt` | `bda5d64e78ba28d3da3da99399b0f9bf1ac2d984c88d6babb1267191fc6aaa23` |
| `matching/SRR5949222_2.txt` | `fb6f3147554f795d759f37305ce62d98a1baaa7c67605f7e642828ba6bccbbdb` |
| `matching/SRR5949148_1.txt` | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` |
| `matching/SRR5949148_2.txt` | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` |

**What this can and cannot show.** An exact 31-mer is a strict test: a read with a variant every thirty bases is missed, so each count is a floor. In the two positive runs it finds 46 and 11 fragments where the survey's table implies about 49 and about 13, which is how close the floor sits. The script cannot check that the extraction kept every matching read; that step ran outside it, on files too large to commit, and is recorded above so that it can be repeated. One failure of the fetch is recorded too: a file resumed while an earlier download of it was still writing came out 229,376 bytes too long with a wrong MD5, and was fetched again whole.
