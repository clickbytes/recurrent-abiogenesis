# Reads of Obelisk-alpha counted in 47 runs

Inputs and the saved result of `analysis/obelisk_read_count.py`. Run from the repository root:

```sh
python analysis/obelisk_read_count.py
python analysis/obelisk_read_count.py --self-test
```

**What was fetched.** The fourteen read files of seven runs of BioProject PRJNA398089, from `https://ftp.sra.ebi.ac.uk/vol1/fastq/`, on 1 December 2026, 5.38 GB in all: four runs for the test of version 5.18 and three for the test of version 5.20. `files.tsv` gives the size and MD5 of each as fetched beside the archive's own record, and they agree for all fourteen. The files themselves are not kept here.

**Added in version 5.97.** Seventy-five further read files of forty runs of the same BioProject, 36.23 GB, fetched on 1 and 2 December 2026 by `analysis/obelisk_fetch_count.py`: the ten zeros of the survey's table not yet counted, and the deepest run of each of thirty donors the table does not list (the predictions of versions 5.79 and 5.94 in question Q-001). `files.tsv` now holds 89 rows, and size and MD5 agree with the archive's for all of them. **Five runs are counted on one read file**, and `analysis/obelisk_read_count.py` names them with the reason: four have a single file in the archive (SRR5949424, SRR5949378, SRR5950339, SRR5950451); for the fifth, SRR5950270, the archive lists a second read file with its size and checksum, and its address returns an empty directory by HTTPS and no file by FTP.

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
| `matching/SRR5949284_1.txt` | `216dc812a6896621e89761b4e07bd9cdd371797aff3e8fc5dc4366d57e08e9c6` |
| `matching/SRR5949284_2.txt` | `b4f5bff99a03c715b18f57815817f8c8161383db7e65cb73865784cbbb379ba8` |
| `matching/SRR5949586_1.txt` | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` |
| `matching/SRR5949586_2.txt` | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` |
| `matching/SRR5950377_1.txt` | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` |
| `matching/SRR5950377_2.txt` | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` |
| `matching/SRR5950426_1.txt` | `246372018fcc8c178314610a3245c61f8ef442795da405f934f56bb853a97766` |
| `matching/SRR5950426_2.txt` | `64ae72cd90082c04414fbc11b85a8646533c0b9aed9cad6861f54fcf7c16e036` |
| `matching/SRR5950375_1.txt` | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` |
| `matching/SRR5950375_2.txt` | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` |
| `matching/SRR5950383_1.txt` | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` |
| `matching/SRR5950383_2.txt` | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` |
| `matching/SRR5963925_1.txt` | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` |
| `matching/SRR5963925_2.txt` | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` |
| `matching/SRR5950464_1.txt` | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` |
| `matching/SRR5950464_2.txt` | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` |
| `matching/SRR5950281_1.txt` | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` |
| `matching/SRR5950281_2.txt` | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` |
| `matching/SRR5950429_1.txt` | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` |
| `matching/SRR5950429_2.txt` | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` |
| `matching/SRR5949267_1.txt` | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` |
| `matching/SRR5949267_2.txt` | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` |
| `matching/SRR5950332_1.txt` | `a214484294949aa9ef8df19fb12034c4f16811862abb7bd01a211eb98aa783a5` |
| `matching/SRR5950332_2.txt` | `7c94eb30e705417e435a5596e53a86272b0da8c7660edc452e8a6076e172143d` |
| `matching/SRR5950460_1.txt` | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` |
| `matching/SRR5950460_2.txt` | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` |
| `matching/SRR5950270_1.txt` | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` |
| `matching/SRR5949424_1.txt` | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` |
| `matching/SRR5950295_1.txt` | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` |
| `matching/SRR5950295_2.txt` | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` |
| `matching/SRR5949484_1.txt` | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` |
| `matching/SRR5949484_2.txt` | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` |
| `matching/SRR5949159_1.txt` | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` |
| `matching/SRR5949159_2.txt` | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` |
| `matching/SRR5950289_1.txt` | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` |
| `matching/SRR5950289_2.txt` | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` |
| `matching/SRR5949417_1.txt` | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` |
| `matching/SRR5949417_2.txt` | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` |
| `matching/SRR5949130_1.txt` | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` |
| `matching/SRR5949130_2.txt` | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` |
| `matching/SRR5950321_1.txt` | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` |
| `matching/SRR5950321_2.txt` | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` |
| `matching/SRR5949470_1.txt` | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` |
| `matching/SRR5949470_2.txt` | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` |
| `matching/SRR5950445_1.txt` | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` |
| `matching/SRR5950445_2.txt` | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` |
| `matching/SRR5950366_1.txt` | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` |
| `matching/SRR5950366_2.txt` | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` |
| `matching/SRR5949410_1.txt` | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` |
| `matching/SRR5949410_2.txt` | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` |
| `matching/SRR5949243_1.txt` | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` |
| `matching/SRR5949243_2.txt` | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` |
| `matching/SRR5949382_1.txt` | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` |
| `matching/SRR5949382_2.txt` | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` |
| `matching/SRR5950451_1.txt` | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` |
| `matching/SRR5949502_1.txt` | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` |
| `matching/SRR5949502_2.txt` | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` |
| `matching/SRR5949539_1.txt` | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` |
| `matching/SRR5949539_2.txt` | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` |
| `matching/SRR5950327_1.txt` | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` |
| `matching/SRR5950327_2.txt` | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` |
| `matching/SRR5949328_1.txt` | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` |
| `matching/SRR5949328_2.txt` | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` |
| `matching/SRR5950339_1.txt` | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` |
| `matching/SRR5950458_1.txt` | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` |
| `matching/SRR5950458_2.txt` | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` |
| `matching/SRR5949378_1.txt` | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` |
| `matching/SRR5949278_1.txt` | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` |
| `matching/SRR5949278_2.txt` | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` |
| `matching/SRR5950318_1.txt` | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` |
| `matching/SRR5950318_2.txt` | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` |
| `matching/SRR5949286_1.txt` | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` |
| `matching/SRR5949286_2.txt` | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` |
| `matching/SRR5949295_1.txt` | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` |
| `matching/SRR5949295_2.txt` | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` |
| `matching/SRR5950387_1.txt` | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` |
| `matching/SRR5950387_2.txt` | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` |
| `matching/SRR5949156_1.txt` | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` |
| `matching/SRR5949156_2.txt` | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` |
| `matching/SRR5949341_1.txt` | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` |
| `matching/SRR5949341_2.txt` | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` |

**What this can and cannot show.** An exact 31-mer is a strict test: a read with a variant every thirty bases is missed, so each count is a floor. In the two positive runs it finds 46 and 11 fragments where the survey's table implies about 49 and about 13, which is how close the floor sits. The script cannot check that the extraction kept every matching read; that step ran outside it, on files too large to commit, and is recorded above so that it can be repeated.

**How the fetch failed, and what was done.** A download that stalled and was resumed gave a file of the right size and a wrong MD5: once in the first test and for five files of six in the second. Every file used was then fetched whole in one piece and its MD5 compared with the archive's before anything was read from it. In the fetch of version 5.97 seven downloads went wrong: four ended short of the archive's size with no error raised, one came at the full size with an MD5 that was not the archive's, and two failed with an error. Each was fetched again whole. The second file of SRR5950270 was asked for eight times and each time a page of 797 bytes came in its place.
