# data/twins.csv

Look-alike pairs recorded under the twin vector (docs/VOCABULARY.md Sections 1, 2, 6; Supplement E.8; Supplement D.4). No other table lives under `data/`, so this file documents the one table here. It is a hand-written data file, not generated. Task: issue 17 (epic 15). Input packet: half-life-3-demo `docs/research/2026-12-05/twins.md`.

One row per pair and marker where something is recorded. Pair attributes (members, causes, rivals, vector, census classes) repeat on every row of the pair. A pair with no marker result has one row with `marker = none`.

## Columns

| Column | Meaning |
| --- | --- |
| `pair_id` | P01 to P18, the packet's pair number. |
| `member_a`, `member_b` | The two look-alikes. |
| `causes` | Causes I to VI (VOCABULARY Section 1), semicolon-separated; empty where not assigned. |
| `rivals` | Causes or readings not excluded, as far as a source states them. |
| `vector_recorded` | `yes` only where a record gives the twin vector. Only P16. |
| `vector` | D1 to D9 as recorded: `same`, `different`, `unknown`, `not assessed`. |
| `census_a`, `census_b` | half-life-3 `data/census.csv` class_ids. The mapping is the packet's and is marked `[inf]` in `notes` where no record states it. |
| `marker` | The lens: shape, 14C, other-clocks, pathway-isotopes, labels, chirality, compound-distribution, molecular-complexity (the packet's eight), plus `growth-passage`, `composition`, `shared-contingent-features` (added because re-filed cells fit none of the eight) and `none`. |
| `separates` | `does-not` or `unknown`. There is no `separates` value in this table: no cited source read at abstract level or better states, as a result, that a marker separates a pair. |
| `source` | Crossref-verified DOI (title and year matched on 2026-12-05), or a record in this repository (`D.4:T2`, `register/M1`). Semicolon-separated. |
| `reading_level` | `A` = abstract or fuller text of the cited source was read; `B` = title, metadata or secondary only; `record` = taken from a record of this repository, source not re-read. |
| `notes` | What the source says, its limits, and what was set aside. |

## Review findings applied

- Only P16 (Desulforudis) has a recorded vector, and only 2 of 9 dimensions are known (D1 same, D6 different). The packet's "3 of 9" counted D7, which is unknown. D1 carries the discrepancy: ANI above 99.5% in the results text, 99.2% in the abstract.
- The nanobacteria cell filed as `labels = N` is re-filed: serial passage and apparent growth under `growth-passage`, budding shapes under `shape`. No label experiment is recorded for any pair.
- The packet's three `S` cells (P09 molecular complexity, P11 molecular complexity, P16 compound distribution) are not `separates`; each is re-filed with `separates = unknown` and the reason in `notes`.
- Cells with no source were dropped, not carried as `?` rows: P05 shape and 14C, P06 14C, P08 14C (census lab notes, several marked recalled from memory), and the packet's empty `?` cells.

## Checks

`python3 build.py --check` and `python3 tools/vocab_lint.py --summary` do not read `data/`. Whether a DOI was verified is not machine-checked here.
