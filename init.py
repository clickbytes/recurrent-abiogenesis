#!/usr/bin/env python3
"""First set-up of a clone of this repository: check the machine, install the commit gate, fetch the inputs that are
not committed, and validate.

A clone holds the records, the manuscript and the code, and not the large inputs that the analyses read: they have
public addresses, licences and checksums, and they are listed once, in tools/inputs.tsv. This script fetches them to
one place, `external/` (not tracked), checks each against its size and checksum, and says which command of the
analysis guide reads it. It is the one way to get them; the scripts that had a fetch of their own keep it and are
called from here.

    python init.py                     check the machine, install the gate, fetch the small inputs, validate
    python init.py --check             say what is present and what is not, change nothing
    python init.py --large             also fetch the large inputs (hundreds of megabytes to hundreds of gigabytes)
    python init.py --only NAME[,NAME]  fetch only these, large or small
    python init.py --aligner           also build the covariance-model aligner (Infernal) in the Linux environment
    python init.py --sra               also install the SRA toolkit there, which the fast road to the cohort's reads needs
    python init.py --dir DIR           put the inputs in DIR instead of external/
    python init.py --no-hooks --no-fetch --no-validate     leave out a step
    python init.py --self-test         constructed inputs, labelled as such

What it never does: it does not run a command listed in the manifest unless the command starts with `python analysis/`,
it does not fetch a large input without `--large` or `--only`, it does not resume a half-fetched file (a resumed
download once gave a right size and a wrong checksum), and it does not touch the records.
"""
import csv
import hashlib
import io
import os
import shlex
import shutil
import subprocess
import sys
import tarfile
import tempfile
import urllib.request

ROOT = os.path.dirname(os.path.abspath(__file__))
MANIFEST = os.path.join(ROOT, "tools", "inputs.tsv")
DEFAULT_DIR = os.path.join(ROOT, "external")
UA = {"User-Agent": "recurrent-abiogenesis-init/1.0"}
COLUMNS = ["name", "group", "kind", "bytes", "check", "address", "file", "keep", "licence", "read_by"]


def load_manifest(path=MANIFEST):
    with io.open(path, encoding="utf-8", newline="") as fh:
        rows = list(csv.DictReader((l for l in fh if l.strip() and not l.startswith("#")), delimiter="\t"))
    for r in rows:
        missing = [c for c in COLUMNS if c not in r or r[c] is None]
        if missing:
            raise SystemExit("%s: the row %s lacks %s" % (path, r.get("name"), ", ".join(missing)))
        if r["group"] not in ("small", "large"):
            raise SystemExit("%s: group of %s is neither small nor large" % (path, r["name"]))
        if r["kind"] not in ("file", "command"):
            raise SystemExit("%s: kind of %s is neither file nor command" % (path, r["name"]))
        if r["kind"] == "command":
            tokens = shlex.split(r["address"])
            if len(tokens) < 2 or tokens[0] != "python" or not tokens[1].startswith("analysis/"):
                raise SystemExit("%s: the command of %s does not start with python analysis/" % (path, r["name"]))
    return rows


def digest_of(path, kind):
    h = hashlib.new(kind)
    with open(path, "rb") as fh:
        for chunk in iter(lambda: fh.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def status(row, root):
    """'present' if the file is there with its size and checksum, 'wrong' if there and not, 'absent' if not. Commands are 'a command'."""
    if row["kind"] == "command":
        return "a command"
    dest = os.path.join(root, row["name"], row["file"])
    if not os.path.exists(dest):
        return "absent"
    kind, _, want = row["check"].partition(":")
    ok = os.path.getsize(dest) == int(row["bytes"]) and digest_of(dest, kind) == want
    return "present" if ok else "wrong"


def download(url, dest, size, check, log=print):
    """Fetch whole into a temporary name, compare the size and the checksum, and only then give it its name. Returns True or False."""
    kind, _, want = check.partition(":")
    folder = os.path.dirname(dest)
    os.makedirs(folder, exist_ok=True)
    for attempt in range(3):
        tmp = dest + ".part"
        try:
            h = hashlib.new(kind)
            n = 0
            with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=120) as r, open(tmp, "wb") as out:
                for chunk in iter(lambda: r.read(1 << 20), b""):
                    out.write(chunk)
                    h.update(chunk)
                    n += len(chunk)
            if n == size and h.hexdigest() == want:
                os.replace(tmp, dest)
                return True
            log("  attempt %d: %d bytes and %s %s, expected %d and %s" % (attempt + 1, n, kind, h.hexdigest()[:16], size, want[:16]))
        except Exception as e:  # a dropped connection is retried whole, never resumed
            log("  attempt %d failed: %s" % (attempt + 1, e))
        if os.path.exists(tmp):
            os.remove(tmp)
    return False


def unpack(archive, members, into):
    """Extract the named members of a tar.gz, refusing any name that is absolute, has .. in it or is not a plain file."""
    out = os.path.abspath(into)
    with tarfile.open(archive, "r:gz") as tf:
        by_name = dict((m.name, m) for m in tf.getmembers())
        for name in members:
            m = by_name.get(name)
            if m is None:
                raise SystemExit("%s holds no member %s" % (archive, name))
            target = os.path.abspath(os.path.join(out, name))
            if not m.isfile() or name.startswith("/") or ".." in name.split("/") or os.path.commonpath([out, target]) != out:
                raise SystemExit("unsafe or not a plain file: " + name)
            os.makedirs(os.path.dirname(target), exist_ok=True)
            with tf.extractfile(m) as src, open(target, "wb") as dst:
                shutil.copyfileobj(src, dst)


def fetch_row(row, root, log=print):
    s = status(row, root)
    dest = os.path.join(root, row["name"], row["file"])
    if s == "present":
        log("  %s: present" % row["name"])
    else:
        free = shutil.disk_usage(root if os.path.exists(root) else ROOT).free
        if free < int(row["bytes"]) * 1.2:
            log("  %s: not fetched, %.1f GB free of the %.1f GB it needs" % (row["name"], free / 1e9, int(row["bytes"]) * 1.2 / 1e9))
            return False
        if s == "wrong":
            os.remove(dest)
        log("  %s: fetching %.1f MB from %s" % (row["name"], int(row["bytes"]) / 1e6, row["address"].split("/")[2]))
        if not download(row["address"], dest, int(row["bytes"]), row["check"], log):
            log("  %s: FAILED" % row["name"])
            return False
    if row["keep"].strip() not in ("", "-"):
        members = [m for m in row["keep"].split(";") if m]
        want = [os.path.join(root, row["name"], m) for m in members]
        if not all(os.path.exists(p) for p in want):
            unpack(dest, members, os.path.join(root, row["name"]))
            log("  %s: unpacked %s" % (row["name"], ", ".join(members)))
    return True


def shown(root):
    """The folder as the commands should name it: relative to the repository if it is inside it."""
    rel = os.path.relpath(root, ROOT)
    return (root if rel.startswith("..") or os.path.isabs(rel) else rel).replace("\\", "/")


def run_command(row, root, log=print):
    text = row["address"].replace("{dir}", shown(root))
    log("  %s: %s" % (row["name"], text))
    tokens = shlex.split(text)
    tokens[0] = sys.executable      # after the split: a Windows path in the text would lose its backslashes to the splitting
    return subprocess.run(tokens, cwd=ROOT).returncode == 0


def environment(log=print):
    ok = True
    if sys.version_info < (3, 10):
        log("  Python %d.%d: the programs use int.bit_count, which needs 3.10" % sys.version_info[:2])
        ok = False
    else:
        log("  Python %d.%d" % sys.version_info[:2])
    for tool, why in (("git", "history, tags, the commit gate"), ("gzip", "obelisk_fetch_count.py"), ("grep", "obelisk_fetch_count.py")):
        found = shutil.which(tool)
        log("  %-5s %s (%s)" % (tool, found or "NOT FOUND", why))
        ok = ok and bool(found)
    return ok


def main(argv):
    root = DEFAULT_DIR
    if "--dir" in argv:
        root = os.path.abspath(argv[argv.index("--dir") + 1])
    only = set(argv[argv.index("--only") + 1].split(",")) if "--only" in argv else set()
    rows = load_manifest()
    for name in only:
        if name not in [r["name"] for r in rows]:
            raise SystemExit("no input named %s; the names are: %s" % (name, ", ".join(r["name"] for r in rows)))
    if "--check" in argv:
        print("Inputs, in %s" % root)
        for r in rows:
            print("  %-22s %-5s %12s  %s" % (r["name"], r["group"], "%.1f MB" % (int(r["bytes"]) / 1e6) if r["kind"] == "file" else "command", status(r, root)))
        return 0
    print("The machine")
    if not environment():
        print("Something is missing; the steps below may fail.")
    if "--no-hooks" not in argv:
        print("The commit gate")
        subprocess.run([sys.executable, os.path.join(ROOT, "tools", "hooks", "install.py")], cwd=ROOT)
    for flag, label, script_name in (("--aligner", "The aligner", "install_infernal.sh"), ("--sra", "The SRA toolkit", "install_sra.sh")):
        if flag in argv:
            print(label)
            if flag == "--sra" and os.name == "nt":
                subprocess.run([sys.executable, os.path.join(ROOT, "tools", "install_sra_windows.py")], cwd=ROOT, check=True)
                continue
            script = io.open(os.path.join(ROOT, "tools", script_name), "rb").read()
            cmd = ["wsl.exe", "bash", "-s"] if os.name == "nt" else ["bash", "-s"]
            subprocess.run(cmd, input=script, cwd=ROOT)
    failed = []
    if "--no-fetch" not in argv:
        print("The inputs, into %s" % root)
        os.makedirs(root, exist_ok=True)
        for r in rows:
            wanted = r["name"] in only if only else (r["group"] == "small" or "--large" in argv)
            if not wanted:
                if r["group"] == "large":
                    print("  %s: large (%.1f GB), not fetched; `python init.py --only %s`" % (r["name"], int(r["bytes"]) / 1e9, r["name"]))
                continue
            ok = run_command(r, root) if r["kind"] == "command" else fetch_row(r, root)
            if not ok:
                failed.append(r["name"])
        print()
        print("Which command reads which")
        for r in rows:
            print("  %-22s %s" % (r["name"], r["read_by"].replace("{dir}", shown(root))))
    if "--no-validate" not in argv:
        print("The validator")
        rc = subprocess.run([sys.executable, os.path.join(ROOT, "build.py"), "--check"], cwd=ROOT).returncode
        if rc:
            failed.append("validator")
    if failed:
        print("Not done: " + ", ".join(failed))
        return 1
    print("Done.")
    return 0


def self_test():
    bad = 0

    def case(name, good):
        nonlocal bad
        print("  %s %s" % ("ok  " if good else "FAIL", name))
        bad += not good

    with tempfile.TemporaryDirectory() as d:
        src = os.path.join(d, "src")
        os.makedirs(os.path.join(src, "pkg"))
        payload = b"hello world\n" * 100
        with open(os.path.join(src, "pkg", "table.tsv"), "wb") as fh:
            fh.write(payload)
        tar = os.path.join(d, "a.tar.gz")
        with tarfile.open(tar, "w:gz") as tf:
            tf.add(os.path.join(src, "pkg", "table.tsv"), arcname="pkg/table.tsv")
            info = tarfile.TarInfo("../evil.txt")
            info.size = 2
            tf.addfile(info, io.BytesIO(b"no"))
        size = os.path.getsize(tar)
        sha = digest_of(tar, "sha256")
        url = "file:///" + tar.replace("\\", "/").lstrip("/")
        root = os.path.join(d, "ext")
        row = {"name": "demo", "group": "small", "kind": "file", "bytes": str(size), "check": "sha256:" + sha, "address": url, "file": "a.tar.gz", "keep": "pkg/table.tsv",
               "licence": "none", "read_by": "none"}
        log = []
        case("an input that is absent is reported absent", status(row, root) == "absent")
        case("it is fetched, checked, and the named member unpacked", fetch_row(row, root, log.append) and status(row, root) == "present"
             and open(os.path.join(root, "demo", "pkg", "table.tsv"), "rb").read() == payload)
        mtime = os.path.getmtime(os.path.join(root, "demo", "a.tar.gz"))
        case("a second call fetches nothing", fetch_row(row, root, log.append) and os.path.getmtime(os.path.join(root, "demo", "a.tar.gz")) == mtime and any("present" in l for l in log))
        wrong = dict(row, name="demo2", check="sha256:" + "0" * 64)
        case("a wrong checksum is refused, the file is not kept, and no temporary file is left",
             not fetch_row(wrong, root, log.append) and not os.path.exists(os.path.join(root, "demo2", "a.tar.gz")) and not os.path.exists(os.path.join(root, "demo2", "a.tar.gz.part")))
        with open(os.path.join(root, "demo", "a.tar.gz"), "ab") as fh:
            fh.write(b"x")
        case("a file that has changed is reported wrong, and fetched again", status(row, root) == "wrong" and fetch_row(row, root, log.append) and status(row, root) == "present")
        try:
            unpack(tar, ["../evil.txt"], os.path.join(d, "out"))
            refused = False
        except SystemExit:
            refused = not os.path.exists(os.path.join(d, "evil.txt"))
        case("a member with .. in its name is refused and nothing is written outside", refused)
        try:
            unpack(tar, ["pkg/none"], os.path.join(d, "out"))
            missing = False
        except SystemExit:
            missing = True
        case("a member that the archive does not hold is named and stops the unpacking", missing)
        huge = dict(row, name="demo3", bytes=str(10 ** 15))
        case("an input larger than the free disk is not fetched", not fetch_row(huge, root, log.append))
        bad_manifest = os.path.join(d, "m.tsv")
        with open(bad_manifest, "w", newline="\n") as fh:
            fh.write("\t".join(COLUMNS) + "\n" + "\t".join(["x", "small", "command", "0", "-", "rm -rf /", "-", "-", "-", "-"]) + "\n")
        try:
            load_manifest(bad_manifest)
            refused_cmd = False
        except SystemExit:
            refused_cmd = True
        case("a command that does not start with python analysis/ is refused when the manifest is read", refused_cmd)
    real = load_manifest()
    case("the manifest held is read, names are unique and every file row has a size and a checksum",
         len(set(r["name"] for r in real)) == len(real) and all(r["kind"] == "command" or (r["bytes"].isdigit() and r["check"].split(":")[0] in ("sha256", "md5")) for r in real))
    print("Self-test: %d of 10 constructed cases as expected." % (10 - bad))
    return 1 if bad else 0


if __name__ == "__main__":
    for stream in (sys.stdout, sys.stderr):
        try:
            stream.reconfigure(encoding="utf-8", errors="replace")
        except Exception:
            pass
    if "--self-test" in sys.argv:
        sys.exit(self_test())
    sys.exit(main(sys.argv[1:]))
