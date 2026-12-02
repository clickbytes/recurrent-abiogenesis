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

is the report of question Q-043, the species with no taxon at a rank in each release, their fate, the movements out of a placement and the share that are small replicators (viroids and deltaviruses, defined in the script before it was run). Its saved run is `results-unplaced.txt`, and the self-test now runs thirteen constructed cases. The four predictions fixed in version 5.37 and what the run gave are in Q-043. The last block of the report, by family, was added after those predictions were scored and is descriptive.

## What can and cannot be checked from it

A species is followed from one list to the next by its name, or through the committee's own table of renamed taxa, which the lists carry from 2022. The list of 2021 renamed 3,572 species and carries no such table, so 37 percent of the species of 2020 cannot be followed into 2021; that pair counts the rest. Divisions and unions are counted as taxa, moves and first assignments as species. A taxon renamed with its members unchanged is not a move.

The lists record placements and not reasons. ~~Why a realm was divided is in the proposal each list names, and no proposal was read.~~ **Version 5.140:** six proposals were fetched and read as far as the table below says.

## Every species that left a placement (version 5.140)

    python analysis/ictv_revisions.py --leaving DIR [OUT.tsv]

lists every species that had a taxon at a rank in one list and, followed into the next, has none there: 254 movements in four pairs of lists. `placed-to-unplaced.tsv` holds them one to a line, with the taxon each had, the family and genus it has in the later list, and the two columns of the later list that record the last change made to the species and the proposal named for it. `results-leaving.txt` is the saved run. The last change recorded need not be the one that took the placement away, and the lists do not say when the two differ.

## Proposals read and not kept (version 5.140)

Fetched on 2 December 2026 from the committee's site, each an archive holding a document and a spreadsheet. The quotations in questions Q-043 and Q-037, in clue 4.1 and in Section 21 were compared by script with the text of each document. The keys are those of `references.bib`.

| Key | Address | Bytes | SHA-256 | What was read |
| --- | --- | --- | --- | --- |
| `ictvprop2019riboviria` | `https://ictv.global/ictv/proposals/2019.009G.zip` | 120,653 | `b10dd95edd2d8ee41d46fd101c030b33c4d01288ccede5945477c26d3d296db0` | read through: one document of 728 words, most of them the form |
| `ictvprop2025monodnaviria` | `https://ictv.global/ictv/proposals/2025.002G.Monodnaviria_reorg_4nr.zip` | 1,997,123 | `9cdc609438ac3cbf7cdcdeb45be454d3ae0527c5b36967032cdabd70f4907d85` | its text read through; its figures and its spreadsheet not opened |
| `ictvprop2024varidnaviria` | `https://ictv.global/ictv/proposals/2024.010D.Varidnaviria_reorg.zip` | 3,695,969 | `ecd5544364da926a6134fb3b5af485180c7a8c12c30a707a072f7517346c6c32` | its text read through; its figures and its spreadsheet not opened |
| `ictvprop2020ribozyviria` | `https://ictv.global/ictv/proposals/2020.012D.R.Ribozyviria.zip` | 380,165 | `f4fe1f1fe160f0683371ed491294f9ecdced8d9442cf3799cbff1544aff99797` | searched in version 5.140; read in version 5.144, every paragraph of 120 characters or more |
| `ictvprop2021caudovirales` | `https://ictv.global/ictv/proposals/2021.001B.R.abolish_Caudovirales.zip` | 1,250,460 | `55637665b53bd320965728b419521e102cbebb8729b083d119559cabe3e5d0a9` | searched in version 5.140; read in version 5.144, every paragraph of 120 characters or more |
| `ictvprop2024autographivirales` | `https://ictv.global/ictv/proposals/2024.045B.Autographivirales.zip` | 28,383,740 | `d3faaab2f18c810401506202e6791e0195de713e3bc12effa4007d3160266f34` | searched and not read through: the title, the abstract and the criteria for each rank |
| `ictvprop2017riboviria` | `https://ictv.global/ictv/proposals/2017.006G.A.v3.Riboviria.zip` | 248,728 | `0b2e15a40abecb9b3ad52260eb03e9d3ec54cb87fa25d7ebe43fcddc310b8e04` | searched in version 5.141; in version 5.145 its paragraphs of 120 characters or more were read, which is not the whole of it |
| `ictvprop2019varidnaviria` | `https://ictv.global/ictv/proposals/2019.003G.zip` | 179,525 | `3ec2fab435b036e3d833b356f9f9b9f5ebebfa13b6f15fb241729b1bbf07caba` | searched in version 5.141; in version 5.145 its paragraphs of 120 characters or more were read, which is not the whole of it |
| `ictvprop2019duplodnaviria` | `https://ictv.global/ictv/proposals/2019.004G.zip` | 332,196 | `5b088dca295fca6bd0e560abf388ffde3b47f44c1e963e042f44688c5d6296cf` | searched in version 5.141; read in version 5.144, every paragraph of 120 characters or more |
| `ictvprop2019monodnaviria` | `https://ictv.global/ictv/proposals/2019.005G.zip` | 192,268 | `3ce3b27db0575bee34c04b77491b1b89f94fd9dace72c124f8a55d334e8222af` | searched in version 5.141; in version 5.145 its paragraphs of 120 characters or more were read, which is not the whole of it |
| `ictvprop2020adnaviria` | `https://ictv.global/ictv/proposals/2020.186B.R.Adnaviria.zip` | 1,732,422 | `bc31eebeeeb94835042dd1017684d9d6a2f00a24d4fe71762df5180c67e87de3` | searched in version 5.141; read in version 5.144, every paragraph of 120 characters or more |
