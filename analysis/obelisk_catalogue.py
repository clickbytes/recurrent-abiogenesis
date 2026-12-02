"""A first catalogue of a whole class in a cohort, by the assemblies of the survey that named the class.

Section: Section 18.1, step 11, whose hit decision D-0038 restated; question Q-001 (version 5.117 for the
design and what is expected, version 5.118 for the result).

The question: in the cohort of Q-001, which clusters of obelisks did the survey assemble in which
metatranscriptomes, how many of those are appearances, and are the appearances orphans more often than
the calibration of Q-049 allows?

Inputs
  calibration/obelisks.tsv.gz           the survey's 7,202 obelisks with the clusters it put them in
                                        (source and checksum in calibration/README.md)
  calibration/obelisk_runs.tsv.gz       for each of them, the survey's column experiment_ID, which names the
                                        run the obelisk was assembled from
  obelisk-appearance/ena_read_run.tsv   the cohort's runs with donor and date
                                        (source in obelisk-appearance/README.md)

What is counted
  a detection     an obelisk of the survey's table whose experiment_ID names a metatranscriptome of the cohort
  an appearance   the first detection of a cluster in a donor, when the donor has at least one metatranscriptome
                  of an earlier date. A cluster detected in a donor's first sample is present, not appearing
  an orphan       a cluster that, hidden, has no relative in another cluster at the threshold read
                  (relatedness_calibration.py, 40 columns at 85 percent)
  the test        Fisher's exact test, one-sided: are orphans a larger share of the appearing clusters than of
                  the other clusters of the table (two_pictures.py)

Assumptions, each of which the result leans on
  * A metatranscriptome with no obelisk assembled is taken as one in which none was found. The survey's
    table does not say which runs it searched, and an obelisk too thin to assemble is not in it. So an
    appearance here is a first assembly, which arrival, a return from below what assembly sees, and a
    beginning all give. It is weaker than the rule of Q-001, which asks for a sample counted and found empty.
  * A cluster at 80 percent identity, as the survey made it, is the unit, as in the calibration.
  * Dates are the archive's collection dates; two samples of one date are one visit.

    python analysis/obelisk_catalogue.py                       the catalogue and the test
    python analysis/obelisk_catalogue.py --self-test           constructed cases, labelled as such
    python analysis/obelisk_catalogue.py --reduce-runs ARCHIVE write obelisk_runs.tsv.gz from the survey's archive
"""
import gzip
import os
import random
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
if HERE not in sys.path:
    sys.path.insert(0, HERE)
RUNS = os.path.join(HERE, "calibration", "obelisk_runs.tsv.gz")
ACCESSION = re.compile(r"([SED]RR\d+)")
COLUMNS, IDENTITY = 40, 0.85


def reduce_runs(tarball):
    """Write obelisk_runs.tsv.gz: the identifier of each obelisk and the survey's experiment_ID for it."""
    import tarfile
    import relatedness_calibration as rc
    archive = tarfile.open(tarball)
    member = [m for m in archive.getmembers() if m.isfile() and m.name.split("/")[-1] == rc.OBELISK_TABLE]
    if len(member) != 1:
        raise SystemExit("the archive does not hold %s once" % rc.OBELISK_TABLE)
    lines = archive.extractfile(member[0]).read().decode("utf-8", "replace").replace("\r", "").split("\n")
    head = lines[0].split("\t")
    a, b = head.index("Obelisk_ID"), head.index("experiment_ID")
    rows = [(l.split("\t")[a], l.split("\t")[b]) for l in lines[1:] if l.strip()]
    with gzip.GzipFile(RUNS, "wb", mtime=0) as fh:
        fh.write(("\n".join("\t".join(r) for r in rows) + "\n").encode("utf-8"))
    print("wrote %d rows to %s" % (len(rows), os.path.relpath(RUNS, os.path.dirname(HERE))))
    return 0


def run_of(experiment):
    """The run named inside the survey's experiment_ID, or None."""
    m = ACCESSION.search(experiment)
    return m.group(1) if m else None


def load_detections(path=RUNS):
    """({run: {cluster}}, {cluster: number of obelisks}, obelisks with no run named)."""
    by_run, size, nameless = {}, {}, 0
    with gzip.open(path, "rt", encoding="utf-8") as fh:
        for line in fh:
            if not line.strip():
                continue
            ident, experiment = line.rstrip("\n").split("\t")
            cluster = ident.split("_")[1]
            size[cluster] = size.get(cluster, 0) + 1
            run = run_of(experiment)
            if run is None:
                nameless += 1
            else:
                by_run.setdefault(run, set()).add(cluster)
    return by_run, size, nameless


def cohort():
    """({donor: [(date, run)] in order of date}, runs with no donor in their alias)."""
    import obelisk_appearance as oa
    from datetime import date
    series, lost = {}, 0
    for r in oa.read_tsv(os.path.join(oa.DATA, "ena_read_run.tsv")):
        if r["library_source"] != "METATRANSCRIPTOMIC":
            continue
        donor = oa.donor_of(r["sample_alias"])
        if donor is None:
            lost += 1
            continue
        series.setdefault(donor, []).append((date.fromisoformat(r["collection_date"]), r["run_accession"]))
    for donor in series:
        series[donor].sort()
    return series, lost


def appearances(series, by_run):
    """For each donor and each cluster detected in any of its runs: (donor, cluster, date of the first
    detection, visits of an earlier date, visits with a detection, visits in all). An appearance is a row
    whose fourth value is at least one."""
    out = []
    for donor in sorted(series):
        visits = {}
        for day, run in series[donor]:
            visits.setdefault(day, set()).update(by_run.get(run, ()))
        days = sorted(visits)
        for cluster in sorted({c for day in days for c in visits[day]}):
            with_it = [day for day in days if cluster in visits[day]]
            first = with_it[0]
            out.append((donor, cluster, first, len([d for d in days if d < first]), len(with_it), len(days)))
    return out


def donor_years(series):
    """Years between the first and the last metatranscriptome, summed over donors with two dates or more."""
    total = 0.0
    for donor, rows in series.items():
        days = sorted({d for d, _ in rows})
        if len(days) >= 2:
            total += (days[-1] - days[0]).days / 365.25
    return total


def report():
    import relatedness_calibration as rc
    import two_pictures as tp
    if not os.path.isfile(RUNS):
        raise SystemExit("%s is missing; make it with --reduce-runs ARCHIVE" % os.path.relpath(RUNS, os.path.dirname(HERE)))
    by_run, size, nameless = load_detections()
    series, lost = cohort()
    runs = {run for rows in series.values() for _, run in rows}
    visits = sum(len({d for d, _ in rows}) for rows in series.values())
    years = donor_years(series)
    print("The cohort: %d metatranscriptomes of %d donors, %d visits by date; %d runs with no donor in their alias left out."
          % (len(runs), len(series), visits, lost))
    print("Donors with two dates or more: %d, watched for %.1f donor-years between first and last sample."
          % (sum(1 for rows in series.values() if len({d for d, _ in rows}) >= 2), years))
    print("The survey's table: %d obelisks in %d clusters; %d name no run."
          % (sum(size.values()), len(size), nameless))
    here = {run: clusters for run, clusters in by_run.items() if run in runs}
    obelisks_here = 0
    with gzip.open(RUNS, "rt", encoding="utf-8") as fh:
        for line in fh:
            if line.strip() and run_of(line.rstrip("\n").split("\t")[1]) in runs:
                obelisks_here += 1
    clusters_here = sorted({c for clusters in here.values() for c in clusters})
    print("Assembled from this cohort's metatranscriptomes: %d obelisks, in %d runs, of %d clusters."
          % (obelisks_here, len(here), len(clusters_here)))
    print("A metatranscriptome with none is taken as one where none was found; the table does not say which runs were searched.")

    records = rc.load_obelisks()
    index = rc.build_index(records, rc.OBELISK_STEP)
    found = dict((r[0], r[2]) for r in rc.calibrate_clusters(records, index, random.Random(rc.SEED), COLUMNS, IDENTITY, "species"))
    print("The calibration, run again here: %d of %d clusters have a relative in another cluster when hidden."
          % (sum(1 for v in found.values() if v), len(found)))

    rows = appearances(series, here)
    print("\nEvery cluster detected in a donor: the first detection, the visits before it, the visits with it, the donor's visits")
    for donor, cluster, first, before, with_it, days in rows:
        print("  donor %s  cluster %s (%d obelisks in the table, %s)  first %s  %d before  %d of %d visits  %s"
              % (donor, cluster, size[cluster], "a relative when hidden" if found[cluster] else "an orphan when hidden",
                 first.isoformat(), before, with_it, days, "APPEARANCE" if before >= 1 else "present at the first sample"))
    pairs = len(rows)
    app = [r for r in rows if r[3] >= 1]
    alpha = [r for r in rows if r[1] == "000001"]
    print("\nPairs of donor and cluster: %d, of which of the cluster of Obelisk-alpha: %d." % (pairs, len(alpha)))
    print("Appearances by assembly: %d, in %d donors, of %d clusters." % (len(app), len({r[0] for r in app}), len({r[1] for r in app})))
    if years > 0:
        rate = len(app) / years
        print("That is %.3f for every donor-year watched%s" % (rate, "; at that yield, 300 appearances need %.0f donor-years." % (300 / rate) if rate > 0 else "."))

    appearing = {r[1] for r in app}
    o = sum(1 for r in app if not found[r[1]])
    r_ = len(app) - o
    rest = [c for c in found if c not in appearing]
    co = sum(1 for c in rest if not found[c])
    cr = len(rest) - co
    print("\nThe test of the restated hit of step 11. Orphans among the appearances: %d of %d." % (o, len(app)))
    print("Orphans among the %d other clusters of the table: %d (%.3f)." % (len(rest), co, co / float(len(rest))))
    if app:
        p = tp.fisher_greater(o, r_, co, cr)
        print("Fisher's exact test, one-sided, that orphans are a larger share of the appearances: p = %.3f" % p)
        rho = cr / float(len(rest))
        rng = random.Random(tp.SEED)
        for ratio in (0.1, 0.3, 1.0):
            print("  the power of this test with %d appearances, if there were %.1f beginnings for every arrival: %.2f"
                  % (len(app), ratio, tp.cohort_power(rho, ratio, len(rest), len(app), rng, 2000)))
    else:
        print("No appearance, so there is nothing to test.")

    print("\nEverything below was added after the lines above had been seen, and none of it was predicted.")
    print("\nThe survey's own table of the content of Obelisk-alpha by run (obelisk-appearance/alpha_by_run.tsv),")
    print("set beside the assemblies of its cluster. A content above zero is the survey's count of reads of the element.")
    import obelisk_appearance as oa
    table = oa.read_tsv(os.path.join(oa.DATA, "alpha_by_run.tsv"))
    column = [k for k in table[0] if k.startswith("Obelisk-alpha relative")][0]
    content = dict((r["SRA (Lloyd-Price et al. 2019)"], float(r[column])) for r in table)
    donor_of_run = dict((run, donor) for donor, visits_ in series.items() for _, run in visits_)
    by_content = sorted({donor_of_run[run] for run, c in content.items() if c > 0})
    by_assembly = sorted({r[0] for r in alpha})
    positive = [run for run, c in content.items() if c > 0]
    print("  donors with the element by content: %d (%s); donors with an obelisk of its cluster assembled: %d (%s)"
          % (len(by_content), ", ".join(by_content), len(by_assembly), ", ".join(by_assembly)))
    print("  runs with content above zero: %d, of which with an obelisk of its cluster assembled: %d"
          % (len(positive), sum(1 for run in positive if "000001" in here.get(run, ()))))
    standing = 0
    for donor, cluster, first, before, with_it, days in app:
        if cluster != "000001":
            continue
        earlier = [(day, run, content[run]) for day, run in series[donor] if day < first and content.get(run, 0) > 0]
        if earlier:
            print("  donor %s, first assembled %s: the element was there before, by content, on %s. Not an appearance."
                  % (donor, first.isoformat(), ", ".join("%s (%.2e)" % (day.isoformat(), c) for day, _, c in earlier)))
        else:
            standing += 1
            print("  donor %s, first assembled %s: no earlier sample has content above zero." % (donor, first.isoformat()))
    checked = sum(1 for r in app if r[1] == "000001")
    print("  appearances by assembly of this cluster that the content leaves standing: %d of %d" % (standing, checked))
    print("  The other cluster's first assemblies cannot be checked so: no table of its content by run is held.")
    same = {}
    for donor, cluster, first, before, with_it, days in app:
        same.setdefault((cluster, first), []).append(donor)
    for (cluster, first), donors in sorted(same.items()):
        if len(donors) > 1:
            print("  Cluster %s is first assembled on one date, %s, in %d donors (%s)."
                  % (cluster, first.isoformat(), len(donors), ", ".join(donors)))
    return 0


def self_test():
    """Constructed series, not data."""
    from datetime import date
    series = {"A": [(date(2015, 1, 1), "r1"), (date(2015, 3, 1), "r2"), (date(2015, 6, 1), "r3")],
              "B": [(date(2015, 2, 1), "r4"), (date(2015, 2, 1), "r5"), (date(2016, 2, 1), "r6")],
              "C": [(date(2015, 5, 1), "r7")]}
    by_run = {"r2": {"x"}, "r3": {"x", "y"}, "r4": {"x"}, "r5": {"z"}, "r7": {"y"}, "r9": {"x"}}
    rows = dict(((r[0], r[1]), r[2:]) for r in appearances(series, by_run))
    checks = [("the run is read out of the survey's name for the assembly, of either shape",
               run_of("hGMB_2077_SRR5950468_1224_UL_1166_AC_258.4771_ID_010_C_S") == "SRR5950468"
               and run_of("circle_ERR123456_17_UL_900_AC_3.2_ID_1_C") == "ERR123456" and run_of("DN_OF_PRJNA1_5_UL") is None),
              ("a first detection after an earlier visit is an appearance, with the visits before it counted",
               rows[("A", "x")] == (date(2015, 3, 1), 1, 2, 3) and rows[("A", "y")] == (date(2015, 6, 1), 2, 1, 3)),
              ("a detection in a donor's first visit is not an appearance, and two runs of one date are one visit",
               rows[("B", "x")][1] == 0 and rows[("B", "z")] == (date(2015, 2, 1), 0, 1, 2)),
              ("a donor with one visit has no appearance, and a run outside the cohort adds nothing",
               rows[("C", "y")][1] == 0 and len(rows) == 5),
              ("donor-years are counted between the first and the last date of donors with two dates",
               abs(donor_years(series) - ((date(2015, 6, 1) - date(2015, 1, 1)).days + 365) / 365.25) < 1e-9)]
    for label, ok in checks:
        print("  %s  %s" % ("ok  " if ok else "FAIL", label))
    good = sum(1 for _, ok in checks if ok)
    print("Self-test: %d of %d constructed cases as expected." % (good, len(checks)))
    return 0 if good == len(checks) else 1


if __name__ == "__main__":
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    if "--self-test" in sys.argv:
        sys.exit(self_test())
    if "--reduce-runs" in sys.argv:
        sys.exit(reduce_runs(sys.argv[sys.argv.index("--reduce-runs") + 1]))
    sys.exit(report())
