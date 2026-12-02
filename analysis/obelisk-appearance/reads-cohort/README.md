# Q-001 cohort read count

The design and predictions C1–C6 are in [Q-001, version 5.180](../../../questions/Q-001.md). This is a read count for two named elements across the 762 metatranscriptomes of 104 donors, not a calibrated measurement of new lineages. **All 762 runs verified on 2 December 2026.** The [manifest](files.tsv) binds 768 retained files to their SHA-256 digests. The [per-run tally](by_run.tsv) covers 104 donors and the [registered results](results.txt) include C1–C6 and the same-date sensitivity. The independent replay matched all 3,048 fragment-count cells and every digest. What a first detection in this tally is worth, with the time at risk as denominator, is in [followup.txt](followup.txt), written by `python analysis/obelisk_cohort_followup.py --write` from `by_run.tsv` alone.

The first complete pass verified 731 runs. The other 31 had a retained-file modification time later than their completion marker by more than the permitted tolerance. A fresh acquisition of those 31 passed the original checks. The final Windows receipts and markers are under `D:/Git/life/external/cohort-recovery-1`. The retained files are under the integration checkout's `analysis/obelisk-appearance/reads-cohort/matching/`. Public run accessions and the frozen inventory below allow reconstruction.

## Inputs and provenance

- [PRJNA398089 run metadata](../ena_read_run.tsv) identifies the cohort and its run dates and the [survey table](../alpha_by_run.tsv) supplies the 28 positive C1 controls. The references and matching rules are those linked in [the parent analysis](../README.md).
- [ENA file inventory](ena-files.tsv) is the original [PRJNA398089 portal file report](https://www.ebi.ac.uk/ena/portal/api/filereport?accession=PRJNA398089&result=read_run&fields=run_accession,library_source,library_layout,fastq_ftp,fastq_bytes,fastq_md5,read_count&format=tsv&limit=0), fetched 2 December 2026. SHA-256 `e13326c875059a92dace12b530b47912ff4cb0d6244380ad04a5a9e1ead17133`. Of the 762 metatranscriptomes, ENA lists 730 two-file exports and 32 unsuffixed one-file exports, all with the project label `PAIRED`. The selection uses the files actually archived, not the library label alone.
- The acquisition log's `files_new.tsv` contains receipts. ENA receipts carry byte counts and MD5s. Legacy SRA receipts attest to the downloader's validations and report the spot and dumped-record counts, but do not log the original SRA object's size or digest. The downloader checks the original object against the SRA location service and uses `vdb-validate` before it writes a completion marker.
- The final `files.tsv` records only the selected inputs and binds them to SHA-256 checksums of the locally kept files. A verified, complete SRA export takes precedence over ENA, including any residual file for mate 2. A two-file ENA export cannot be replaced with just one retained read per SRA spot. If only one unsuffixed file is listed, the complete ENA export or an SRA export with one dumped read per spot can be used. Shared paths mean an unverified SRA overwrite cannot be treated as a verified ENA mate. Empty kept files are valid when the archived acquisition completed.

## Reproduce from the archives

Run from the repository root. On Windows, install the [native NCBI SRA Toolkit 3.4.1](https://github.com/ncbi/sra-tools/wiki/01.-Downloading-SRA-Toolkit) with `python tools/install_sra_windows.py`. The package is installed under ignored `external/cohort-tools/` after validation against NCBI's [published checksum](https://ftp-trace.ncbi.nlm.nih.gov/sra/sdk/3.4.1/md5sum.txt). Filtering uses the Windows `grep.exe` supplied by Git for Windows (or an executable on PATH), not WSL. Linux can use `python init.py --sra`.

Use ignored `external/cohort-work` for `WORK` in the commands below (the live Windows directory is `D:/Git/life/external/cohort-work`). Keep using that directory on restart. The workflow transfers hundreds of GB in total, but only keeps active SRA archives and small filtered outputs on disk. Do not start a second acquisition while one is running.

```text
python analysis/obelisk_fetch_count.py --element both --source sra --workers 6 --work WORK --metatranscriptomes
python analysis/obelisk_cohort_count.py --work WORK --status
python analysis/obelisk_cohort_count.py --work WORK --missing-runs
```

Wait for the downloader to exit. If SRA does not serve a run, pass its accession to the ENA route. Retry failures only, preserving completed sets.

If a missing run already has a completion marker, the downloader can skip it. Once all writers and supervisors have exited, create a **new sibling WORK directory**. The recovery command checks the original acquisition lock, selects complete runs against the ordinary matching directory, preserves their marker timestamps, and publishes the new directory in a single rename. It reads acquisition metadata only. The original receipts, counts and markers remain in the previous WORK generation. Both generations refer to the same matching directory, so use only the new one for further downloads. A retry overwrites the incomplete run's matching outputs. Use the same checkout for verification and acquisition.

```powershell
python analysis/obelisk_cohort_recover.py --work D:/Git/life/external/cohort-work --destination D:/Git/life/external/cohort-recovery-1
if ($LASTEXITCODE -ne 0) { throw 'Recovery preparation failed' }
$recovery = 'D:/Git/life/external/cohort-recovery-1'
python analysis/obelisk_cohort_count.py --work $recovery --status
$missingRuns = @(python analysis/obelisk_cohort_count.py --work $recovery --missing-runs)
if ($LASTEXITCODE -eq 2 -and $missingRuns.Count -gt 0) {
    python analysis/obelisk_fetch_count.py --element both --source ena --work $recovery @missingRuns
}
python analysis/obelisk_cohort_count.py --work $recovery --status
```

An interrupted acquisition can leave one valid mate receipt and one stale marker. If this happens again, prepare another unused sibling from the latest WORK. A fully verified run is always carried forward. Use the same final generation for counting. Run `python analysis/test_obelisk_cohort_recover.py` for the metadata-only recovery fixtures.

```text
python analysis/obelisk_fetch_count.py --element both --source ena --work WORK RUN [RUN ...]
python analysis/obelisk_cohort_count.py --work WORK --status
python analysis/obelisk_cohort_count.py --work WORK
```

The status commands inspect metadata, receipts and markers, not kept reads. Exit status 2 means the full count cannot proceed. The last command requires 762 complete sets and writes the selected `files.tsv`, `by_run.tsv` and `results.txt`. With the same retained files in `matching/`, rerun the counter without `--work` to validate the kept-file hashes against the manifest and regenerate the tally and report. If reconstructing from the archives, use `--work` to generate a new manifest, then compare the counts; source packaging and read headers can differ by transport. `--self-test` tests the counter without touching the cohort.

C1 is recovery out of 28 survey positives. C2–C6 use own fragments across all 762 runs. C6 follows the original date-then-accession order. The separate sensitivity check considers a date positive if any run that day is positive and compares first detections with registered C6. Neither result distinguishes new formation from import or a prior missed detection.

After producing the final manifest and counts, run `python analysis/obelisk_cohort_replay.py`. Use `--matching DIR` if the retained files are elsewhere. The replay shares the pinned references and file-selection rules, independently parses and hashes the selected bytes, reconstructs the circular reference windows on both strands, and compares all four fragment counts against each row in `by_run.tsv`. Exit 0 means every run agrees, 1 reports the differing runs and fields, and 2 means the inputs could not be verified. Run `--self-test` for the constructed fixtures at any time.
