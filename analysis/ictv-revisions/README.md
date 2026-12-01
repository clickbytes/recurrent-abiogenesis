# Revisions of the virus catalogue, 2015 to 2025

Inputs and saved run for question Q-037: when the catalogue of viruses is revised, does it divide what it had joined, or join what it had divided?

## Inputs

The twelve master species lists of the International Committee on Taxonomy of Viruses from 2015 (MSL30) to 2025 (MSL41), the last version published for each year, downloaded on 1 December 2026 from `https://ictv.global/sites/default/files/MSL/`. Their file names and SHA-256 sums are in `LISTS` in `analysis/ictv_revisions.py`, which refuses to compute from a file whose sum differs. They are 11 MB together and are not committed.

    python analysis/ictv_revisions.py --fetch DIR     download them and check the sums
    python analysis/ictv_revisions.py DIR             compute
    python analysis/ictv_revisions.py --self-test     constructed cases, labelled as such

`msl41-extract.txt` holds, verbatim, the few cells of the 2025 list quoted in the records: its version sheet with the ratification date, its definitions of the realm and of the identifier, and its rows of change at the rank of realm.

## Saved run

`results.txt`, with the date, the interpreter and the self-test. Compare a new run with it line by line.

    python analysis/ictv_revisions.py --unplaced DIR

is the report of question Q-043, the species with no taxon at a rank in each release, their fate, the movements out of a placement and the share that are small replicators (viroids and deltaviruses, defined in the script before it was run). Its saved run is `results-unplaced.txt`, and the self-test now runs eleven constructed cases. The four predictions fixed in version 5.37 and what the run gave are in Q-043. The last block of the report, by family, was added after those predictions were scored and is descriptive.

## What can and cannot be checked from it

A species is followed from one list to the next by its name, or through the committee's own table of renamed taxa, which the lists carry from 2022. The list of 2021 renamed 3,572 species and carries no such table, so 37 percent of the species of 2020 cannot be followed into 2021; that pair counts the rest. Divisions and unions are counted as taxa, moves and first assignments as species. A taxon renamed with its members unchanged is not a move.

The lists record placements and not reasons. Why a realm was divided is in the proposal each list names, and no proposal was read.
