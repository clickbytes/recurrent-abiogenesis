#!/usr/bin/env python3
"""Fetch runs of PRJNA398089 whole and keep every read that holds an exact 31-mer of Obelisk-alpha.

Question Q-001. This is the step that versions 5.18 and 5.20 ran by hand and that
analysis/obelisk-appearance/reads/README.md describes as having run outside any script. It is here so
that the next test, whose prediction is written in Q-001 in the section of version 5.79, can be run
and repeated from one command.

What it does, for each run named on the command line:
  1. asks the ENA file report for the run's read files, their sizes and MD5 sums;
  2. fetches each file in one piece, with no resume, and compares its MD5 with the archive's before
     anything is read from it (a resumed download gave a right size and a wrong MD5 in versions 5.18
     and 5.20);
  3. keeps every read whose sequence holds an exact 31-mer of the element, with its header line:
         gzip -dc FILE | grep -B1 -F -f seeds.txt > matching/RUN_M.txt
     run as two processes joined by a pipe and not through a shell;
  4. appends the file's size and MD5, as fetched and as the archive gives them, to WORK/files_new.tsv,
     in the columns of analysis/obelisk-appearance/reads/files.tsv, and deletes the read file.
It counts nothing and decides nothing. The counting is analysis/obelisk_read_count.py, once the runs are
added to its list and the rows of files_new.tsv to files.tsv.

Two ways this failed on 1 December 2026 before it was a script, kept here because each would fail again:
  * one run of the sixteen, SRR5949424, has a single read file in the archive and not a pair. Its file
    is kept as mate 1 and no mate 2 is written, so that a file that does not exist is not recorded as
    an empty one;
  * a bare `bash` started from Python on this machine is not the shell the pipeline was written for, and
    six files were fetched and verified with no output written for any. gzip and grep are therefore
    found on the path and called directly, and --self-test runs the pipe on a constructed file.

Inputs: analysis/obelisk-appearance/reads/alpha_sanguinis.fa (the reference). Network: the ENA portal
API and ftp.sra.ebi.ac.uk over HTTPS. Needs gzip and grep on the path. The read files are large
(about 0.3 to 1.8 GB a run) and are never written inside the repository: WORK must be outside it.

    python analysis/obelisk_fetch_count.py --work DIR RUN [RUN ...]
    python analysis/obelisk_fetch_count.py --element delta --work DIR RUN [RUN ...]
                                                             the same for the survey's delta (version 5.119):
                                                             its seeds are those of the seven sequences of its
                                                             cluster, and the kept reads go to
                                                             obelisk-appearance/reads-delta/matching/
    python analysis/obelisk_fetch_count.py --element both --work DIR RUN [RUN ...]
                                                             the seeds of both elements at once, for reading a whole
                                                             cohort in one pass (version 5.179): every read that holds
                                                             an exact 31-mer of either goes to
                                                             obelisk-appearance/reads-cohort/matching/. It counts nothing;
                                                             which element a kept read holds is told afterwards.
    python analysis/obelisk_fetch_count.py --element both --workers 3 --work DIR --metatranscriptomes
                                                             the whole cohort of 762 runs (version 5.183); a run done is skipped on a
                                                             restart, so the same command resumes it; --workers is how many files at a time
    python analysis/obelisk_fetch_count.py --self-test       a constructed file, labelled as such
"""
import csv
import gzip
import hashlib
import io
import os
import shutil
import subprocess
import sys
import tempfile
import threading
import time
import urllib.error
import urllib.request
from concurrent.futures import ThreadPoolExecutor

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import obelisk_read_count as orc  # noqa: E402

MATCH = os.path.join(HERE, "obelisk-appearance", "reads", "matching")
UA = {"User-Agent": "recurrent-abiogenesis-read-count/1.0"}
LOCK = threading.Lock()
COLUMNS = ["run", "mate", "bytes_fetched", "md5_fetched", "bytes_archive", "md5_archive", "read_count"]


def tools():
    found = {name: shutil.which(name) for name in ("gzip", "grep")}
    missing = [n for n, p in found.items() if not p]
    if missing:
        raise SystemExit("not on the path: %s" % ", ".join(missing))
    return found["gzip"], found["grep"]


def keep_matching(gz_path, seeds_path, out_path):
    """gzip -dc | grep -B1 -F -f seeds, as two processes. Returns (gzip's exit, grep's exit)."""
    gzip_exe, grep_exe = tools()
    with open(out_path, "wb") as out:
        p1 = subprocess.Popen([gzip_exe, "-dc", gz_path], stdout=subprocess.PIPE)
        p2 = subprocess.Popen([grep_exe, "-B1", "-F", "-f", seeds_path], stdin=p1.stdout, stdout=out)
        p1.stdout.close()
        rc_grep = p2.wait()
        rc_gzip = p1.wait()
    return rc_gzip, rc_grep


def element(name):
    """(seeds, folder the kept reads go to) for an element: the first one, or the second, delta, added in
    version 5.119, whose seeds are those of every sequence of its cluster in the survey's table."""
    if name == "alpha":
        return orc.seeds_of(orc.reference()), MATCH
    if name == "delta":
        import obelisk_delta_count as odc
        return odc.seeds(), os.path.join(odc.DATA, "matching")
    if name == "both":
        import obelisk_delta_count as odc
        return orc.seeds_of(orc.reference()) | odc.seeds(), os.path.join(HERE, "obelisk-appearance", "reads-cohort", "matching")
    raise SystemExit("no element named %s: alpha, delta or both" % name)


def whole_cohort():
    """The 762 metatranscriptomic runs of the list held, in the order of the list."""
    with io.open(os.path.join(HERE, "obelisk-appearance", "ena_read_run.tsv"), encoding="utf-8") as fh:
        return [r["run_accession"] for r in csv.DictReader(fh, delimiter="	") if r["library_source"] == "METATRANSCRIPTOMIC"]


def write_seeds(path, name="alpha"):
    seeds = sorted(element(name)[0])
    io.open(path, "w", encoding="ascii", newline="\n").write("\n".join(seeds) + "\n")
    return len(seeds)


PROJECT = "PRJNA398089"
FIELDS = "run_accession,fastq_ftp,fastq_bytes,fastq_md5,read_count"


def parse_reports(text):
    """{run: row} from the archive's file report as tab-separated text."""
    return dict((r["run_accession"], r) for r in csv.DictReader(io.StringIO(text), delimiter="\t"))


def project_reports():
    """The file report of the whole project in one request. A request for each run took about 16 seconds each
    on 2 December 2026, which for 762 runs is three and a half hours before a single file is fetched."""
    url = "https://www.ebi.ac.uk/ena/portal/api/filereport?accession=%s&result=read_run&fields=%s&format=tsv&limit=0" % (PROJECT, FIELDS)
    return parse_reports(urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=600).read().decode("utf-8"))


def file_report(run, reports=None):
    if reports and run in reports:
        return reports[run]
    url = ("https://www.ebi.ac.uk/ena/portal/api/filereport?accession=%s&result=read_run"
           "&fields=%s&format=tsv" % (run, FIELDS))
    text = urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=120).read().decode("utf-8")
    rows = list(csv.DictReader(io.StringIO(text), delimiter="\t"))
    if len(rows) != 1 or rows[0]["run_accession"] != run:
        raise SystemExit("%s: the archive returned %d rows" % (run, len(rows)))
    return rows[0]


def jobs_of(report):
    """(run, mate, url, bytes, md5, read_count) for each read file. A single file is mate 1."""
    out = []
    for url, size, md5 in zip(report["fastq_ftp"].split(";"), report["fastq_bytes"].split(";"), report["fastq_md5"].split(";")):
        name = url.rsplit("/", 1)[1]
        mate = name.rsplit("_", 1)[1].split(".")[0] if "_" in name else "1"
        if mate not in ("1", "2"):
            raise SystemExit("%s: a read file this script does not know how to name: %s" % (report["run_accession"], name))
        out.append((report["run_accession"], mate, "https://" + url, int(size), md5, report["read_count"]))
    return out


def md5_of(path):
    h = hashlib.md5()
    with open(path, "rb") as fh:
        for chunk in iter(lambda: fh.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def fetch(url, path, md5_archive, log, size=None, tries=40, pause=lambda s: time.sleep(s)):
    """The whole file into `path`, resumed after a drop, and given back only if its MD5 is the archive's.

    The first version fetched each file in one piece and never resumed, after a resumed download in version 5.18
    gave a right size and a wrong MD5. On 2 December 2026, with eight files at a time, the archive closed
    connections early and without an error in 4 attempts of 10, so that most files failed whole, and answered
    403 when asked too often. So: a drop is resumed with a range request that carries the ETag of the file, so that
    the archive refuses a range of a changed file; the answer must be 206 and begin where the file ends; the MD5 of
    the whole is the test, and a file that fails it is thrown away and fetched again from nothing. A refusal (403,
    429, 503) waits five minutes and does not count against the file's tries.
    Returns (bytes, md5) or (None, None)."""
    name = os.path.basename(path)
    etag = None
    if os.path.exists(path):
        os.remove(path)          # a partial file of an earlier run is not trusted
    attempt = 0
    while attempt < tries:
        have = os.path.getsize(path) if os.path.exists(path) else 0
        headers = dict(UA)
        if have and etag:
            headers["Range"] = "bytes=%d-" % have
            headers["If-Range"] = etag
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers=headers), timeout=120) as r:
                etag = r.headers.get("ETag") or etag
                if "Range" in headers and r.status == 206 and (r.headers.get("Content-Range") or "").startswith("bytes %d-" % have):
                    mode = "ab"
                else:
                    mode, have = "wb", 0          # the archive sent the whole file, or something other than the range asked for
                with open(path, mode) as out:
                    for chunk in iter(lambda: r.read(1 << 20), b""):
                        out.write(chunk)
        except urllib.error.HTTPError as e:
            if e.code in (403, 429, 503):
                log("%s: the archive answered %d; waiting five minutes" % (name, e.code))
                pause(300)
                continue
            attempt += 1
            log("fetch of %s failed, attempt %d: HTTP %d" % (name, attempt, e.code))
            pause(min(60, 5 * attempt))
            continue
        except Exception as e:
            attempt += 1
            log("fetch of %s failed, attempt %d, %d bytes held: %s" % (name, attempt, os.path.getsize(path) if os.path.exists(path) else 0, e))
            pause(min(60, 5 * attempt))
            continue
        got = os.path.getsize(path)
        if size is not None and got < size:
            attempt += 1
            log("%s ended early at %d of %d bytes, attempt %d; resuming" % (name, got, size, attempt))
            pause(5)
            continue
        digest = md5_of(path)
        if digest == md5_archive:
            return got, digest
        attempt += 1
        log("MD5 differs for %s, attempt %d: %s against the archive's %s, %d bytes; thrown away and fetched again from nothing" % (name, attempt, digest, md5_archive, got))
        os.remove(path)
        etag = None
        pause(5)
    return None, None


def inside(path, folder):
    """Is `path` the folder or within it? Two paths on different drives share nothing, which os.path.commonpath
    reports by raising: the first run of this script with a work folder on another drive stopped on that."""
    try:
        return os.path.commonpath([os.path.abspath(path), os.path.abspath(folder)]) == os.path.abspath(folder)
    except ValueError:
        return False


def run_all(work, runs, name="alpha", workers=4):
    work = os.path.abspath(work)
    if inside(work, os.path.dirname(HERE)):
        raise SystemExit("WORK must be outside the repository: the read files are large and are not kept")
    os.makedirs(work, exist_ok=True)
    seeds_path = os.path.join(work, "seeds.txt")
    n_seeds = write_seeds(seeds_path, name)
    match = element(name)[1]
    os.makedirs(match, exist_ok=True)
    tools()

    def log(message):
        with LOCK:
            with io.open(os.path.join(work, "progress.log"), "a", encoding="utf-8") as fh:
                fh.write("%s %s\n" % (time.strftime("%H:%M:%S"), message))

    reports = project_reports() if len(runs) > 20 else {}
    jobs = []
    for run in runs:
        jobs += jobs_of(file_report(run, reports))
    log("start: %d files of %d runs, %.2f GB, %d seeds" % (len(jobs), len(runs), sum(j[3] for j in jobs) / 1e9, n_seeds))
    tsv = os.path.join(work, "files_new.tsv")
    if not os.path.exists(tsv):
        io.open(tsv, "w", encoding="utf-8", newline="\n").write("\t".join(COLUMNS) + "\n")

    def job(j):
        run, mate, url, size, md5, read_count = j
        out = os.path.join(match, "%s_%s.txt" % (run, mate))
        marker = os.path.join(work, "%s_%s.done" % (run, mate))
        if os.path.exists(out) and os.path.exists(marker):
            return
        gz = os.path.join(work, "%s_%s.fastq.gz" % (run, mate))
        got, digest = fetch(url, gz, md5, log, size)
        if got is None:
            log("FAILED to fetch %s_%s" % (run, mate))
            return
        rc_gzip, rc_grep = keep_matching(gz, seeds_path, out)
        os.remove(gz)
        if rc_gzip != 0 or rc_grep not in (0, 1):   # grep returns 1 when nothing matches, which is a result
            os.remove(out)
            log("FAILED to count %s_%s: gzip %d, grep %d" % (run, mate, rc_gzip, rc_grep))
            return
        with LOCK:
            with io.open(tsv, "a", encoding="utf-8", newline="\n") as fh:
                fh.write("\t".join([run, mate, str(got), digest, str(size), md5, read_count]) + "\n")
        open(marker, "w").close()
        log("done %s_%s, %d bytes kept" % (run, mate, os.path.getsize(out)))

    with ThreadPoolExecutor(max_workers=workers) as pool:
        list(pool.map(job, jobs))
    log("finished")
    print("See %s and %s. Add the rows to files.tsv and the runs to obelisk_read_count.py." % (tsv, os.path.join(work, "progress.log")))


def fetch_self_test():
    """A local server that supports ranges and cuts the first answer short, and one that refuses once. Returns (a note, resumed, mismatch given up, refusal waited)."""
    import http.server
    payload = bytes((i * 7) % 251 for i in range(300000))
    state = {"cut": True, "refuse": True, "mode": "ok", "ranges": []}

    class H(http.server.BaseHTTPRequestHandler):
        def log_message(self, *a):
            pass

        def do_GET(self):
            if self.path == "/refuse" and state["refuse"]:
                state["refuse"] = False
                self.send_response(403)
                self.end_headers()
                return
            body = payload if self.path in ("/ok", "/refuse") else payload[::-1]
            start = 0
            rng = self.headers.get("Range")
            if rng and self.headers.get("If-Range") == "\"v1\"":
                start = int(rng.split("=")[1].rstrip("-"))
                state["ranges"].append(start)
                self.send_response(206)
                self.send_header("Content-Range", "bytes %d-%d/%d" % (start, len(body) - 1, len(body)))
            else:
                self.send_response(200)
            self.send_header("ETag", "\"v1\"")
            self.send_header("Content-Length", str(len(body) - start))
            self.end_headers()
            chunk = body[start:]
            if self.path == "/ok" and state["cut"] and start == 0:
                state["cut"] = False
                self.wfile.write(chunk[:100000])
                self.wfile.flush()
                self.close_connection = True
                return
            self.wfile.write(chunk)

    server = http.server.ThreadingHTTPServer(("127.0.0.1", 0), H)
    threading.Thread(target=server.serve_forever, daemon=True).start()
    base = "http://127.0.0.1:%d" % server.server_address[1]
    md5 = hashlib.md5(payload).hexdigest()
    waits = []
    with tempfile.TemporaryDirectory() as d:
        notes = []
        got, digest = fetch(base + "/ok", os.path.join(d, "a.gz"), md5, notes.append, len(payload), pause=lambda s: None)
        resumed = got == len(payload) and digest == md5 and state["ranges"] == [100000]
        got2, _ = fetch(base + "/wrong", os.path.join(d, "b.gz"), md5, notes.append, len(payload), tries=3, pause=lambda s: None)
        mismatch = got2 is None and not os.path.exists(os.path.join(d, "b.gz")) and sum(1 for n in notes if "MD5 differs" in n) == 3
        got3, _ = fetch(base + "/refuse", os.path.join(d, "c.gz"), md5, notes.append, len(payload), tries=1, pause=waits.append)
        refusal = got3 == len(payload) and waits == [300]
    server.shutdown()
    return ("bytes %s" % state["ranges"], resumed, mismatch, refusal)


def self_test():
    """A constructed file, not data: one read that holds a 31-mer of the element and two that do not."""
    ref = orc.reference()
    hit, miss = ref[100:200], "ACGT" * 25
    bad = 0
    with tempfile.TemporaryDirectory() as d:
        seeds_path = os.path.join(d, "seeds.txt")
        write_seeds(seeds_path)
        gz, out = os.path.join(d, "t.fastq.gz"), os.path.join(d, "t_1.txt")
        with gzip.open(gz, "wt", newline="\n") as fh:
            fh.write("@r1/1\n%s\n+\n%s\n@r2/1\n%s\n+\n%s\n@r3/1\n%s\n+\n%s\n" % (miss, "I" * 100, hit, "I" * 100, miss, "I" * 100))
        rcs = keep_matching(gz, seeds_path, out)
        kept = orc.kept_reads(out)
        text = io.open(out, encoding="utf-8", newline="").read()
        with gzip.open(gz, "wt", newline="\n") as fh:
            fh.write("@r1/1\n%s\n+\n%s\n" % (miss, "I" * 100))
        rcs_empty = keep_matching(gz, seeds_path, out)
        empty_size = os.path.getsize(out)
    single = jobs_of({"run_accession": "SRR1", "fastq_ftp": "host/x/SRR1.fastq.gz", "fastq_bytes": "5", "fastq_md5": "m", "read_count": "1"})
    pair = jobs_of({"run_accession": "SRR1", "fastq_ftp": "host/x/SRR1_1.fastq.gz;host/x/SRR1_2.fastq.gz", "fastq_bytes": "5;6", "fastq_md5": "m;n", "read_count": "1"})
    alpha_seeds, alpha_dir = element("alpha")
    delta_seeds, delta_dir = element("delta")
    both_seeds, both_dir = element("both")
    cohort = whole_cohort()
    fetched = fetch_self_test()
    parsed = parse_reports("run_accession\tfastq_ftp\tfastq_bytes\tfastq_md5\tread_count\nSRR1\thost/SRR1_1.fastq.gz;host/SRR1_2.fastq.gz\t5;6\tm;n\t9\nSRR2\thost/SRR2.fastq.gz\t7\tq\t3\n")
    checks = [("a file that the archive cuts short, once, without an error, is resumed by a range request and arrives with the right MD5 (%s)" % fetched[0], fetched[1]),
              ("a file whose MD5 is not the archive's is thrown away, fetched again from nothing, and given up after the tries", fetched[2]),
              ("a refusal (403) waits and does not count against the file's tries", fetched[3]),
              ("the whole cohort named in one word is the 762 metatranscriptomic runs, each once", len(cohort) == 762 and len(set(cohort)) == 762 and all(r.startswith("SRR") for r in cohort)),
              ("a whole project's report is read once into one row for each run, and a run given there needs no request of its own",
               sorted(parsed) == ["SRR1", "SRR2"] and file_report("SRR2", parsed) is parsed["SRR2"] and len(jobs_of(parsed["SRR1"])) == 2),
              ("both elements at once: the seeds are the union of the two and the folder is its own",
               both_seeds == (alpha_seeds | delta_seeds) and len(both_seeds) == len(alpha_seeds) + len(delta_seeds)
               and both_dir.endswith(os.path.join("reads-cohort", "matching")) and both_dir not in (alpha_dir, delta_dir)),
              ("the matching read is kept and the other two are not", rcs == (0, 0) and kept == [("@r2/1", hit)]),
              ("the second element has seeds of its own and a folder of its own",
               len(delta_seeds) > 1000 and not (delta_seeds & alpha_seeds) and delta_dir != alpha_dir
               and delta_dir.endswith(os.path.join("reads-delta", "matching"))),
              ("the kept file has no carriage returns", "\r" not in text),
              ("a file with no matching read gives an empty file and grep's exit 1", rcs_empty == (0, 1) and empty_size == 0),
              ("a run with one read file is mate 1 and has no mate 2", [j[1] for j in single] == ["1"]),
              ("a run with a pair is mates 1 and 2", [j[1] for j in pair] == ["1", "2"]),
              ("a folder within the repository is inside it", inside(os.path.join(os.path.dirname(HERE), "analysis", "x"), os.path.dirname(HERE))),
              ("a folder beside the repository is not", not inside(os.path.join(os.path.dirname(os.path.dirname(HERE)), "elsewhere"), os.path.dirname(HERE))),
              ("a folder on another drive is not, and does not stop the run", not inside(("C:" if os.path.splitdrive(HERE)[0].upper() != "C:" else "E:") + os.sep + "work", os.path.dirname(HERE)))]
    for name, good in checks:
        print("  %s %s" % ("ok  " if good else "FAIL", name))
        bad += not good
    print("Self-test: %d of %d constructed cases as expected." % (len(checks) - bad, len(checks)))
    return 1 if bad else 0


if __name__ == "__main__":
    args = sys.argv[1:]
    if "--self-test" in args:
        sys.exit(self_test())
    name, workers = "alpha", 4
    while args[:1] in (["--element"], ["--workers"]):
        if args[0] == "--element":
            name = args[1]
        else:
            workers = int(args[1])
        args = args[2:]
    if len(args) < 2 or args[0] != "--work":
        raise SystemExit(__doc__)
    runs = args[2:]
    if runs == ["--metatranscriptomes"]:
        runs = whole_cohort()
    if not runs:
        raise SystemExit(__doc__)
    run_all(args[1], runs, name, workers)
