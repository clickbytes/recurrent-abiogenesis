#!/usr/bin/env python3
"""Install the pinned NCBI SRA Toolkit under this checkout's ignored external/."""
import hashlib
import urllib.request
import zipfile
from pathlib import Path
from shutil import copyfileobj

NAME = "sratoolkit.3.4.1-win64"
URL = f"https://ftp-trace.ncbi.nlm.nih.gov/sra/sdk/3.4.1/{NAME}.zip"
MD5 = "adb911959f366f3e3de1f140128d4b23"  # NCBI sra/sdk/3.4.1/md5sum.txt


def install():
    folder = Path(__file__).resolve().parents[1] / "external/cohort-tools"
    folder.mkdir(parents=True, exist_ok=True)
    archive = folder / (NAME + ".zip")
    if not archive.exists():
        part = archive.with_suffix(".zip.part")
        with urllib.request.urlopen(URL, timeout=120) as response, part.open("wb") as target:
            copyfileobj(response, target)
        if hashlib.md5(part.read_bytes()).hexdigest() != MD5:
            raise SystemExit(f"NCBI checksum mismatch: {part}")
        part.replace(archive)
    if hashlib.md5(archive.read_bytes()).hexdigest() != MD5:
        raise SystemExit(f"NCBI checksum mismatch: {archive}")
    bin_dir = folder / NAME / "bin"
    if not all((bin_dir / (binary + ".exe")).is_file() for binary in ("fastq-dump", "sra-stat", "vdb-validate")):
        with zipfile.ZipFile(archive) as source:
            source.extractall(folder)
    print(f"Native Windows SRA Toolkit installed in {bin_dir}")


if __name__ == "__main__":
    install()
