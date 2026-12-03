#!/usr/bin/env python3
"""When the catalogue of viruses is revised, does it divide what it had joined, or join what it had divided?

Question Q-037. Its prediction was written on 1 December 2026 before any list was opened.

Inputs: the twelve master species lists of the International Committee on Taxonomy of Viruses
from 2015 (MSL30) to 2025 (MSL41), the last version published for each year, as .xlsx files.
They are not committed (11 MB); their names, sources and SHA-256 sums are in LISTS below, and

    python analysis/ictv_revisions.py --fetch DIR      downloads them into DIR and checks them
    python analysis/ictv_revisions.py DIR              computes from them
    python analysis/ictv_revisions.py --self-test      runs constructed cases, labelled as such
    python analysis/ictv_revisions.py --unplaced DIR   the report of question Q-043
    python analysis/ictv_revisions.py --unplaced-species DIR [OUT.tsv]
                                                       the fate of each species unplaced at a rank, by species
    python analysis/ictv_revisions.py --leaving DIR [OUT.tsv]
                                                       every species that had a taxon at a rank and has none
                                                       in the next list, by name, with the change and the
                                                       proposal the later list records for it (Q-043)

What is computed. A species is followed from one list to the next by its name, or through the
committee's own table of renamed taxa where a list carries one (2022 to 2025). For each pair of
consecutive lists and each rank above the genus (realm, kingdom, phylum, class, order, family):

  same        the followed members of a taxon all go to one taxon, which receives no others:
              the taxon is unchanged or only renamed
  division    the followed members of one taxon go to two or more taxa
  union       the followed members of two or more taxa come to one taxon
  first       a species with no taxon at that rank in the earlier list has one in the later:
              a first assignment, either to a rank the earlier list did not use at all or out
              of the unassigned
  unassigned  the reverse
  moved       a species whose taxon in the later list is not the one most of its earlier
              taxon's members went to

Divisions and unions are counted as taxa; first, unassigned and moved as species. A species that
cannot be followed (renamed with no entry in a table of renames, or abolished) is counted as not
followed, and the share followed is printed for every pair.

What it does not establish. A division shows that a grouping was revised apart, and says nothing
about separate origins. The realm is the one rank read here as bearing on origins, and that
reading is this project's (clue 4.1): the lists define a realm only as "the highest taxonomic
rank into which virus species can be classified". The lists measure the catalogue, not the viruses.

Standard library only.
"""
import hashlib
import io
import os
import re
import sys
import urllib.request
import zipfile
import xml.etree.ElementTree as ET
from collections import Counter, defaultdict

BASE = "https://ictv.global/sites/default/files/MSL/"
LISTS = [  # (label, file, SHA-256 as downloaded on 1 December 2026)
    ("2015", "ICTV_Master_Species_List_2015_MSL30.v1.xlsx", "13d82870b240a119e6c230287c812592621534bd965e6dadbb7f2922e8330d15"),
    ("2016", "ICTV_Master_Species_List_2016_MSL31.v1.3.xlsx", "1dea687a8e0488458dac261f429b73463d89b91eacc851ff4c6d16980315ab21"),
    ("2017", "ICTV_Master_Species_List_2017_MSL32.v1.xlsx", "4b99a80d46af48af487be66bb7c435dd3215646667dea3ef1fc214bda5bdba5a"),
    ("2018a", "ICTV_Master_Species_List_2018a_MSL33.v1.xlsx", "213a5ebb4cc042d9a7d3ab898f002156077f37f9ba958256afc1098cda504dbb"),
    ("2018b", "ICTV_Master_Species_List_2018b_MSL34.v2.xlsx", "ae0d69034c8a328898aa8cb20861280a57983c06d7a7acb92c96ae6cb88eb9ab"),
    ("2019", "ICTV_Master_Species_List_2019_MSL35.v1.xlsx", "b8a94c7219bb8d725158e304c2b4b2f260bd10d3aae5167c071c87fbca383749"),
    ("2020", "ICTV_Master_Species_List_2020_MSL36.v1.xlsx", "fc159d01fca45d50540c483af3cab46d4880f457129c146748b4559918849625"),
    ("2021", "ICTV_Master_Species_List_2021_MSL37.v3.xlsx", "560c60e1f64dcd8cd3ed6616790eadbd25dd97fdac7de9ffea62311bda70da10"),
    ("2022", "ICTV_Master_Species_List_2022_MSL38.v3.xlsx", "9695b5f82c79c5f5f0ef69fb6d0b2913bcae364eb42754cab2c650e82bec1bbf"),
    ("2023", "ICTV_Master_Species_List_2023_MSL39.v4.xlsx", "c7f45859c10a9e020def36eaa60821fd0e3d4d2a53059be7fc39f6f9a5f101ed"),
    ("2024", "ICTV_Master_Species_List_2024_MSL40.v2.xlsx", "738d2cbc24373d8f2646a1eee4e51b6d70a3381faba04ff0686b2b0b4f888976"),
    ("2025", "ICTV_Master_Species_List_2025_MSL41.v1.xlsx", "bcb96da710bb7d828a23cfa81ba8bb77538eff1cebee02b488244e1b1c186556"),
]
RANKS = ["realm", "kingdom", "phylum", "class", "order", "family"]
GROUPS = {  # the groups this paper relies on, by the name of a taxon they sit in
    "viroids": ("family", ("Pospiviroidae", "Avsunviroidae")),
    "deltaviruses": ("genus", ("Deltavirus",)),
    "deltaviruses, by family": ("family", ("Kolmioviridae",)),
    "narnaviruses and mitoviruses": ("family", ("Narnaviridae", "Mitoviridae")),
    "ambiviruses": ("phylum", ("Ambiviricota",)),
}

# ---------------------------------------------------------------- reading an .xlsx
NS = {"m": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
      "r": "http://schemas.openxmlformats.org/officeDocument/2006/relationships",
      "p": "http://schemas.openxmlformats.org/package/2006/relationships"}


def _col(ref):
    n = 0
    for ch in re.match(r"[A-Z]+", ref).group(0):
        n = n * 26 + ord(ch) - 64
    return n - 1


def _text(node):
    return "".join(t.text or "" for t in node.iter("{%s}t" % NS["m"]))


def sheets(path):
    """{sheet name: rows}, each row a list of cell strings with gaps kept in place."""
    z = zipfile.ZipFile(path)
    shared = []
    if "xl/sharedStrings.xml" in z.namelist():
        shared = [_text(si) for si in ET.fromstring(z.read("xl/sharedStrings.xml")).findall("m:si", NS)]
    rels = {r.get("Id"): r.get("Target") for r in
            ET.fromstring(z.read("xl/_rels/workbook.xml.rels")).findall("p:Relationship", NS)}
    out = {}
    for sheet in ET.fromstring(z.read("xl/workbook.xml")).find("m:sheets", NS):
        target = rels[sheet.get("{%s}id" % NS["r"])].lstrip("/")
        if not target.startswith("xl/"):
            target = "xl/" + target
        data = []
        for row in ET.fromstring(z.read(target)).iter("{%s}row" % NS["m"]):
            cells = {}
            for c in row.findall("m:c", NS):
                kind, v = c.get("t"), c.find("m:v", NS)
                if kind == "s" and v is not None:
                    val = shared[int(v.text)]
                elif kind == "inlineStr":
                    val = _text(c)
                else:
                    val = v.text if v is not None else ""
                cells[_col(c.get("r"))] = " ".join((val or "").split())
            if cells:
                data.append([cells.get(i, "") for i in range(max(cells) + 1)])
        out[sheet.get("name")] = data
    return out


def load(path):
    """(species name -> {rank: taxon}, species renames old -> new from the list's own table)."""
    sh = sheets(path)
    rows = max(sh.values(), key=len)
    head = [h.lower() for h in rows[0]]
    if "species" not in head:
        raise SystemExit("%s: no Species column in its largest sheet" % path)
    idx = {r: head.index(r) for r in RANKS + ["genus", "species"] if r in head}
    lineage = {}
    for row in rows[1:]:
        def cell(r):
            v = row[idx[r]] if r in idx and idx[r] < len(row) else ""
            # The lists of 2015 to 2017 write "Unassigned" where later lists leave the cell
            # empty. It is not a taxon, and counting it as one makes first assignments look
            # like divisions.
            return "" if v.lower() == "unassigned" else v
        name = cell("species")
        if name:
            lineage[name] = {r: cell(r) for r in RANKS + ["genus"]}
    renames = {}
    for title, rs in sh.items():
        if not title.startswith("Taxa Renamed") or not rs:
            continue
        h = [x.lower() for x in rs[0]]
        ri, oi, ni = h.index("rank"), h.index("old name"), h.index("new name")
        for row in rs[1:]:
            if len(row) > max(ri, oi, ni) and row[ri].lower() == "species" and row[oi] and row[ni]:
                renames[row[oi].split(";")[-1]] = row[ni].split(";")[-1]
    return lineage, renames


# ---------------------------------------------------------------- the comparison
def renames_target(name, renames):
    return renames.get(name, name)


def compare(before, after, renames):
    """Counts for one pair of lists. before and after map species -> {rank: taxon}."""
    pairs, names = [], []
    for s, lin in before.items():
        t = renames.get(s, s)
        if t in after:
            pairs.append((lin, after[t]))
            names.append(s)
    out = {"followed": len(pairs), "of": len(before), "ranks": {}}
    for rank in RANKS:
        used_before = any(lin[rank] for lin in before.values())
        targets, sources = defaultdict(Counter), defaultdict(Counter)
        first = unassigned = 0
        first_new_rank = 0
        for a_lin, b_lin in pairs:
            a, b = a_lin[rank], b_lin[rank]
            if a and b:
                targets[a][b] += 1
                sources[b][a] += 1
            elif b and not a:
                first += 1
                first_new_rank += 0 if used_before else 1
            elif a and not b:
                unassigned += 1
        successor = {a: c.most_common(1)[0][0] for a, c in targets.items()}
        divided = sorted(a for a, c in targets.items() if len(c) > 1)
        united = sorted(b for b, c in sources.items() if len(c) > 1)
        moved_species = [(s, (a_lin[rank], b_lin[rank])) for s, (a_lin, b_lin) in zip(names, pairs)
                         if a_lin[rank] and b_lin[rank] and successor[a_lin[rank]] != b_lin[rank]]
        moved = [ab for _, ab in moved_species]
        renamed = sorted((a, b) for a, c in targets.items() for b in c
                         if len(c) == 1 and a != b and len(sources[b]) == 1)
        out["ranks"][rank] = {"division": divided, "union": united, "first": first,
                              "first_new_rank": first_new_rank, "unassigned": unassigned,
                              "moved": moved, "moved_species": moved_species, "renamed": renamed,
                              "division_parts": {a: dict(targets[a]) for a in divided},
                              "union_parts": {b: dict(sources[b]) for b in united}}
    return out


# ---------------------------------------------------------------- self-test
def self_test():
    """Constructed lists, labelled as such: each kind of event once, and a rename that is not one."""
    L = lambda realm, fam: {"realm": realm, "kingdom": "", "phylum": "", "class": "", "order": "", "family": fam}
    before = {"a1": L("R1", "F1"), "a2": L("R1", "F1"), "b1": L("R1", "F2"), "c1": L("R1", "F3"),
              "d1": L("", "F4"), "e1": L("R1", "F5"), "f1": L("R1", "F6"), "old": L("R1", "F7")}
    after = {"a1": L("R1", "F1"), "a2": L("R1", "F1new"), "b1": L("R1", "F23"), "c1": L("R1", "F23"),
             "d1": L("R2", "F4"), "e1": L("R2", "F5x"), "f1": L("R1", ""), "new": L("R1", "F7")}
    got = compare(before, after, {"old": "new"})
    fam, realm = got["ranks"]["family"], got["ranks"]["realm"]
    checks = [
        ("synthetic: the renamed species is followed", got["followed"] == 8),
        ("synthetic: F1 divided into F1 and F1new", fam["division"] == ["F1"]),
        ("synthetic: F2 and F3 united into F23", fam["union"] == ["F23"]),
        ("synthetic: F5 to F5x is a rename, not a move", ("F5", "F5x") in fam["renamed"] and not
         any(a == "F5" for a, _ in fam["moved"])),
        ("synthetic: one species unassigned from its family", fam["unassigned"] == 1),
        ("synthetic: one first assignment to a realm", realm["first"] == 1),
        ("synthetic: a realm left by one species is a division of R1", realm["division"] == ["R1"]),
    ]
    bad = [name for name, ok in checks if not ok]
    for name, ok in checks:
        print("%-4s %s" % ("ok" if ok else "FAIL", name))
    return 1 if bad else 0


# ---------------------------------------------------------------- main
def fetch(d):
    os.makedirs(d, exist_ok=True)
    for label, name, sha in LISTS:
        path = os.path.join(d, name)
        if not os.path.exists(path):
            req = urllib.request.Request(BASE + name, headers={"User-Agent": "python-urllib"})
            with urllib.request.urlopen(req, timeout=120) as r:
                open(path, "wb").write(r.read())
        got = hashlib.sha256(open(path, "rb").read()).hexdigest()
        print("%-6s %s %s" % (label, "ok  " if got == sha else "DIFFERENT", name))


def main(d):
    lists = []
    for label, name, sha in LISTS:
        path = os.path.join(d, name)
        got = hashlib.sha256(open(path, "rb").read()).hexdigest()
        if got != sha:
            raise SystemExit("%s: SHA-256 %s, expected %s" % (name, got, sha))
        lineage, renames = load(path)
        lists.append((label, lineage, renames))
    print("Master species lists of the ICTV, %s to %s; species per list: %s"
          % (lists[0][0], lists[-1][0], ", ".join("%s %d" % (l, len(x)) for l, x, _ in lists)))
    total = defaultdict(Counter)
    realm_moves = []
    reopen_rows = []
    print("\nPer pair: followed / species in the earlier list; then per rank "
          "division:union (taxa), first, unassigned, moved (species)")
    for (la, before, _), (lb, after, ren) in zip(lists, lists[1:]):
        c = compare(before, after, ren)
        cells = []
        for rank in RANKS:
            r = c["ranks"][rank]
            for k in ("first", "first_new_rank", "unassigned"):
                total[rank][k] += r[k]
            total[rank]["division"] += len(r["division"])
            total[rank]["union"] += len(r["union"])
            total[rank]["moved"] += len(r["moved"])
            cells.append("%s %d:%d f%d u%d m%d" % (rank[:3], len(r["division"]), len(r["union"]),
                                                   r["first"], r["unassigned"], len(r["moved"])))
        print("%-5s>%-5s %5d/%5d (%3.0f%%) | %s" % (la, lb, c["followed"], c["of"],
                                                   100.0 * c["followed"] / c["of"], " | ".join(cells)))
        reopened = set()
        for rank in RANKS:
            reopened |= {s for s, _ in c["ranks"][rank]["moved_species"]}
        reopen_rows.append((la, lb, len(reopened), c["followed"]))
        rr = c["ranks"]["realm"]
        for a in rr["division"]:
            realm_moves.append((la, lb, "division", a, rr["division_parts"][a]))
        for b in rr["union"]:
            realm_moves.append((la, lb, "union", b, rr["union_parts"][b]))
        for a, b in rr["renamed"]:
            realm_moves.append((la, lb, "renamed", a, {b: 0}))

    print("\nTotals over all pairs, ranks above the genus")
    print("%-8s %9s %6s %8s %14s %11s %7s" % ("rank", "divisions", "unions", "first", "to a new rank",
                                                "unassigned", "moved"))
    D = U = F = M = 0
    for rank in RANKS:
        t = total[rank]
        print("%-8s %9d %6d %8d %14d %11d %7d" % (rank, t["division"], t["union"], t["first"],
                                                   t["first_new_rank"], t["unassigned"], t["moved"]))
        D, U, F, M = D + t["division"], U + t["union"], F + t["first"], M + t["moved"]
    print("%-8s %9d %6d %8d %14s %11s %7d" % ("all", D, U, F, "", "", M))

    print("\nPlacements reopened: species followed whose taxon changed at one rank or more above "
          "the genus, other than by a first assignment or a rename of the taxon")
    for la, lb, n, of in reopen_rows:
        print("  %-5s>%-5s %5d of %5d  %5.2f%%" % (la, lb, n, of, 100.0 * n / of))
    n_all, of_all = sum(r[2] for r in reopen_rows), sum(r[3] for r in reopen_rows)
    print("  all pairs   %5d of %5d  %5.2f%% per release" % (n_all, of_all, 100.0 * n_all / of_all))

    print("\nThe realm, the highest rank: divisions, unions and renames of realms")
    for la, lb, kind, taxon, parts in realm_moves:
        print("  %s>%s  %-8s %-16s %s" % (la, lb, kind, taxon,
                                         ", ".join("%s %d" % kv for kv in sorted(parts.items()))))
    if not realm_moves:
        print("  no realm divided, united or renamed")
    print("  realms per list: %s" % ", ".join(
        "%s %d" % (label, len({lin["realm"] for lin in lineage.values() if lin["realm"]}))
        for label, lineage, _ in lists))
    print("  realms in %s: %s" % (lists[-1][0], ", ".join(sorted(
        {lin["realm"] for lin in lists[-1][1].values() if lin["realm"]}))))
    print("  species leaving a realm for no realm, by the family they were in:")
    for (la, before, _), (lb, after, ren) in zip(lists, lists[1:]):
        left = Counter(before[s]["family"] or before[s]["genus"] for s in before
                       if before[s]["realm"] and renames_target(s, ren) in after
                       and not after[renames_target(s, ren)]["realm"])
        if left:
            print("    %s>%s %s" % (la, lb, ", ".join("%s %d" % kv for kv in sorted(left.items()))))
    print("  species of the viroid families moved between them or out of them:")
    viroid = ("Pospiviroidae", "Avsunviroidae")
    moved = 0
    for (la, before, _), (lb, after, ren) in zip(lists, lists[1:]):
        for s, lin in before.items():
            t = renames_target(s, ren)
            if lin["family"] in viroid and t in after and after[t]["family"] != lin["family"]:
                moved += 1
                print("    %s>%s %s: %s to %s" % (la, lb, s, lin["family"], after[t]["family"] or "-"))
    print("    %d" % moved)

    print("\nThe groups this paper relies on: realm / kingdom / phylum / class / order / family "
          "of their species, per list")
    for group, (rank, names) in GROUPS.items():
        print("  %s" % group)
        for label, lineage, _ in lists:
            members = [lin for lin in lineage.values() if lin[rank] in names]
            places = Counter(" / ".join(lin[r] or "-" for r in RANKS) for lin in members)
            print("    %-5s %3d species  %s" % (label, len(members), "; ".join(
                "%s (%d)" % kv for kv in sorted(places.items())) or "-"))
    return 0


# ---------------------------------------------------------------- the unplaced report (Q-043)
SMALL_FAMILIES = ("Pospiviroidae", "Avsunviroidae", "Kolmioviridae")
SMALL_GENERA = ("Deltavirus",)


def is_small(lin):
    """A small replicator in the sense of Q-043: a viroid or a deltavirus, by family or by genus."""
    return lin["family"] in SMALL_FAMILIES or lin["genus"] in SMALL_GENERA


def unplaced_by_rank(lineage):
    """{rank: (unplaced species, all species, unplaced small replicators)}, only for a rank that exists.

    A rank exists in a list when at least one species has a taxon at it, so that a rank that has not been
    created yet is not counted as a gap (the definition fixed in Q-043 before the run).
    """
    out = {}
    for rank in RANKS:
        if not any(lin[rank] for lin in lineage.values()):
            continue
        gaps = [s for s, lin in lineage.items() if not lin[rank]]
        out[rank] = (len(gaps), len(lineage), sum(1 for s in gaps if is_small(lineage[s])))
    return out


def fate_of_unplaced(before, after, renames, rank):
    """Of the species unplaced at `rank` in `before`: (still unplaced, placed, not followed, was small among those not followed)."""
    still = placed = lost = 0
    for s, lin in before.items():
        if lin[rank]:
            continue
        t = renames.get(s, s)
        if t not in after:
            lost += 1
        elif after[t][rank]:
            placed += 1
        else:
            still += 1
    return still, placed, lost


def placed_to_unplaced(before, after, renames, rank):
    """The species, by their names in `before`, that had a taxon at `rank` and, followed into `after`, have none."""
    return sorted(s for s, lin in before.items() if lin[rank] and renames_target(s, renames) in after
                  and not after[renames_target(s, renames)][rank])


HAD_NONE, NEW_GENUS, SEVERAL, NO_GENUS = ("(its genus had none either)", "(its genus is not in the earlier list)",
                                          "(its genus sat in more than one)", "(the species has no genus)")


def origin_of_unplaced(before, after, rank):
    """Of the species with no taxon at `rank` in `after`: the taxon their genus had at that rank in `before`.

    In a year in which most species are renamed a species cannot be followed by its name and its genus can. The
    result counts species of `after` under the taxon of the earlier list, or under one of four labels: the genus
    had none, the genus is not in the earlier list, the genus sat in more than one taxon, the species has no genus.
    """
    had = defaultdict(set)
    for lin in before.values():
        if lin["genus"]:
            had[lin["genus"]].add(lin[rank])
    out = Counter()
    for lin in after.values():
        if lin[rank]:
            continue
        genus = lin["genus"]
        if not genus:
            out[NO_GENUS] += 1
        elif genus not in had:
            out[NEW_GENUS] += 1
        elif len(had[genus]) > 1:
            out[SEVERAL] += 1
        else:
            out[next(iter(had[genus])) or HAD_NONE] += 1
    return out


def origin_report(d):
    """Where a jump in the unplaced set came from, by genus (task T-0152)."""
    lists = []
    for label, name, sha in LISTS:
        path = os.path.join(d, name)
        got = hashlib.sha256(open(path, "rb").read()).hexdigest()
        if got != sha:
            raise SystemExit("%s: SHA-256 %s, expected %s" % (name, got, sha))
        lists.append((label, load(path)[0]))
    print("Where a rise in the unplaced set came from: the ICTV master species lists, %s to %s (Q-043, task T-0152)"
          % (lists[0][0], lists[-1][0]))
    print("For each pair of lists and each of the ranks order and family at which the number of species with no taxon")
    print("at least doubled: those species of the LATER list, counted under the taxon their genus had in the EARLIER")
    print("list. A species is followed here by its genus and not by its name. Beside each taxon, what it holds in the")
    print("later list; a taxon that holds nothing there was abolished or renamed between the two.")
    shown = 0
    for (la, before), (lb, after) in zip(lists, lists[1:]):
        for rank in ("order", "family"):
            a, b = unplaced_by_rank(before).get(rank), unplaced_by_rank(after).get(rank)
            if not a or not b or b[0] < 2 * a[0]:
                continue
            shown += 1
            origin = origin_of_unplaced(before, after, rank)
            held = Counter(lin[rank] for lin in after.values() if lin[rank])
            print("\n%s to %s, %s: %d of %d species had none, then %d of %d" % (la, lb, rank, a[0], a[1], b[0], b[1]))
            labels = (HAD_NONE, NEW_GENUS, SEVERAL, NO_GENUS)
            named = sorted(((n, t) for t, n in origin.items() if t not in labels), reverse=True)
            for n, taxon in named:
                print("  %5d  genus was in %-22s which holds %d species in the later list" % (n, taxon, held[taxon]))
            gone = sum(n for n, t in named if not held[t])
            print("  %5d  in all had a genus the earlier list placed, %d of them in a taxon the later list does not hold"
                  % (sum(n for n, _ in named), gone))
            for label in labels:
                print("  %5d  %s" % (origin[label], label))
            if sum(origin.values()) != b[0]:
                raise SystemExit("the parts do not sum to the unplaced set")
    if not shown:
        print("\nno pair in which the unplaced set at least doubled")
    return 0


def change_columns(head):
    """(column of the last change, column of the proposal named for it) in a list's header, or None for either."""
    low = [h.strip().lower() for h in head]
    change = low.index("last change") if "last change" in low else None
    proposal = next((i for i, h in enumerate(low) if h in ("proposal", "proposal for last change")), None)
    return change, proposal


def last_changes(path):
    """species name -> (last change, proposal), as the list's own two columns give them."""
    rows = max(sheets(path).values(), key=len)
    head = [h.lower() for h in rows[0]]
    species = head.index("species")
    change, proposal = change_columns(rows[0])
    out = {}
    for row in rows[1:]:
        if species < len(row) and row[species]:
            out[row[species]] = tuple(row[i].strip() if i is not None and i < len(row) else "" for i in (change, proposal))
    return out


def unplaced_self_test():
    """Constructed lists, labelled as such: a rank that does not exist yet is no gap; a placed species stays placed."""
    L = lambda realm, fam, genus="": {"realm": realm, "kingdom": "", "phylum": "", "class": "", "order": "",
                                      "family": fam, "genus": genus}
    first = {"a": L("", "F1"), "b": L("", "Pospiviroidae"), "c": L("", "F2")}
    second = {"a": L("R1", "F1"), "b": L("", "Pospiviroidae"), "c": L("", "F2"), "d": L("", "F3", "Deltavirus")}
    third = {"a": L("R1", "F1"), "b": L("", "Pospiviroidae"), "d": L("R2", "F3", "Deltavirus")}
    checks = [
        ("synthetic: a rank nobody holds yet does not exist", "realm" not in unplaced_by_rank(first)),
        ("synthetic: a rank that exists counts its gaps", unplaced_by_rank(second)["realm"] == (3, 4, 2)),
        ("synthetic: every species is placed at the family", unplaced_by_rank(second)["family"] == (0, 4, 0)),
        ("synthetic: of three unplaced, one placed, one still unplaced",
         fate_of_unplaced(second, third, {}, "realm") == (1, 1, 1)),
        ("synthetic: a species that had a realm and has none is listed, by its earlier name, through a rename",
         placed_to_unplaced({"a": L("R1", "F1"), "old": L("R1", "F2"), "gone": L("R1", "F3")},
                            {"a": L("R1", "F1"), "new": L("", "F2")}, {"old": "new"}, "realm") == ["old"]),
        ("synthetic: fates by species: placed, still unplaced, not followed",
         unplaced_fates(second, {"a": L("R1", "F1"), "b": L("", "Pospiviroidae"), "d": L("R2", "F3")}, {}, "realm")
         == [("b", "still unplaced", "", ""), ("c", "not followed", "", ""), ("d", "placed", "", "R2")]),
        ("synthetic: a renamed unplaced species is followed to its new name",
         unplaced_fates(second, {"c2": L("R1", "F2")}, {"c": "c2"}, "realm")[1] == ("c", "placed", "c2", "R1")),
        ("synthetic: the two columns are found under the heading of 2015 and under that of 2017",
         change_columns(["Species", "Last Change", "MSL of Last Change", "Proposal", "Taxon History URL"]) == (1, 3)
         and change_columns(["Species", "Last Change", "MSL of Last Change", "Proposal for Last Change "]) == (1, 3)
         and change_columns(["Species"]) == (None, None)),
        ("synthetic: the unplaced of a later list are counted under the family their genus had",
         origin_of_unplaced(
             {"a": L("", "F1", "G1"), "b": L("", "F1", "G1"), "c": L("", "", "G2"), "d": L("", "F2", "G3"),
              "e": L("", "F3", "G3")},
             {"a2": L("", "", "G1"), "b2": L("", "", "G1"), "c2": L("", "", "G2"), "d2": L("", "", "G3"),
              "n": L("", "", "G4"), "x": L("", "", ""), "kept": L("", "F9", "G1")}, "family")
         == Counter({"F1": 2, HAD_NONE: 1, SEVERAL: 1, NEW_GENUS: 1, NO_GENUS: 1})),
        ("synthetic: a species that has a family in the later list is not counted among its unplaced",
         sum(origin_of_unplaced({"a": L("", "F1", "G1")}, {"kept": L("", "F9", "G1")}, "family").values()) == 0),
    ]
    bad = [n for n, ok in checks if not ok]
    for n, ok in checks:
        print("%-4s %s" % ("ok" if ok else "FAIL", n))
    return 1 if bad else 0


def unplaced_report(d):
    lists = []
    for label, name, sha in LISTS:
        path = os.path.join(d, name)
        got = hashlib.sha256(open(path, "rb").read()).hexdigest()
        if got != sha:
            raise SystemExit("%s: SHA-256 %s, expected %s" % (name, got, sha))
        lineage, renames = load(path)
        lists.append((label, lineage, renames))
    print("The unplaced set of the ICTV master species lists, %s to %s (Q-043; definitions as written in version 5.37)"
          % (lists[0][0], lists[-1][0]))
    print("Small replicators: families %s, genus %s" % (", ".join(SMALL_FAMILIES), ", ".join(SMALL_GENERA)))
    print("\nPer release and rank that exists: species with no taxon at the rank / all species (share); "
          "small replicators among them")
    unplaced = {}
    for label, lineage, _ in lists:
        unplaced[label] = unplaced_by_rank(lineage)
        cells = ["%s %d/%d (%.1f%%) small %d" % (rank[:3], g, n, 100.0 * g / n, sm)
                 for rank, (g, n, sm) in unplaced[label].items()]
        print("  %-5s %s" % (label, " | ".join(cells) or "no rank above the family exists"))
    print("\nFate, per pair and rank that existed in the earlier release: of the species unplaced and followed, "
          "how many stay unplaced; not followed are counted apart")
    below = []
    for (la, before, _), (lb, after, ren) in zip(lists, lists[1:]):
        cells = []
        for rank in unplaced[la]:
            still, placed, lost = fate_of_unplaced(before, after, ren, rank)
            followed = still + placed
            share = 100.0 * still / followed if followed else float("nan")
            cells.append("%s stay %d placed %d (%.1f%% stay) not followed %d" % (rank[:3], still, placed, share, lost))
            if followed and share < 90.0:
                below.append((la, lb, rank, share, followed))
        print("  %-5s>%-5s %s" % (la, lb, " | ".join(cells)))
    print("\nPrediction 1, the pairs and ranks in which fewer than 90 percent of the followed unplaced stayed unplaced:")
    for la, lb, rank, share, followed in below:
        print("  %s>%s %-8s %.1f%% of %d" % (la, lb, rank, share, followed))
    if not below:
        print("  none")
    print("\nPlaced to unplaced: species followed that had a taxon at the rank and have none in the next release")
    for (la, before, _), (lb, after, ren) in zip(lists, lists[1:]):
        cells = []
        for rank in unplaced[la]:
            out = len(placed_to_unplaced(before, after, ren, rank))
            if out:
                cells.append("%s %d" % (rank[:3], out))
        print("  %-5s>%-5s %s" % (la, lb, ", ".join(cells) or "none"))
    print("\nPrediction 3, 2025: small replicators unplaced at the realm")
    label, lineage, _ = lists[-1]
    small = [lin for lin in lineage.values() if not lin["realm"] and is_small(lin)]
    print("  %d species: %s" % (len(small), ", ".join("%s %d" % kv for kv in sorted(
        Counter(lin["family"] or lin["genus"] for lin in small).items())) or "none"))
    print("\nPrediction 4: small replicators as a share of the species unplaced at the realm, from the release in which "
          "realms exist")
    for label, ranks in unplaced.items():
        if "realm" in ranks:
            g, n, sm = ranks["realm"]
            print("  %-5s %d of %d unplaced (%.2f%%)" % (label, sm, g, 100.0 * sm / g if g else 0.0))
    # Descriptive, added after the four predictions had been scored on the output above. Not a test.
    label, lineage, _ = lists[-1]
    print("\nDescriptive, added after the predictions were scored: the species unplaced at the realm in %s, by family "
          "(by genus where there is none)" % label)
    comp = Counter(lin["family"] or ("genus " + lin["genus"] if lin["genus"] else "no family or genus")
                   for lin in lineage.values() if not lin["realm"])
    for name, n in comp.most_common(12):
        print("  %-30s %4d" % (name, n))
    print("  %d families or genera in all" % len(comp))
    n_small = sum(1 for lin in lineage.values() if is_small(lin))
    print("  small replicators are %d of %d species of the list (%.2f%%)" % (n_small, len(lineage),
                                                                         100.0 * n_small / len(lineage)))
    return 0


def leaving_report(d, out_path=None):
    """Every movement out of a placement, by species (the step of Q-043 that version 5.38 only counted)."""
    lists = []
    for label, name, sha in LISTS:
        path = os.path.join(d, name)
        got = hashlib.sha256(open(path, "rb").read()).hexdigest()
        if got != sha:
            raise SystemExit("%s: SHA-256 %s, expected %s" % (name, got, sha))
        lineage, renames = load(path)
        lists.append((label, lineage, renames, last_changes(path)))
    print("Out of a placement into none: the ICTV master species lists, %s to %s (Q-043)" % (lists[0][0], lists[-1][0]))
    print("A species is listed when it had a taxon at a rank in one list and, followed into the next, has none there.")
    print("The change and the proposal are the two columns of the LATER list for that species. They record the last")
    print("change made to the species, which need not be the one that took the placement away; where the two differ")
    print("the list does not say so.")
    print("Only a species that can be followed from one list to the next is listed. From 2020 to 2021 that is 63 percent")
    print("of them, so a taxon abolished in that pair lost more species than are listed under it; the line under each")
    print("heading gives what the taxon held in each of the two lists.")
    rows = []
    for (la, before, _, _), (lb, after, ren, changes) in zip(lists, lists[1:]):
        for rank in unplaced_by_rank(before):
            for s in placed_to_unplaced(before, after, ren, rank):
                t = renames_target(s, ren)
                change, proposal = changes.get(t, ("", ""))
                rows.append((la, lb, rank, s, t if t != s else "", before[s][rank], after[t]["family"], after[t]["genus"],
                             change, proposal))
    print()
    print("%d movements of a species out of a placement, in %d pairs of lists" % (len(rows), len(set(r[:2] for r in rows))))
    groups = defaultdict(list)
    for r in rows:
        groups[(r[0], r[1], r[2], r[5], r[9], r[8])].append(r)
    held = {label: lineage for label, lineage, _, _ in lists}
    last = None
    for key in sorted(groups, key=lambda k: (LABELS.index(k[0]), RANKS.index(k[2]), -len(groups[k]), k[3])):
        la, lb, rank, taxon, proposal, change = key
        if (la, lb, rank) != last:
            n = sum(len(v) for k, v in groups.items() if k[:3] == (la, lb, rank))
            print("\n%s to %s, %s: %d species" % (la, lb, rank, n))
            for name in sorted(set(k[3] for k in groups if k[:3] == (la, lb, rank))):
                print("  %s held %d species in the list of %s and holds %d in that of %s" % (
                    name, sum(1 for lin in held[la].values() if lin[rank] == name), la,
                    sum(1 for lin in held[lb].values() if lin[rank] == name), lb))
            last = (la, lb, rank)
        members = groups[key]
        families = Counter(m[6] or ("genus " + m[7] if m[7] else "no family or genus") for m in members)
        print("  %3d  out of %s; now in %s" % (len(members), taxon, ", ".join("%s (%d)" % kv for kv in families.most_common(6))
                                               + (" and %d more" % (len(families) - 6) if len(families) > 6 else "")))
        print("       last change recorded: %s" % (change or "none recorded"))
        print("       proposal named: %s" % (proposal or "none named"))
        print("       for example: %s" % "; ".join(m[3] for m in members[:3]))
    named = Counter(r[9] for r in rows if r[9])
    print()
    print("Proposals named: %d different, for %d of the %d movements; none named for %d." % (
        len(named), sum(named.values()), len(rows), sum(1 for r in rows if not r[9])))
    for proposal, n in named.most_common():
        print("  %4d  %s" % (n, proposal))
    small = [r for r in rows if after_is_small(r)]
    print()
    print("Of the %d movements, %d are of small replicators as Q-043 defines them (families %s, genus %s)." % (
        len(rows), len(small), ", ".join(SMALL_FAMILIES), ", ".join(SMALL_GENERA)))
    if out_path:
        with io.open(out_path, "w", encoding="utf-8", newline="\n") as handle:
            handle.write("from\tto\trank\tspecies\trenamed to\ttaxon it had\tfamily in the later list\tgenus in the later list\t"
                         "last change in the later list\tproposal named in the later list\n")
            for r in rows:
                handle.write("\t".join(x.replace("\t", " ").replace("\n", " ") for x in r) + "\n")
        print()
        print("The %d movements, one to a line, are written to %s" % (len(rows), os.path.basename(out_path)))
    return 0


def unplaced_fates(before, after, renames, rank):
    """One row per species unplaced at `rank` in `before`: (species, fate, name in `after`, taxon at the rank in `after`).

    fate is 'still unplaced', 'placed' or 'not followed' (the name is not in `after` and no table of renames
    gives one: abolished, or renamed without an entry; the lists do not say which).
    """
    rows = []
    for s in sorted(before):
        if before[s][rank]:
            continue
        t = renames_target(s, renames)
        if t not in after:
            rows.append((s, "not followed", "", ""))
        elif after[t][rank]:
            rows.append((s, "placed", t if t != s else "", after[t][rank]))
        else:
            rows.append((s, "still unplaced", t if t != s else "", ""))
    return rows


def unplaced_species_report(d, out_path=None):
    """Q-043 by species: the unplaced count per release and the fate of every unplaced species, pair by pair."""
    lists = []
    for label, name, sha in LISTS:
        path = os.path.join(d, name)
        got = hashlib.sha256(open(path, "rb").read()).hexdigest()
        if got != sha:
            raise SystemExit("%s: SHA-256 %s, expected %s" % (name, got, sha))
        lineage, renames = load(path)
        lists.append((label, lineage, renames))
    print("Fate of each species unplaced at a rank, by species: ICTV master species lists, %s to %s (Q-043)"
          % (lists[0][0], lists[-1][0]))
    print("Unplaced at a rank = no taxon at that rank, for a rank at least one species holds in that list.")
    print("Fates: placed (has a taxon at the rank in the next list), still unplaced, not followed (name absent from the")
    print("next list and in no table of renames: abolished or renamed untabled; the lists do not say which).")
    print("The last list has no next list, so its unplaced species have no fate.")
    print("\nUnplaced per release: species with no taxon at the rank / all species")
    for label, lineage, _ in lists:
        cells = ["%s %d/%d" % (rank[:3], g, n) for rank, (g, n, _sm) in unplaced_by_rank(lineage).items()]
        print("  %-5s %s" % (label, " | ".join(cells) or "no rank above the family exists"))
    rows = []
    mismatch = 0
    print("\nPer pair and rank: unplaced in the earlier list = placed + still unplaced + not followed")
    for (la, before, _), (lb, after, ren) in zip(lists, lists[1:]):
        cells = []
        for rank in unplaced_by_rank(before):
            fates = unplaced_fates(before, after, ren, rank)
            count = Counter(f[1] for f in fates)
            still, placed, lost = fate_of_unplaced(before, after, ren, rank)
            if (count["still unplaced"], count["placed"], count["not followed"]) != (still, placed, lost):
                mismatch += 1
            cells.append("%s %d = %d + %d + %d" % (rank[:3], len(fates), count["placed"], count["still unplaced"],
                                                   count["not followed"]))
            rows.extend((la, lb, rank, f[0], f[1], f[2], f[3]) for f in fates)
        print("  %-5s>%-5s %s" % (la, lb, " | ".join(cells)))
    print("\nAgreement with fate_of_unplaced, the function of the aggregate report: %s" % (
        "all pairs and ranks agree" if not mismatch else "%d pair-rank cells DISAGREE" % mismatch))
    print("\nSpecies unplaced at the realm that were placed in the next list, by the realm they went to")
    for (la, before, _), (lb, after, ren) in zip(lists, lists[1:]):
        if "realm" not in unplaced_by_rank(before):
            continue
        went = Counter(r[6] for r in rows if (r[0], r[1], r[2]) == (la, lb, "realm") and r[4] == "placed")
        print("  %-5s>%-5s %s" % (la, lb, ", ".join("%s %d" % kv for kv in went.most_common()) or "none"))
    print("\nSpecies unplaced in the first list, under the same name in the last list (a name changed in between is not followed)")
    first = lists[0][1]
    for rank in unplaced_by_rank(first):
        stay = [s for s, lin in first.items() if not lin[rank]]
        alive = [s for s in stay if s in lists[-1][1]]
        still = [s for s in alive if not lists[-1][1][s][rank]]
        print("  %-7s %d unplaced in %s; %d of them under the same name in %s, of which %d unplaced there" % (
            rank, len(stay), lists[0][0], len(alive), lists[-1][0], len(still)))
    print("\nThe movements out of a placement into none, by species, are those of --leaving (placed-to-unplaced.tsv);")
    print("this report lists the other direction and the species that stay. %d rows." % len(rows))
    if out_path:
        with io.open(out_path, "w", encoding="utf-8", newline="\n") as handle:
            handle.write("from\tto\trank\tspecies unplaced at the rank in the earlier list\tfate\trenamed to\ttaxon at the rank in the later list\n")
            for r in rows:
                handle.write("\t".join(x.replace("\t", " ").replace("\n", " ") for x in r) + "\n")
        print("The %d rows, one to a line, are written to %s" % (len(rows), os.path.basename(out_path)))
    return 0


def after_is_small(row):
    """Whether a listed movement is of a viroid or a deltavirus, by the family or genus it has in the later list."""
    return row[6] in SMALL_FAMILIES or row[7] in SMALL_GENERA


LABELS = [label for label, _, _ in LISTS]


if __name__ == "__main__":
    if "--unplaced-species" in sys.argv:
        rest = sys.argv[sys.argv.index("--unplaced-species") + 1:]
        sys.exit(unplaced_species_report(rest[0], rest[1] if len(rest) > 1 else None))
    if "--leaving" in sys.argv:
        rest = sys.argv[sys.argv.index("--leaving") + 1:]
        sys.exit(leaving_report(rest[0], rest[1] if len(rest) > 1 else None))
    if "--self-test" in sys.argv:
        sys.exit(self_test() or unplaced_self_test())
    if "--origin" in sys.argv:
        sys.exit(origin_report(sys.argv[sys.argv.index("--origin") + 1]))
    if "--unplaced" in sys.argv:
        sys.exit(unplaced_report(sys.argv[sys.argv.index("--unplaced") + 1]))
    if "--fetch" in sys.argv:
        fetch(sys.argv[sys.argv.index("--fetch") + 1])
        sys.exit(0)
    if len(sys.argv) < 2:
        print(__doc__)
        sys.exit(2)
    sys.exit(main(sys.argv[1]))
