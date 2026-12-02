#!/usr/bin/env python3
"""Reads of Obelisk-alpha counted in 47 runs, against the survey's table.

(Four runs in version 5.18, three more in 5.20, and forty in the version that records the third
test and the second stage of the sample of donors: THIRD and FOURTH below.)

Question Q-001. The appearance count of analysis/obelisk_appearance.py rests on
a 0 in the survey's per-sample table being an absence, and version 5.17 showed
that one such 0 was not. This counts the reads themselves in the two runs the
two first detections rest on, and in the two positive runs that follow them as
the control. A second test, in version 5.20, counts them in the three runs the
remaining return and the losses rest on.

Inputs, under analysis/obelisk-appearance/reads/, with sources and checksums
in that directory's README:

  alpha_sanguinis.fa   the deposit's reference file; the record used is the
                       full nucleotide sequence of Obelisk-alpha, 1167 nt
  files.tsv            run, mate, bytes and MD5 of each read file as fetched,
                       beside the archive's own bytes and MD5
  matching/RUN_M.txt   every read of that file whose sequence holds an exact
                       31-mer of the element, with its header line, as
                       extracted by the command in the README

What is computed here, from those bytes alone: each kept read is checked again
against the reference (how many of its 31-mers are the element's), and the
kept reads are counted per run as mates and as pairs. A pair is one fragment;
it counts if either mate matches.

What this cannot check: that the extraction kept every matching read. That
step ran outside this script, on files too large to commit; its command and
the checksums of what it read are recorded so that it can be repeated.

    python analysis/obelisk_read_count.py              the result
    python analysis/obelisk_read_count.py --self-test  synthetic cases, labelled as such
"""

import io
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(HERE, "obelisk-appearance", "reads")
K = 31
COMPLEMENT = {"A": "T", "C": "G", "G": "C", "T": "A", "N": "N"}

# run, donor, role, reads the survey's table implies (content x archive reads)
RUNS = [("SRR5949120", "2071", "positive, the control", 49),
        ("SRR5949435", "3034", "positive, the control", 13),
        ("SRR5949222", "2071", "the earlier sample, 0 in the table", 0),
        ("SRR5949148", "3034", "the earlier sample, 0 in the table", 0),
        # the second test, version 5.20: the zeros the return and the losses rest on
        ("SRR5949284", "2025", "0 in the table; loss and the return", 0),
        ("SRR5949586", "2071", "0 in the table; a loss", 0),
        ("SRR5950377", "3034", "0 in the table; a loss", 0)]

# The third test, predicted in version 5.79 before any of its read files was fetched: ten zeros of the
# survey's table, and one run each of six donors the table does not list. run, donor, date, role.
THIRD = [("SRR5950426", "2068", "2015-10-05", "control: a zero with depth in the variant file"),
         ("SRR5950375", "2071", "2015-09-16", "a zero after the loss"),
         ("SRR5950383", "2071", "2016-01-19", "a zero after the loss"),
         ("SRR5963925", "2071", "2016-01-27", "a zero after the loss"),
         ("SRR5950464", "2071", "2016-02-02", "a zero after the loss"),
         ("SRR5950281", "2071", "2016-02-29", "a zero after the loss"),
         ("SRR5950429", "2071", "2016-07-06", "a zero after the loss"),
         ("SRR5949267", "3034", "2015-06-23", "the zero before the examined zero"),
         ("SRR5950332", "3034", "2015-12-11", "a zero after the loss"),
         ("SRR5950460", "3034", "2016-02-02", "a zero after the loss"),
         ("SRR5950270", "2079", "2015-11-03", "a donor the table does not list"),
         ("SRR5949424", "3009", "2015-01-06", "a donor the table does not list"),
         ("SRR5950295", "2083", "2016-06-28", "a donor the table does not list"),
         ("SRR5949484", "3006", "2014-11-25", "a donor the table does not list"),
         ("SRR5949159", "3001", "2014-08-05", "a donor the table does not list"),
         ("SRR5950289", "2085", "2016-06-01", "a donor the table does not list")]

# The second stage of the sample of donors, drawn and predicted in version 5.94 before any count of
# either stage was seen: the deepest run of each of 24 further donors the table does not list.
FOURTH = [("SRR5949417", "3002", "2015-01-06"), ("SRR5949130", "6009", "2015-04-28"),
          ("SRR5950321", "3031", "2015-11-23"), ("SRR5949470", "2014", "2014-08-13"),
          ("SRR5950445", "2072", "2016-02-17"), ("SRR5950366", "4031", "2015-12-01"),
          ("SRR5949410", "3015", "2015-07-08"), ("SRR5949243", "4040", "2015-08-04"),
          ("SRR5949382", "6017", "2015-04-03"), ("SRR5950451", "6028", "2015-10-08"),
          ("SRR5949502", "3030", "2015-07-28"), ("SRR5949539", "4024", "2015-01-27"),
          ("SRR5950327", "4043", "2015-11-20"), ("SRR5949328", "2027", "2014-12-17"),
          ("SRR5950339", "3037", "2015-09-10"), ("SRR5950458", "2097", "2016-02-08"),
          ("SRR5949378", "5009", "2015-03-31"), ("SRR5949278", "2042", "2014-09-03"),
          ("SRR5950318", "6035", "2016-06-29"), ("SRR5949286", "2041", "2014-08-28"),
          ("SRR5949295", "5013", "2015-04-09"), ("SRR5950387", "6033", "2016-01-05"),
          ("SRR5949156", "4008", "2014-08-05"), ("SRR5949341", "4030", "2015-05-12")]

# Runs counted on one read file, each with the reason. A fragment of such a run is seen only if the
# mate that was read holds a 31-mer of the element, so its count is a lower floor than a paired run's.
ONE_FILE = {"SRR5949424": "the archive holds one read file for this run",
            "SRR5949378": "the archive holds one read file for this run",
            "SRR5950339": "the archive holds one read file for this run",
            "SRR5950451": "the archive holds one read file for this run",
            "SRR5950270": "the archive lists a second read file and serves none at its address"}


def reverse_complement(s):
    return "".join(COMPLEMENT[c] for c in reversed(s))


def seeds_of(sequence):
    """Every 31-mer of a circular sequence, on both strands."""
    circle = sequence + sequence[:K - 1]
    out = set()
    for i in range(len(sequence)):
        kmer = circle[i:i + K]
        out.add(kmer)
        out.add(reverse_complement(kmer))
    return out


def reference():
    with io.open(os.path.join(DATA, "alpha_sanguinis.fa"), encoding="utf-8") as fh:
        text = fh.read()
    for record in text.split(">")[1:]:
        head, _, body = record.partition("\n")
        if "alpha" in head and "full_nt" in head:
            return body.replace("\n", "").replace("\r", "").upper().replace("U", "T")
    raise SystemExit("alpha_sanguinis.fa: no record for the full sequence of alpha")


def kept_reads(path):
    """Header and sequence of each kept read. grep -B1 separates groups with a line of --."""
    reads, header = [], None
    with io.open(path, encoding="utf-8") as fh:
        for line in fh:
            line = line.rstrip("\n").rstrip("\r")
            if not line or line == "--":
                header = None
            elif line.startswith("@") and header is None:
                header = line
            else:
                reads.append((header, line))
                header = None
    return reads


def fragment(header):
    """The fragment a mate belongs to: the header's first field without a /1 or /2."""
    name = header[1:].split()[0]
    return name[:-2] if name.endswith(("/1", "/2")) else name


def element_kmers(sequence, seeds):
    return sum(1 for i in range(len(sequence) - K + 1) if sequence[i:i + K] in seeds)


def count(run, seeds, data=None, one_file=None):
    """Kept reads of one run: ([mate 1, mate 2], fragments, fewest element 31-mers in a kept read).

    A run recorded as counted on one file gives None for its second mate; a second file found for
    such a run, or a file missing for any other, stops the count."""
    data = DATA if data is None else data
    one_file = ONE_FILE if one_file is None else one_file
    mates, fragments, weakest = [], set(), None
    for mate in ("1", "2"):
        path = os.path.join(data, "matching", "%s_%s.txt" % (run, mate))
        if mate == "2" and run in one_file:
            if os.path.exists(path):
                raise SystemExit("%s: a second file is kept for a run recorded as counted on one" % run)
            mates.append(None)
            continue
        if not os.path.exists(path):
            raise SystemExit("%s_%s: no kept file, and the run is not recorded as counted on one" % (run, mate))
        reads = kept_reads(path)
        good = 0
        for header, sequence in reads:
            if set(sequence) - set("ACGTN"):
                raise SystemExit("%s_%s: a kept line is not a sequence: %s" % (run, mate, sequence[:40]))
            n = element_kmers(sequence, seeds)
            if n == 0:
                raise SystemExit("%s_%s: a kept read holds no 31-mer of the element" % (run, mate))
            if header is None:
                raise SystemExit("%s_%s: a kept read has no header line" % (run, mate))
            weakest = n if weakest is None else min(weakest, n)
            fragments.add(fragment(header))
            good += 1
        mates.append(good)
    return mates, len(fragments), weakest


def files_agree():
    """Every fetched file has the archive's size and MD5."""
    with io.open(os.path.join(DATA, "files.tsv"), encoding="utf-8") as fh:
        rows = [l.rstrip("\n").split("\t") for l in fh if l.strip()]
    head, rows = rows[0], rows[1:]
    bad = [r for r in rows if dict(zip(head, r))["bytes_fetched"] != dict(zip(head, r))["bytes_archive"]
           or dict(zip(head, r))["md5_fetched"] != dict(zip(head, r))["md5_archive"]]
    # every run that is counted has a row for each file it is counted on, and no other
    have = sorted((dict(zip(head, r))["run"], dict(zip(head, r))["mate"]) for r in rows)
    want = sorted((run, mate) for run in [r[0] for r in RUNS + THIRD + FOURTH]
                  for mate in (("1",) if run in ONE_FILE else ("1", "2")))
    if have != want:
        raise SystemExit("files.tsv and the runs counted differ: %s"
                         % sorted(set(have) ^ set(want)))
    return len(rows), bad


def report():
    seeds = seeds_of(reference())
    n, bad = files_agree()
    print("Reference: Obelisk-alpha, %d nt, %d distinct 31-mers on both strands of the circle."
          % (len(reference()), len(seeds)))
    print("Read files fetched: %d; size and MD5 equal to the archive's for %d." % (n, n - len(bad)))
    if bad:
        raise SystemExit("a fetched file differs from the archive's record: %s" % bad)
    print("\n  run         donor  role                                 table implies  "
          "mate 1  mate 2  pairs  fewest element 31-mers in a kept read")
    result = {}
    for run, donor, role, implied in RUNS:
        mates, pairs, weakest = count(run, seeds)
        result[run] = pairs
        print("  %s  %s   %-36s %13d  %6d  %6d  %5d  %s"
              % (run, donor, role, implied, mates[0], mates[1], pairs,
                 "-" if weakest is None else weakest))
    later = set()
    for mate in ("1", "2"):
        for _header, sequence in kept_reads(os.path.join(DATA, "matching", "SRR5949120_%s.txt" % mate)):
            for i in range(len(sequence) - K + 1):
                later.add(sequence[i:i + K])
                later.add(reverse_complement(sequence[i:i + K]))
    print("\nThe two fragments in SRR5949222, mate by mate: its 31-mers, how many are the")
    print("reference's, and how many occur in the kept reads of the same donor's sample")
    print("eleven days later (SRR5949120).")
    for mate in ("1", "2"):
        for header, sequence in kept_reads(os.path.join(DATA, "matching", "SRR5949222_%s.txt" % mate)):
            kmers = [sequence[i:i + K] for i in range(len(sequence) - K + 1)]
            print("  %-22s %3d 31-mers  %3d the reference's  %3d in the later sample"
                  % (fragment(header) + "/" + mate, len(kmers),
                     sum(k in seeds for k in kmers), sum(k in later for k in kmers)))
    print("Two of the four mates differ from the reference where the same donor's later")
    print("sample agrees with them. That is what presence in this donor predicts. It does not")
    print("exclude a stray read from another library that carries the same variants.")
    print("\nThe prediction, written in version 5.16 before any read file was opened:")
    verdicts = [("SRR5949120 within a factor of two of about 49", 24.5 <= result["SRR5949120"] <= 98),
                ("SRR5949435 within a factor of two of about 13", 6.5 <= result["SRR5949435"] <= 26),
                ("SRR5949222 shows none", result["SRR5949222"] == 0),
                ("SRR5949148 shows none, or at most two", result["SRR5949148"] <= 2)]
    for text, held in verdicts:
        print("  %-48s %s" % (text, "held" if held else "FAILED"))
    print("Counted in pairs, the unit in which the table's figure was implied. The")
    print("prediction did not name its unit; mates are shown beside it.")
    print("\nThe prediction of version 5.18, written before the three further runs were opened:")
    second = [("SRR5949284 holds at least one fragment", result["SRR5949284"] >= 1),
              ("SRR5950377 holds none", result["SRR5950377"] == 0)]
    for text, held in second:
        print("  %-48s %s" % (text, "held" if held else "FAILED"))
    print("  %-48s %d fragments" % ("SRR5949586, on which no prediction was made:",
                                    result["SRR5949586"]))

    def show(mate):
        return "%6s" % ("-" if mate is None else mate)

    print("\nThe third test, predicted in version 5.79 before any of its read files was fetched:")
    print("  run         donor  date        role                                            "
          "mate 1  mate 2  pairs")
    third = {}
    for run, donor, when, role in THIRD:
        mates, pairs, _weakest = count(run, seeds)
        third[run] = pairs
        print("  %s  %s   %s  %-46s  %s  %s  %5d" % (run, donor, when, role, show(mates[0]), show(mates[1]), pairs))
    for run in sorted(ONE_FILE):
        print("  %s is counted on one read file: %s." % (run, ONE_FILE[run]))
    control = third["SRR5950426"]
    later_2071 = [r for r, d, _w, role in THIRD if d == "2071"]
    zeros_3034 = [r for r, d, _w, role in THIRD if d == "3034"]
    unlisted = [r for r, _d, _w, role in THIRD if role == "a donor the table does not list"]
    held_2071 = [r for r in later_2071 if third[r]]
    held_3034 = [r for r in zeros_3034 if third[r]]
    held_six = [r for r in unlisted if third[r]]
    parts = [("1. the control holds at least one fragment", control >= 1, "%d fragments" % control),
             ("2. donor 2071, six later zeros: at most one holds a fragment", len(held_2071) <= 1,
              "%d of %d hold one%s" % (len(held_2071), len(later_2071),
                                      ": " + ", ".join(held_2071) if held_2071 else "")),
             ("3. donor 3034, three zeros: none holds a fragment", not held_3034,
              "%d of %d hold one%s" % (len(held_3034), len(zeros_3034),
                                      ": " + ", ".join(held_3034) if held_3034 else "")),
             ("4. six donors the table does not list: none holds a fragment", not held_six,
              "%d of %d hold one%s" % (len(held_six), len(unlisted),
                                      ": " + ", ".join(held_six) if held_six else ""))]
    for text, held, detail in parts:
        print("  %-62s %-6s %s" % (text, "held" if held else "FAILED", detail))

    # Added after the count was seen, and so exploratory: whose version of the element the two
    # fragments of SRR5950332 carry. A read's 31-mers that are not the reference's are its variants.
    def kmers_of(run):
        out = set()
        for mate in ("1", "2"):
            path = os.path.join(DATA, "matching", "%s_%s.txt" % (run, mate))
            if os.path.exists(path):
                for _header, sequence in kept_reads(path):
                    for i in range(len(sequence) - K + 1):
                        out.add(sequence[i:i + K])
                        out.add(reverse_complement(sequence[i:i + K]))
        return out

    others = [("this donor's positive sample of August 2015 (SRR5949435)", kmers_of("SRR5949435")),
              ("donor 2071 (SRR5949120)", kmers_of("SRR5949120")),
              ("donor 2025 (SRR5949284)", kmers_of("SRR5949284")),
              ("donor 2068 (SRR5950426)", kmers_of("SRR5950426"))]
    print("\nExploratory, added after the count was seen: the two fragments in SRR5950332 (donor 3034,")
    print("11 December 2015), mate by mate. For each: its 31-mers that are the reference's and those that")
    print("are not, and how many of each occur in the kept reads of four other samples.")
    for mate in ("1", "2"):
        for header, sequence in kept_reads(os.path.join(DATA, "matching", "SRR5950332_%s.txt" % mate)):
            kmers = [sequence[i:i + K] for i in range(len(sequence) - K + 1)]
            ref = [k for k in kmers if k in seeds]
            var = [k for k in kmers if k not in seeds]
            print("  %s/%s: %d the reference's, %d not" % (fragment(header), mate, len(ref), len(var)))
            for name, held_there in others:
                print("      %-58s %2d of the reference's, %2d of the others"
                      % (name, sum(k in held_there for k in ref), sum(k in held_there for k in var)))
    print("One mate of one fragment shares variants with this donor's own earlier sample and with no other")
    print("sample counted, which is what presence in the donor predicts. The earlier sample holds 11")
    print("fragments and covers little of the element, so most of the comparison cannot be made. A stray")
    print("read from this donor's own earlier library is not excluded: the archive's read names do not")
    print("carry the run and the lane.")

    print("\nThe second stage of the sample of donors, drawn and predicted in version 5.94 before any")
    print("count of either stage was seen: the deepest run of each of 24 further unlisted donors.")
    print("  run         donor  date        mate 1  mate 2  pairs")
    fourth = {}
    for run, donor, when in FOURTH:
        mates, pairs, _weakest = count(run, seeds)
        fourth[run] = pairs
        print("  %s  %s   %s  %s  %s  %5d" % (run, donor, when, show(mates[0]), show(mates[1]), pairs))
    held_24 = [r for r in fourth if fourth[r]]
    print("  %-62s %-6s %s" % ("none of the 24 holds a fragment", "held" if not held_24 else "FAILED",
                               "%d of %d hold one%s" % (len(held_24), len(fourth),
                                                       ": " + ", ".join(held_24) if held_24 else "")))
    print("Of the 30 donors the survey's table does not list, asked once each: %d hold at least one"
          % (len(held_six) + len(held_24)))
    print("fragment of the element in the run asked.")
    return 0


def self_test():
    """Synthetic sequences, not data."""
    ref = "ACGTTGCAAGGCTTACCGATAGCTAGGATCCATGCAAGTCCGATTAGGCATCGA"
    seeds = seeds_of(ref)
    inside = ref[5:45]
    across = ref[-20:] + ref[:20]
    checks = [("a read from inside the sequence matches", element_kmers(inside, seeds) == 10),
              ("its reverse complement matches as often",
               element_kmers(reverse_complement(inside), seeds) == 10),
              ("a read across the join of the circle matches", element_kmers(across, seeds) == 10),
              ("a read of one base repeated does not", element_kmers("A" * 60, seeds) == 0),
              ("a read shorter than 31 cannot match", element_kmers(ref[:30], seeds) == 0),
              ("both header styles give one fragment",
               fragment("@SRR1.7/1") == fragment("@SRR1.7/2") == fragment("@SRR1.7 7 length=101"))]
    # a run counted on one read file, and a run whose second file is simply missing
    import shutil
    import tempfile
    work = tempfile.mkdtemp()
    try:
        os.mkdir(os.path.join(work, "matching"))
        for name in ("ONE_1.txt", "PAIR_1.txt"):
            with io.open(os.path.join(work, "matching", name), "w", encoding="utf-8", newline="\n") as fh:
                fh.write("@X.1/1\n" + inside + "\n")
        mates, pairs, weakest = count("ONE", seeds, data=work, one_file={"ONE": "constructed"})
        checks.append(("a run recorded as counted on one file is counted on it",
                       (mates, pairs, weakest) == ([1, None], 1, 10)))
        try:
            count("PAIR", seeds, data=work, one_file={})
            stopped = False
        except SystemExit:
            stopped = True
        checks.append(("a run with a file missing and no record of why is refused", stopped))
        with io.open(os.path.join(work, "matching", "ONE_2.txt"), "w", encoding="utf-8", newline="\n") as fh:
            fh.write("")
        try:
            count("ONE", seeds, data=work, one_file={"ONE": "constructed"})
            stopped = False
        except SystemExit:
            stopped = True
        checks.append(("a second file found for a run recorded as counted on one is refused", stopped))
    finally:
        shutil.rmtree(work, ignore_errors=True)
    bad = 0
    for name, good in checks:
        print("  %s %s" % ("ok  " if good else "FAIL", name))
        bad += not good
    print("Self-test: %d of %d synthetic cases as expected." % (len(checks) - bad, len(checks)))
    return 1 if bad else 0


if __name__ == "__main__":
    for stream in (sys.stdout, sys.stderr):
        try:
            stream.reconfigure(encoding="utf-8", errors="replace")
        except (AttributeError, ValueError):
            pass
    sys.exit(self_test() if "--self-test" in sys.argv else report())
