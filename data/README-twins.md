# data/twins.csv

Look-alike pairs recorded under the twin vector (docs/VOCABULARY.md Sections 1, 2, 6; Supplement E.8; Supplement D.4). No other table lives under `data/`, so this file documents the one table here. It is a hand-written data file, not generated. Task: issue 17 (epic 15); open items are task T-0364.

One row per pair and marker where something is recorded. Pair attributes (members, causes, rivals, vector, census classes) repeat on every row of the pair. A pair with no marker result has one row with `marker = none`. Where a cell is inferred and not stated in a source it is marked `[inf]`.

## Inputs, pinned

- Packet: half-life-3-demo `docs/research/2026-12-05/twins.md`, commit `5b2b246f57ef5b57e558402490b788da3022b8fb`, sha256 `7faf9891391b0d05ee3212968c2e7b697aea6424fe7254776df546083e402827`.
- Census: half-life-3 `data/census.csv`, last changed in commit `00586b5d246af8c500cfee47442e82487d79cc61`, sha256 `7e01e7529d46aec7be9efdf666949c8845ecdb42fc801fed1f370cb244fb3212`. Several of its 14C cells are marked there as recalled from memory, not read (5 December 2026); no 14C cell is taken from it here.

## Columns

| Column | Meaning |
| --- | --- |
| `pair_id` | P01 to P18, the packet's pair number. |
| `member_a`, `member_b` | The two look-alikes. |
| `causes` | Causes I to VI (VOCABULARY Section 1), semicolon-separated; empty where not assigned; `[inf]` where the cause is the packet's and no record states it. |
| `rivals` | Causes or readings not excluded, as far as a source states them. |
| `vector_recorded` | `yes` only where a record gives the twin vector. Only P16. |
| `vector` | D1 to D9 as recorded: `same`, `different`, `unknown`, `not assessed`. |
| `census_a`, `census_b` | half-life-3 census class_ids. The mapping is the packet's and is marked `[inf]` in `notes` where no record states it. |
| `marker` | The lens, defined below. |
| `separates` | `does-not` or `unknown`. There is no `separates` value: no cited source, read at abstract level or better, states as its result that one marker separates a pair as defined here (a pair of look-alikes, each member named in `member_a` and `member_b`). Joint panels and context are not a marker. |
| `source` | Crossref-verified DOI (title and year matched on 2026-12-05), or a record of this repository (`D.4:T2`, `register/M1`). Semicolon-separated. |
| `reading_level` | This repository's set, of the lowest-read source in the row: `full text`, `abstract`, `search extract`, `secondary`, `metadata` (title and bibliographic data only), or `record` (taken from a record of this repository, source not re-read here). `full text` is as recorded in `references.bib` or VOCABULARY Section 9, not re-read in this pass. Abstracts were read through Crossref or Europe PMC on 2026-12-05. |
| `notes` | What the source says, its limits, and what was set aside. |

## Markers

The packet's eight lenses: `shape` (D4), `14C` (D7, carbon source and age), `other-clocks` (D7), `pathway-isotopes` (D5), `labels` (D5, flow with an isotope label), `chirality` (D5), `compound-distribution` (D5), `molecular-complexity` (D5). Added here:

- `growth-passage` (D3, function): serial passage and apparent growth of the look-alike. Added because the packet filed the nanobacteria passage result under `labels`, which it is not.
- `composition` (D5, chemistry): what the objects are made of, bulk. Added because it is neither a distribution of compounds nor a measure of complexity.
- `none`: the pair has no marker result in any source cited.

## Review findings applied

- Only P16 (Desulforudis) has a recorded vector, and only 2 of 9 dimensions are known (D1 same, D6 different). The packet's "3 of 9" counted D7, which is unknown. D1: ANI above 99.5% is for all pairwise comparisons among the single-cell genomes; the abstract's above 99.2% also covers the BYF isolate and the metagenome-assembled genomes. These are different denominators, not a contradiction; the audit file `sources/audit/assessment-2026-12-04-distant-twins.md` and VOCABULARY Section 6 call it a discrepancy and are left as written (see task).
- The nanobacteria `labels = N` cell is re-filed under `growth-passage` and `shape`. No label experiment is recorded for any pair.
- The packet's three `S` cells (P09 molecular complexity, P11 molecular complexity, P16 compound distribution) are not applied. P09 is `composition`, `unknown`; P11 is `none`; P16's shared CRISPR spacers and phage contigs are evidence for cause I and are recorded in P16's rivals and notes, not as a marker row.
- P07 14C is `does-not` as the lab's inference (reading level `record`), not as a result stated in Lang 2018.
- No pair has a sourced 14C cell other than P07; P05, P06 and P08 have none. The packet's 14C cells for them were census lab notes and are not carried.

## Checks

`python3 build.py --check` and `python3 tools/vocab_lint.py --summary` do not read `data/`. Whether a DOI was verified is not machine-checked here.
