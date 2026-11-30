"""Verify the published file digests from any working directory."""

import argparse
import hashlib
import json
from pathlib import Path


ROOT = Path(__file__).resolve().parent


def check(directory, entries):
    failures = []
    for name, expected in entries:
        path = directory / name
        if not path.is_file():
            failures.append(f"Missing file: {path}")
        elif hashlib.sha256(path.read_bytes()).hexdigest() != expected:
            failures.append(f"SHA-256 mismatch: {path}")
    return failures


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--jain-originals", type=Path)
    args = parser.parse_args()
    entries = []
    for line in (ROOT / "SHA256SUMS").read_text(encoding="utf-8").splitlines():
        digest, name = line.split("  ", 1)
        entries.append((name, digest))
    failures = check(ROOT, entries)
    count = len(entries)
    if args.jain_originals:
        sources = json.loads((ROOT / "jain/external-originals.json").read_text(encoding="utf-8"))
        failures.extend(check(args.jain_originals, [(s["file"], s["sha256"]) for s in sources]))
        count += len(sources)
    if failures:
        raise SystemExit("\n".join(failures))
    print(f"Verified {count} files.")


if __name__ == "__main__":
    main()
