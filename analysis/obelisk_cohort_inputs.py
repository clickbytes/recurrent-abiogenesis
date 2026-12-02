"""Verify and select exactly one transport for each run of the Q-001 cohort."""
import csv
import hashlib
import re
from collections import defaultdict
from pathlib import Path


FIELDS = ("run", "mate", "bytes_fetched", "md5_fetched", "bytes_archive",
          "md5_archive", "read_count")
DIGEST = "kept_sha256"
# The WSL-produced file and the Windows marker can differ by less than
# one second from timestamp granularity. For a known shared path, require
# the strict ordering checked below instead.
WSL_TIMESTAMP_SLOP_NS = 1_000_000_000


def read_tsv(path):
    with Path(path).open(encoding="utf-8", newline="") as stream:
        return list(csv.DictReader(stream, delimiter="\t"))


def inventory(path):
    """Run -> (read_count, {mate: (archive byte count, archive MD5)}).

    A sole unsuffixed FASTQ is ENA's entire export even when library_layout
    says PAIRED. The same runs have one retained biological read per spot in
    the SRA dump. A lone suffixed file is not evidence of a complete pair.
    """
    out = {}
    for row in read_tsv(path):
        if row["library_source"] != "METATRANSCRIPTOMIC":
            continue
        run = row["run_accession"]
        if run in out:
            raise ValueError(f"{run}: duplicate ENA inventory row")
        urls, sizes, sums = (row[k].split(";") for k in ("fastq_ftp", "fastq_bytes", "fastq_md5"))
        mates = {}
        if urls == sizes == sums == [""]:
            # No ENA copy. Only a verified two-read SRA export can substitute.
            out[run] = int(row["read_count"]), mates
            continue
        if not len(urls) == len(sizes) == len(sums):
            raise ValueError(f"{run}: inconsistent ENA inventory columns")
        for url, size, md5 in zip(urls, sizes, sums):
            name = url.rsplit("/", 1)[-1]
            match = re.fullmatch(re.escape(run) + r"(?:_([12]))?\.fastq\.gz", name)
            if not match or (match[1] is None) != (len(urls) == 1) or not re.fullmatch(r"[a-f0-9]{32}", md5):
                raise ValueError(f"{run}: unexpected ENA file {name}")
            mate = match[1] or "1"
            if mate in mates or int(size) <= 0:
                raise ValueError(f"{run}: invalid or duplicate ENA file {name}")
            mates[mate] = size, md5
        if set(mates) not in ({"1"}, {"1", "2"}):
            raise ValueError(f"{run}: incomplete ENA inventory")
        out[run] = int(row["read_count"]), mates
    return out


def kept_path(folder, row):
    return Path(folder) / (row["run"] + "_" + row["mate"] + ".txt")


def select_run(run, archive, receipts, folder, work=None):
    """Return one verified set or raise. Never use ENA mate 2 alongside SRA."""
    expected, ena_files = archive
    sra = [r for r in receipts if r.get("bytes_archive") == "sra"]
    ena = [r for r in receipts if r.get("bytes_archive") != "sra"]
    sra_marker_path = work / f"{run}_sra.done" if work is not None else None
    sra_marker = sra_marker_path is not None and sra_marker_path.is_file()
    counts_path = work / "sra" / f"{run}.counts" if work is not None else None
    sra_counts = counts_path is not None and counts_path.is_file()
    if sra or sra_marker or sra_counts:
        # A partial SRA receipt may have overwritten the similarly named
        # ENA mate 1. In that case ENA is not a clean fallback.
        if len(sra) != 1 or (work is not None and not sra_marker):
            raise ValueError("SRA receipt or completion marker missing or ambiguous")
        row = sra[0]
        evidence = re.fullmatch(r"vdb-validate: consistent; " + re.escape(run)
                                + r" spots=(\d+) records_dumped=(\d+)", row.get("md5_fetched", ""))
        allowed_reads = {2 * expected}
        if len(ena_files) == 1:
            allowed_reads.add(expected)
        if (row.get("mate") != "1" or row.get("bytes_fetched") != "sra"
                or row.get("md5_archive") != "sra" or row.get("read_count") != str(expected)
                or not evidence or int(evidence[1]) != expected or int(evidence[2]) not in allowed_reads):
            raise ValueError("SRA validation does not establish a complete read set")
        if work is None and ena:
            raise ValueError("replay manifest contains more than one transport")
        if work is not None:
            if not sra_counts or counts_path.read_text(encoding="utf-8").strip() != row["md5_fetched"].split("; ", 1)[1]:
                raise ValueError("SRA dump counts are missing or disagree with the receipt")
            kept = kept_path(folder, row)
            if not kept.is_file():
                raise ValueError("kept file missing for mate 1")
            kept_time = kept.stat().st_mtime_ns
            sra_time = sra_marker_path.stat().st_mtime_ns
            if kept_time > sra_time + WSL_TIMESTAMP_SLOP_NS:
                raise ValueError("kept file was modified after SRA completion")
            shared_marker = work / f"{run}_1.done"
            shared_rows = [i for i, receipt in enumerate(receipts)
                           if receipt is not row and receipt.get("mate") == "1"]
            if shared_rows or shared_marker.is_file():
                # The two transports used the same path for mate 1. Do not
                # bless the current bytes if ENA could have written last.
                sra_index = next(i for i, receipt in enumerate(receipts) if receipt is row)
                if (not shared_rows or not shared_marker.is_file() or max(shared_rows) >= sra_index
                        or not shared_marker.stat().st_mtime_ns < kept_time <= sra_time):
                    raise ValueError("SRA and ENA share mate 1 without a provable SRA last write")
        selected = sra
    else:
        if not ena:
            raise ValueError("no fetch receipt")
        if not ena_files or len(ena) != len(ena_files) or {r.get("mate") for r in ena} != set(ena_files):
            raise ValueError("ENA receipts are incomplete or ambiguous")
        selected = sorted(ena, key=lambda r: r["mate"])
        for row in selected:
            mate = row["mate"]
            size, md5 = ena_files[mate]
            if (row.get("bytes_archive"), row.get("md5_archive")) != (size, md5) or (
                    row.get("bytes_fetched"), row.get("md5_fetched"), row.get("read_count")) != (size, md5, str(expected)):
                raise ValueError(f"ENA mate {mate} receipt disagrees with archive inventory")
            if work is not None:
                marker = work / f"{run}_{mate}.done"
                kept = kept_path(folder, row)
                if not marker.is_file():
                    raise ValueError(f"ENA mate {mate} completion marker missing")
                if kept.is_file() and kept.stat().st_mtime_ns > marker.stat().st_mtime_ns:
                    raise ValueError(f"ENA mate {mate} kept file was modified after completion")
    for row in selected:
        if not kept_path(folder, row).is_file():
            raise ValueError(f"kept file missing for mate {row['mate']}")
    return selected


def coverage(runs, folder, archive, receipts, work=None):
    """Metadata only. No kept reads are opened, even in an incomplete cohort."""
    by_run = defaultdict(list)
    for row in receipts:
        by_run[row["run"]].append(row)
    picked, missing = {}, []
    for run in runs:
        accession = run["run"]
        try:
            meta = archive.get(accession)
            if meta is None or meta[0] != run["reads"]:
                raise ValueError("ENA file inventory missing or count disagrees with cohort metadata")
            picked[accession] = select_run(accession, meta, by_run[accession], folder, work)
        except ValueError as exc:
            missing.append((accession, str(exc)))
    return picked, missing


def checksums(picked, folder, replay):
    """Bind the final manifest to the exact kept files before the tally."""
    result = []
    for run in sorted(picked):
        for row in picked[run]:
            path = kept_path(folder, row)
            with path.open("rb") as stream:
                sha = hashlib.sha256()
                for block in iter(lambda: stream.read(1024 * 1024), b""):
                    sha.update(block)
                digest = sha.hexdigest()
            if replay and row.get(DIGEST) != digest:
                raise ValueError(f"{path.name}: kept file SHA-256 disagrees with manifest")
            result.append(dict(row, **{DIGEST: digest}))
    return result


def write_manifest(path, rows):
    with Path(path).open("w", encoding="utf-8", newline="") as stream:
        writer = csv.DictWriter(stream, FIELDS + (DIGEST,), delimiter="\t", lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)
