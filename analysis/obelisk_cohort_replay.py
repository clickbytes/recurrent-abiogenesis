"""Independently recount the finished Q-001 manifest and compare every published run."""
import argparse
import hashlib
import io
from pathlib import Path
import re
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))  # python -I drops the script's own directory

import obelisk_cohort_inputs as inputs  # noqa: E402
from obelisk_delta_count import members
from obelisk_read_count import reference


DATA = Path(__file__).resolve().parent / "obelisk-appearance"
COHORT = DATA / "reads-cohort"
FIELDS = ("alpha_any", "alpha_own", "delta_any", "delta_own")
K = 31


def windows(sequence):
    return (sequence[end - K:end] for end in range(K, len(sequence) + 1))


def words(sequences):
    result = set()
    complement = str.maketrans("ACGT", "TGCA")
    for sequence in sequences:
        for strand in (sequence, sequence.translate(complement)[::-1]):
            result.update(windows(strand + strand[:K - 1]))
    return result


def recount_stream(stream, fragment_flags, targets):
    digest = hashlib.sha256()
    fragment = None
    for number, raw in enumerate(stream, 1):
        digest.update(raw)
        line = raw.decode("ascii").rstrip("\r\n")
        if fragment is None:
            if line in ("", "--"):
                continue
            match = re.fullmatch(r"@(\S+)(?:\s.*)?", line)
            if not match:
                raise ValueError(f"line {number} lacks a read header")
            fragment = re.sub(r"/[12]$", "", match[1])
            continue
        if not line.isalpha():
            raise ValueError(f"line {number} lacks a sequence")
        flags = fragment_flags.setdefault(fragment, set())
        total = len(line) - K + 1
        for element, target in targets.items():
            hits = sum(word in target for word in windows(line))
            if hits:
                flags.add(element + "_any")
                if hits >= (total + 1) // 2:
                    flags.add(element + "_own")
        fragment = None
    if fragment is not None:
        raise ValueError("truncated read at end of file")
    return digest.hexdigest()


def compare_run(paths, targets, expected):
    flags = {}
    for path, digest in paths:
        with path.open("rb") as stream:
            actual = recount_stream(stream, flags, targets)
        if actual != digest:
            raise ValueError(f"{path.name}: SHA-256 mismatch")
    differences = []
    for field in FIELDS:
        recounted = sum(field in fragment for fragment in flags.values())
        if recounted != int(expected[field]):
            differences.append(f"{field} published={expected[field]} replay={recounted}")
    return differences


def check(matching):
    run_table = [r for r in inputs.read_tsv(DATA / "ena_read_run.tsv")
                 if r["library_source"] == "METATRANSCRIPTOMIC"]
    metadata = {}
    runs = []
    for row in run_table:
        run = row["run_accession"]
        donor = re.fullmatch(r"[A-Z](\d{4})C\d+.*", row["sample_alias"])
        if not donor or not row["collection_date"]:
            raise ValueError(f"{run}: invalid donor or date")
        metadata[run] = (donor[1], row["collection_date"], row["read_count"])
        runs.append({"run": run, "reads": int(row["read_count"])})
    if len(runs) != 762 or len(metadata) != 762 or len({v[0] for v in metadata.values()}) != 104:
        raise ValueError("cohort metadata must cover 762 runs and 104 donors")

    manifest = inputs.read_tsv(COHORT / "files.tsv")
    published = inputs.read_tsv(COHORT / "by_run.tsv")
    by_run = {r["run"]: r for r in published}
    if len(published) != len(metadata) or by_run.keys() != metadata.keys():
        raise ValueError("published count must cover every expected run exactly once")
    if {r["run"] for r in manifest} != metadata.keys():
        raise ValueError("manifest accessions differ from the cohort")
    selected, missing = inputs.coverage(runs, matching, inputs.inventory(COHORT / "ena-files.tsv"), manifest)
    if missing:
        raise ValueError(f"{len(missing)} incomplete runs, first: {missing[0]}")
    for row in manifest:
        if not re.fullmatch(r"[0-9a-f]{64}", row["kept_sha256"]):
            raise ValueError(f"{row['run']}: invalid SHA-256")
    for run, expected in by_run.items():
        if tuple(expected[key] for key in ("donor", "date", "reads")) != metadata[run]:
            raise ValueError(f"{run}: donor, date or read count disagrees with source")

    targets = {"alpha": words([reference()]), "delta": words(members())}
    failed = 0
    for run, rows in sorted(selected.items()):
        paths = [(matching / f"{run}_{r['mate']}.txt", r["kept_sha256"]) for r in rows]
        differences = compare_run(paths, targets, by_run[run])
        if differences:
            failed += 1
            print(run, *differences, sep="\t", file=sys.stderr)
    print(f"Checked {len(manifest)} file hashes and four fragment counts for each of {len(by_run)} runs. "
          f"Runs with count discrepancies: {failed}.")
    return int(bool(failed))


def self_test():
    from tempfile import TemporaryDirectory

    targets = {"alpha": words(["A" * K]), "delta": words(["C" * K])}
    circular = "A" * (K - 1) + "CG"
    if circular[-1] + circular[:K - 1] not in words([circular]):
        raise AssertionError("junction missing")
    first = ("@pair/1 comment\r\n" + "T" * K + "G\r\n--\r\n"
             + "@minor\n" + "A" * K + "NN\n@short\nAA\n")
    second = ("@pair/2\n" + "A" * K + "\n--\n@delta\n" + "G" * K + "\n")
    with TemporaryDirectory(dir=Path(__file__).resolve().parent) as tmp:
        paths = []
        for number, content in enumerate((first, second, "")):
            path = Path(tmp) / str(number)
            data = content.encode("ascii")
            path.write_bytes(data)
            paths.append((path, hashlib.sha256(data).hexdigest()))
        expected = dict(zip(FIELDS, [2, 1, 1, 1]))
        if compare_run(paths[:1], targets, dict(zip(FIELDS, [2, 1, 0, 0]))):
            raise AssertionError("half-window threshold or reverse strand differs")
        if compare_run(paths, targets, expected):
            raise AssertionError("constructed fragment counts differ")
        if len(compare_run(paths, targets, dict(expected, alpha_any=3))) != 1:
            raise AssertionError("discrepant count missed")
        try:
            compare_run([(paths[0][0], "0" * 64)], targets, expected)
        except ValueError as exc:
            if "SHA-256" not in str(exc):
                raise
        else:
            raise AssertionError("changed file accepted")
    try:
        recount_stream(io.BytesIO(b"@dangling\n"), {}, targets)
    except ValueError:
        pass
    else:
        raise AssertionError("truncated read accepted")
    print("Constructed replay fixtures passed.")
    return 0


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--matching", type=Path, default=COHORT / "matching")
    parser.add_argument("--self-test", action="store_true")
    args = parser.parse_args()
    try:
        sys.exit(self_test() if args.self_test else check(args.matching))
    except (OSError, ValueError, KeyError) as error:
        print(f"Replay could not verify the cohort: {error}", file=sys.stderr)
        sys.exit(2)
