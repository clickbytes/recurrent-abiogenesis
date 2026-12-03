#!/usr/bin/env python3
"""Alpha's first-detection fragments at the survey's variant sites; C3 and C6 against single fragments (T-0306, T-0307).

Part 1 (T-0306). Each own fragment of a first detection of alpha is aligned to the 1,167-nucleotide reference as in
obelisk_single_fragments.py (first exact 31-mer, ungapped), and its bases at the called sites of the survey's
lp_SNPs.vcf are read and set beside the bases the VCF's seven carrier donors (2077, 6038, 2068, 5001, 2025, 2071, 3034)
hold there. None of the first-detection donors is among the seven, so the donor's own sequence is not in the file.
The VCF's contig is 1,164 nt, not 1,167, and its coordinates are not the reference's. Sites are placed by matching
the VCF's REF allele on the reference with a piecewise offset (dynamic programming: one point per mismatching site,
1.5 per change of offset); a site is USABLE only if it is a single-base site and the base of the reference at the
placed position equals the VCF's REF (strict) or its first ALT allele (weak). The 13 multi-base sites are not read.
A carrier donor "holds" an allele at a site if any of its runs calls it there.

Part 2 (T-0307). C3 (alpha in 7 to 12 donors) and C6 (first detections after an empty run, at most 3) of Q-001, from
by_run.tsv alone, with and without single-fragment events.

    python analysis/obelisk_first_detection_sites.py [--reads DIR] [--vcf FILE]

Input: by_run.tsv and matching/ of a reads-cohort folder (the complete set is in the integration checkout) and
lp_SNPs.vcf (default: the same checkout's analysis/obelisk-appearance). Absent files are named, not counted. This
reads sequence; it does not say where a fragment came from, and no sequencing batch is held.
"""
import argparse
import collections
import csv
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import obelisk_read_count as orc  # noqa: E402
import obelisk_single_fragments as osf  # noqa: E402

INTEG = "D:/Git/life/external/integration-worktree/analysis/obelisk-appearance"
OFFSETS = range(-505, -480)


def read_vcf(path):
    rows = [l.rstrip("\n").split("\t") for l in open(path, encoding="utf-8") if not l.startswith("##")]
    head, body = rows[0], rows[1:]
    sites = []
    for x in body:
        alleles = [x[3]] + x[4].split(",")
        calls = {}
        for run, cell in zip(head[9:], x[9:]):
            g = cell.split(":")[0]
            calls[run] = int(g) if g.isdigit() else None
        sites.append({"pos": int(x[1]), "alleles": alleles, "calls": calls})
    return head[9:], sites


def place(sites, ref):
    """Offset per site by dynamic programming; returns the list of 0-based reference positions."""
    L = len(ref)
    rr = ref + ref
    n = len(sites)
    INF = 1e9
    cost = [{d: INF for d in OFFSETS} for _ in range(n)]
    back = [{} for _ in range(n)]
    for i, s in enumerate(sites):
        R = s["alleles"][0]
        for d in OFFSETS:
            q = (s["pos"] - 1 + d) % L
            c = 0 if rr[q:q + len(R)] == R else 1
            if i == 0:
                cost[i][d] = c
            else:
                best, arg = INF, None
                for e in OFFSETS:
                    v = cost[i - 1][e] + (0 if e == d else 1.5)
                    if v < best:
                        best, arg = v, e
                cost[i][d] = best + c
                back[i][d] = arg
    d = min(OFFSETS, key=lambda e: cost[n - 1][e])
    offs = [0] * n
    for i in range(n - 1, -1, -1):
        offs[i] = d
        if i:
            d = back[i][d]
    return offs


def usable(sites, offs, ref):
    L = len(ref)
    out = []
    for s, d in zip(sites, offs):
        q = (s["pos"] - 1 + d) % L
        s["q"], s["off"] = q, d
        s["status"] = "multi-base"
        if all(len(a) == 1 for a in s["alleles"]):
            b = ref[q]
            if b == s["alleles"][0]:
                s["status"] = "strict"
            elif b in s["alleles"][1:2]:
                s["status"] = "weak"
            else:
                s["status"] = "not anchored"
        out.append(s)
    return out


def donor_alleles(site, run_donor):
    """{donor: set of allele indices called in any of its runs}"""
    out = collections.defaultdict(set)
    for run, g in site["calls"].items():
        if g is not None:
            out[run_donor[run]].add(g)
    return out


def threshold_stats(rows):
    by = collections.defaultdict(list)
    for r in rows:
        by[r["donor"]].append(r)
    for d in by:
        by[d].sort(key=lambda r: (r["date"], r["run"]))
    return by


def first_det(by, t):
    """donors with a first detection at threshold t: first positive run (>= t own fragments) preceded by a counted run."""
    out = []
    for d, runs in sorted(by.items()):
        for i, r in enumerate(runs):
            if int(r["alpha_own"]) >= t:
                if i > 0:
                    out.append((d, r))
                break
    return out


def part2(rows):
    by = threshold_stats(rows)
    print("\nPART 2 (T-0307): C3 and C6 of the whole-cohort count, alpha, own fragments, %d runs, %d donors" % (len(rows), len(by)))
    pos1 = [d for d, runs in by.items() if any(int(r["alpha_own"]) >= 1 for r in runs)]
    print("C3 as registered (donors with at least one own fragment in some run): %d (band 7 to 12)" % len(pos1))
    print("C3 with a positive run needing t own fragments (donor counted if any run reaches t):")
    for t in (1, 2, 3, 4, 6, 8):
        n = sum(1 for d, runs in by.items() if any(int(r["alpha_own"]) >= t for r in runs))
        print("  t=%d: %d donors%s" % (t, n, "  (inside 7 to 12)" if 7 <= n <= 12 else "  (outside 7 to 12)"))
    # donors whose only positive evidence is a single own fragment in a single run
    only1 = [d for d, runs in by.items() if sum(1 for r in runs if int(r["alpha_own"]) > 0) == 1
             and max(int(r["alpha_own"]) for r in runs) == 1]
    print("Donors whose only positive evidence is one own fragment in one run: %d" % len(only1))
    print("C3 without them: %d donors (band 7 to 12: %s)" % (len(pos1) - len(only1), "inside" if 7 <= len(pos1) - len(only1) <= 12 else "outside"))
    twice = [d for d, runs in by.items() if sum(1 for r in runs if int(r["alpha_own"]) > 0) >= 2]
    print("Donors positive (any own fragment) in two or more runs: %d" % len(twice))
    fd = first_det(by, 1)
    single = [(d, r) for d, r in fd if int(r["alpha_own"]) == 1]
    print("C6 as registered (first detections after an empty run, at most 3): %d" % len(fd))
    print("  of them on one own fragment: %d; on more: %d" % (len(single), len(fd) - len(single)))
    print("  with the single-fragment events removed outright: %d (at most 3: %s)" % (len(fd) - len(single), "held" if len(fd) - len(single) <= 3 else "failed"))
    for t in (2, 3, 4, 6, 8):
        n = len(first_det(by, t))
        print("  positive run needs %d own fragments: %d first detections (%s)" % (t, n, "held" if n <= 3 else "failed"))
    # a donor 'positive in the first run' under t is a carrier; first_det above excludes first-run positives only at
    # i == 0 of the first run reaching t, so a donor whose first run is a single fragment and later runs reach t is
    # counted at its later run; this is followup.txt's rule.


def part1(args):
    runs_v, sites = read_vcf(args.vcf)
    ref = orc.reference()
    with open(os.path.join(args.reads, "by_run.tsv"), encoding="utf-8") as fh:
        rows = list(csv.DictReader(fh, delimiter="\t"))
    run_donor = {r["run"]: r["donor"] for r in rows}
    carriers = sorted({run_donor[r] for r in runs_v})
    offs = place(sites, ref)
    sites = usable(sites, offs, ref)
    st = collections.Counter(s["status"] for s in sites)
    print("PART 1 (T-0306): first-detection fragments of alpha at the %d sites of lp_SNPs.vcf (%d runs of %d carrier donors: %s)" % (
        len(sites), len(runs_v), len(carriers), ", ".join(carriers)))
    print("VCF contig 1,164 nt; reference %d nt. Placement offsets (pos + offset = 0-based reference position): %s" % (
        len(ref), ", ".join("%d x%d" % (o, n) for o, n in sorted(collections.Counter(offs).items()))))
    print("Sites: %d single-base anchored by REF (strict), %d by first ALT (weak), %d single-base not anchored, %d multi-base." % (
        st["strict"], st["weak"], st["not anchored"], st["multi-base"]))
    use = [s for s in sites if s["status"] in ("strict", "weak")]
    byq = {s["q"]: s for s in use}
    for s in sites:
        s["donors"] = donor_alleles(s, run_donor)
    informative = [s for s in use if len({frozenset(v) for v in s["donors"].values()}) > 1]
    print("Usable sites: %d; of them, carriers' called alleles differ among donors at %d." % (len(use), len(informative)))

    firsts = osf.first_detections(rows)
    print("\n%d first detections; each own fragment, each mate. 'covers' = usable sites inside the mate; base = the read's base on the "
          "reference strand; 'allele' = REF, ALTn or other; holders = carrier donors with that allele called in any run." % len(firsts))
    L = len(ref)
    seeds = orc.seeds_of(ref)
    summary = []
    for donor, r in firsts:
        path = os.path.join(args.reads, "matching", "%s_1.txt" % r["run"])
        kind = "single" if int(r["alpha_own"]) == 1 else "%d own fragments" % int(r["alpha_own"])
        if not os.path.exists(path):
            print("%s %s: file absent, not counted" % (donor, r["run"]))
            continue
        frags = collections.OrderedDict()
        for header, seq in orc.kept_reads(path):
            frags.setdefault(orc.fragment(header), []).append((header, seq))
        for name, mates in frags.items():
            if not any(2 * orc.element_kmers(q, seeds) >= max(1, len(q) - orc.K + 1) for _, q in mates):
                continue
            lines, cov, excluded, diff_sites, alts = [], 0, set(), 0, 0
            total_ref_mism, mism_at_vcf = 0, 0
            for header, seq in mates:
                a = osf.align(seq, ref)
                if a is None:
                    lines.append("    /%s no exact 31-mer on either strand" % header[-1])
                    continue
                strand, start, mm = a
                q = seq if strand == "+" else orc.reverse_complement(seq)
                for i, b in enumerate(q):
                    pos = (start + i) % L
                    if b != ref[pos]:
                        total_ref_mism += 1
                        if pos in byq:
                            mism_at_vcf += 1
                    if pos not in byq:
                        continue
                    s = byq[pos]
                    cov += 1
                    al = s["alleles"]
                    name_a = "REF" if b == al[0] else ("ALT%d" % al.index(b) if b in al else "other")
                    idx = al.index(b) if b in al else None
                    holders = sorted(d for d, v in s["donors"].items() if idx is not None and idx in v)
                    called = sorted(s["donors"])
                    informative_here = len({frozenset(v) for v in s["donors"].values()}) > 1
                    if informative_here:
                        diff_sites += 1
                    if idx is not None:
                        # a donor with a call at this site that does not hold the base is excluded as the source
                        excluded |= {d for d in called if d not in holders}
                        if idx > 0:
                            alts += 1
                    lines.append("    /%s vcf pos %4d ref pos %4d %s %s base %s %-5s holders %s of %d called%s" % (
                        header[-1], s["pos"], pos, strand, s["status"], b, name_a, ",".join(holders) or "-", len(called),
                        "" if informative_here else " (carriers agree)"))
            print("%s %s %s (%s) fragment %s: covers %d usable sites, %d where carriers differ; mismatches to reference %d, at VCF sites %d; non-REF alleles %d; carriers not excluded: %s" % (
                donor, r["run"], r["date"], kind, name.split(".")[-1], cov, diff_sites, total_ref_mism, mism_at_vcf, alts,
                ",".join(d for d in carriers if d not in excluded) or "none"))
            for l in lines:
                print(l)
            summary.append({"donor": donor, "single": kind == "single", "cov": cov, "diff": diff_sites, "excl": excluded, "alts": alts,
                            "mm": total_ref_mism, "mm_vcf": mism_at_vcf,
                            "other": sum(1 for l in lines if " other " in l), "n": sum(1 for l in lines if "vcf pos" in l)})
    print("\nSummary over own fragments of first detections (single-fragment first detections separately)")
    for label, sel in (("single-fragment events", [s for s in summary if s["single"]]),
                       ("all first-detection fragments", summary)):
        n = len(sel)
        cov0 = sum(1 for s in sel if s["cov"] > 0)
        diff0 = sum(1 for s in sel if s["diff"] > 0)
        nodiff = sum(1 for s in sel if s["diff"] == 0)
        narrows = sum(1 for s in sel if 0 < len(s["excl"]) < len(carriers))
        allx = sum(1 for s in sel if len(s["excl"]) == len(carriers))
        altf = sum(1 for s in sel if s["alts"] > 0)
        nothing = sum(1 for s in sel if s["cov"] > 0 and not s["excl"])
        dist = collections.Counter(len(carriers) - len(s["excl"]) for s in sel)
        print("    carriers not excluded, per fragment: %s" % ", ".join("%d carriers x%d" % (k, v) for k, v in sorted(dist.items())))
        bases = sum(s["n"] for s in sel)
        other = sum(s["other"] for s in sel)
        mm = sum(s["mm"] for s in sel)
        mmv = sum(s["mm_vcf"] for s in sel)
        print("  %s: %d fragments; %d cover at least one usable site (%d cover none and decide nothing); %d cover a site where "
              "carriers' alleles differ among donors" % (label, n, cov0, n - cov0, diff0))
        print("    of those covering a site: %d exclude no carrier donor (fit all seven, decide nothing between them); %d exclude some but "
              "not all carriers; %d exclude every carrier; %d hold at least one non-REF (ALT) allele"
              % (nothing, narrows, allx, altf))
        print("    bases read at usable sites %d, of which %d outside REF and the VCF's ALT alleles (%.0f%% REF or ALT); "
              "mismatches to the reference %d, at VCF sites %d" % (bases, other, 100.0 * (bases - other) / bases if bases else 0, mm, mmv))
    return rows


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--reads", default=INTEG + "/reads-cohort")
    ap.add_argument("--vcf", default=INTEG + "/lp_SNPs.vcf")
    args = ap.parse_args()
    print("Folder read: %s; VCF %s" % (args.reads, args.vcf))
    rows = part1(args)
    part2(rows)


if __name__ == "__main__":
    main()
