"""Native Windows SRA extraction with the same checks and FASTQ filter as the shell route."""
import hashlib
import os
import shutil
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PINNED_BIN = ROOT / "external/cohort-tools/sratoolkit.3.4.1-win64/bin"
GIT_BIN = Path(os.environ.get("ProgramFiles", r"C:\Program Files")) / "Git/usr/bin"


def executable(name, fallback):
    path = shutil.which(name + ".exe") or fallback / (name + ".exe")
    if not Path(path).is_file():
        raise FileNotFoundError(f"{name}.exe not found on PATH or in {fallback}")
    return str(path)


def check_tools():
    preferred = Path(os.environ["SRA_TOOLKIT_BIN"]) if "SRA_TOOLKIT_BIN" in os.environ else PINNED_BIN
    for binary in ("sra-stat", "vdb-validate", "fastq-dump"):
        executable(binary, preferred)
    executable("grep", GIT_BIN)


def fetch_object(path, choice):
    url, size, expected = choice
    if not path.exists() or path.stat().st_size != size:
        subprocess.run(["curl.exe", "--fail", "--silent", "--show-error", "--location", "--retry", "10",
                        "--retry-delay", "5", "--continue-at", "-", "--output", str(path), url], check=True)
    md5 = hashlib.md5()
    with path.open("rb") as stream:
        for block in iter(lambda: stream.read(1024 * 1024), b""):
            md5.update(block)
    if path.stat().st_size != size or md5.hexdigest() != expected.lower():
        path.unlink()
        raise ValueError(f"{path.name}: size or MD5 differs from the SRA location service")


def keep(dump_args, grep_args, kept, dump_log, env=None):
    """Filter the dump without materializing FASTQ, checking both process exit codes."""
    lines = 0
    last = b""
    with kept.open("wb") as target, dump_log.open("wb") as errors:
        with subprocess.Popen(dump_args, stdout=subprocess.PIPE, stderr=errors, env=env) as dump, subprocess.Popen(
                grep_args, stdin=subprocess.PIPE, stdout=target) as grep:
            try:
                for block in iter(lambda: dump.stdout.read(1024 * 1024), b""):
                    grep.stdin.write(block)
                    lines += block.count(b"\n")
                    last = block[-1:]
                grep.stdin.close()
                dump_rc, grep_rc = dump.wait(), grep.wait()
            except BaseException:
                dump.kill()
                grep.kill()
                raise
    if dump_rc != 0 or grep_rc not in (0, 1) or lines % 4 or (lines and last != b"\n"):
        raise ValueError(f"FASTQ dump or grep failed: dump={dump_rc}, grep={grep_rc}, lines={lines}; see {dump_log}")
    return lines // 4


def filter_run(run, seeds, out, work, expected, choice):
    preferred = Path(os.environ["SRA_TOOLKIT_BIN"]) if "SRA_TOOLKIT_BIN" in os.environ else PINNED_BIN
    work = Path(work)
    work.mkdir(parents=True, exist_ok=True)
    source = work / (run + ".sra")
    validate_log = work / (run + ".validate")
    env = dict(os.environ, NCBI_SETTINGS=str(work.parent / "native-user-settings.mkfg"),
               TMP=str(work), TEMP=str(work))
    fetch_object(source, choice)
    with validate_log.open("wb") as stream:
        subprocess.run([executable("vdb-validate", preferred), str(source)], stdout=stream, stderr=subprocess.STDOUT,
                       env=env, check=True)
    if b"is consistent" not in validate_log.read_bytes():
        raise ValueError(f"{run}: vdb-validate did not report consistency")
    stat = subprocess.check_output([executable("sra-stat", preferred), "--quick", str(source)], env=env)
    spots = int(stat.splitlines()[0].split(b"||", 1)[1].split(b":", 1)[0])
    if spots != expected:
        raise ValueError(f"{run}: SRA declares {spots} spots, expected {expected}")
    dump = [executable("fastq-dump", preferred), "-Z", "--split-spot", "--defline-seq", "@$ac.$si/$ri",
            "--defline-qual", "+", str(source)]
    grep = [executable("grep", GIT_BIN), "-B1", "-F", "-f", seeds]
    target = Path(out)
    part = target.with_suffix(".txt.part")
    records = keep(dump, grep, part, work / (run + ".dump.err"), env)
    if records not in (expected, 2 * expected):
        raise ValueError(f"{run}: got {records} FASTQ records from {expected} spots")
    (work / (run + ".counts")).write_text(f"{run} spots={spots} records_dumped={records}\n", encoding="ascii")
    part.replace(target)
    source.unlink()
