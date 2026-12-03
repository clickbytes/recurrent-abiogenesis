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

is the report of question Q-043, the species with no taxon at a rank in each release, their fate, the movements out of a placement and the share that are small replicators (viroids and deltaviruses, defined in the script before it was run). Its saved run is `results-unplaced.txt`, and the self-test ran thirteen constructed cases when it was saved. The four predictions fixed in version 5.37 and what the run gave are in Q-043. The last block of the report, by family, was added after those predictions were scored and is descriptive.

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
| `ictvprop2024autographivirales` | `https://ictv.global/ictv/proposals/2024.045B.Autographivirales.zip` | 28,383,740 | `d3faaab2f18c810401506202e6791e0195de713e3bc12effa4007d3160266f34` | searched in version 5.140; its body read in version 5.147 as far as its section on names, its tables not |
| `ictvprop2017riboviria` | `https://ictv.global/ictv/proposals/2017.006G.A.v3.Riboviria.zip` | 248,728 | `0b2e15a40abecb9b3ad52260eb03e9d3ec54cb87fa25d7ebe43fcddc310b8e04` | searched in version 5.141; its body read whole in version 5.147, from the text runs of the file |
| `ictvprop2019varidnaviria` | `https://ictv.global/ictv/proposals/2019.003G.zip` | 179,525 | `3ec2fab435b036e3d833b356f9f9b9f5ebebfa13b6f15fb241729b1bbf07caba` | searched in version 5.141; its body read whole in version 5.147, from the text runs of the file |
| `ictvprop2019duplodnaviria` | `https://ictv.global/ictv/proposals/2019.004G.zip` | 332,196 | `5b088dca295fca6bd0e560abf388ffde3b47f44c1e963e042f44688c5d6296cf` | searched in version 5.141; read in version 5.144, every paragraph of 120 characters or more |
| `ictvprop2019monodnaviria` | `https://ictv.global/ictv/proposals/2019.005G.zip` | 192,268 | `3ce3b27db0575bee34c04b77491b1b89f94fd9dace72c124f8a55d334e8222af` | searched in version 5.141; its body read whole in version 5.147, from the text runs of the file |
| `ictvprop2020adnaviria` | `https://ictv.global/ictv/proposals/2020.186B.R.Adnaviria.zip` | 1,732,422 | `bc31eebeeeb94835042dd1017684d9d6a2f00a24d4fe71762df5180c67e87de3` | searched in version 5.141; read in version 5.144, every paragraph of 120 characters or more |

## Where a rise in the unplaced set came from (version 5.203)

    python analysis/ictv_revisions.py --origin DIR

For each pair of lists and each of the ranks order and family at which the number of species with no taxon at least doubled, it counts those species of the later list under the taxon their genus had in the earlier list. A species cannot be followed by its name across the list of 2021, which renamed most of them, and its genus can. One pair qualifies, 2020 to 2021, at both ranks. `results-origin.txt` is the saved run: of the 2,078 species with no family in the list of 2021, 1,774 are in genera the list of 2020 held in Siphoviridae, Myoviridae and Podoviridae, which hold no species in the later list. The self-test runs seventeen constructed cases, two of them for this count.

## The other proposals named for a movement, read and not kept (version 5.203)

Fetched on 3 December 2026 by a reading agent: the fourteen of the seventeen proposals that the lists name for a movement out of a placement and that version 5.147 recorded as not fetched, and one more, the last in the table, which the list of 2021 names for most of its species with no family. The checksums below were computed again from the agent's copies before this was written, and the quotations in Q-043 were found by script in the text of each document. None states a licence, and none is kept. They have no entry in `references.bib`: nothing in the paper cites them.

**The route.** The lists of 2021 write eleven of these names with `.A.v1.` in them, and under that name the committee's site answers 404. The files are served with `.R.` in its place. The first address is `https://ictv.global/system/files/proposals/approved/Bacterial_viruses/NAME`, found by the agent by walking the pages of `https://ictv.global/files/proposals/approved`; the second is `https://ictv.global/ictv/proposals/NAME`, the one used in version 5.140. Two of the files were fetched again from the first address for this record and had the sums below, and one of them was also served at the second.

| File | From | Bytes | SHA-256 |
| --- | --- | --- | --- |
| `2016.064a-jB.A.v2.Tristromaviridae.pdf` | first | 682,120 | `e247c71f9245a2f725879daea79cdd34a753cd67ff970ff36dc4e2ad94236c4c` |
| `2019.054B.A.v2.Caudovirales_mov4gen_renam2sp.docx` | first | 2,665,770 | `b962973b050206e5a5883509a456d577d3fc86a1c0cd1fe01219b5b719085326` |
| `2021.012B.R.Boydwoodruffvirinae.zip` | first | 4,657,637 | `c32e6ada30136102828b59692275713766a13e4e275b2e91629e9ff3148b1981` |
| `2021.015B.R.Casjensviridae.zip` | first | 513,229 | `4b7a24b7f0adf7ebf3bbd10f40fac80e94fbb793aef676d320e35c5dc03e8385` |
| `2021.032B.R.Gclasvirinae.zip` | first | 662,963 | `46019563defa6631fc8c96db44c1b45afa32e249cae62d2b33cbef1db5a4d9e9` |
| `2021.035B.R.Gracegardnervirinae.zip` | first | 1,133,887 | `a7094474d344b1b2bdd92305cad8e6ca24369f146a20d940e896d94266f35dfe` |
| `2021.051B.R.Mesyanzhinovviridae.zip` | first | 1,303,162 | `d7104e56212b54a049a3b01288b857c78edb796384ebd6d6cc16c19c90dd842b` |
| `2021.062B.R.Pclasvirinae_new_genera.zip` | first | 403,197 | `0569ce54a4d18b7e6eb087dbe335ae07d74e93ddb877571358799d5ac6581905` |
| `2021.080B.R.Stephanstirmvirinae.zip` | second | 714,343 | `0be9eade3d10ba1f946c4209ba2701ced5691d33c48e40287fef62ed96daadeb` |
| `2021.082B.R.Tevens_new_families.zip` | first | 4,287,787 | `8c98d3a0491cdc8e6a05a9f0e3c06219b56a0ca685782b115146c6f5a00bb370` |
| `2021.089B.R.Vilmaviridae.zip` | first | 535,223 | `22a01c55046970e5fe27334e810138e0dc82be5c6c6f6bc3f31d3489e205d990` |
| `2021.091B.R.Weiservirinae.zip` | first | 2,174,875 | `94c218573cc7f218f2f160389fb1775064e00978ba48995c302d60d39adf847a` |
| `2021.094B.R.Zierdtviridae.zip` | first | 2,020,267 | `d58d459daab3279482f3edfc00d4f1e7ef1f6048aead0121d6d8ae2ec0422756` |
| `2024.007B.Chimalliviridae_16mg.docx` | first | 1,075,064 | `5f56865aa442dc6732687413afc5fbada9befe2714d2c88ff2e03b33fa4bd65b` |
| `2021.010B.R.Binomial_names.zip` | first | 471,969 | `139e0e9602eeb0030d4486f9a868f165cce1fb083fcae005b401b29e7f5d8079` |

Of each, the title, the abstract and the reasons were read, from the text runs of the document, or from the text layer of the one PDF. The archive of 2024.045B named in the table further up was read again from the document alone, `2024.045B.Autographivirales.docx` at the first address, 6,267,788 bytes, SHA-256 `57944a129a2db8a14f1b37ba0720de2b7a0e639ea2826aa2d805322bf0b942d5`.
