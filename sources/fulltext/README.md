# Open full texts held

Each file is one article as NCBI E-utilities returned it on 1 December 2026, by its PubMed Central identifier:
`https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=PMCID&rettype=xml`. The name is the bibliography key and the PMCID.

They are held so that a quotation written into a clue can be checked against the text it is said to come from, which the scripts that write them do. Which sources are open in full is listed by `python analysis/open_fulltext_survey.py`. A file here does not mean the article was read through: the clue that uses it says which passages were read, and the entry in `references.bib` says how far.

`tenasolsona2018-PMC5966463.xml` (version 5.87) is the article on fuel-driven droplets, doi 10.1038/s41467-018-04488-y, which the functional-memory track cites ~~and `references.bib` does not hold~~; it is quoted in Q-036. It was entered in `references.bib` in version 5.99, when its main text was read through.

`sokolskyi2026-PMC13325874.xml` (version 5.99) is the article on vesicle populations under selection, doi 10.1021/acs.langmuir.6c00275, as NCBI E-utilities returned it on 2 December 2026. Its deposited spreadsheets had been analysed since version 5.85; the text was read through in version 5.99 and is quoted in Q-036.

`fares2020-PMC7592044.xml`, `agrawal2024-PMC11338219.xml`, `ianeselli2022-PMC8755537.xml` and `li2025-PMC12447652.xml` (version 5.109) are the sources of four rows of the table of candidates in Q-036, as NCBI E-utilities returned them on 1 December 2026 in the pass over the author's second manuscript. Each was searched for what its row says and its abstract was read whole; none was read through. **All four were read through in version 5.120,** supplements excepted.

Two earlier full texts are in `sources/abstracts/identifiers-12-2026-12-01/` (versions 5.71 and 5.74).

`reche2025-s10533-025-01284-x.txt` (version 5.116) is the text of the article on particles of lake water, doi 10.1007/s10533-025-01284-x: Reche, Pace, Peralta-Maraver, Mazuecos, Fernandez-Barbero, Calvo and Verdugo, *Biogeochemistry* 168:95, © The Author(s) 2025, under a Creative Commons Attribution 4.0 International licence (http://creativecommons.org/licenses/by/4.0/). It was extracted with `pdftotext -enc UTF-8` (Xpdf 4.06) from the file the publisher served on 2 December 2026, `https://link.springer.com/content/pdf/10.1007/s10533-025-01284-x.pdf` (1,294,804 bytes, SHA-256 `b892d14624cab8907955acc59c990443f2b886e145e7e03fc281f8828e9a0f15`), and is changed in nothing but that extraction; the text file's own SHA-256 is `6ccb32d1ebdaa2c41a1b879ec2287d61bdfb1a2c7b465a623e78b67b0fc54489`. It was read from beginning to end and is quoted in Q-036. Its supplement, where its data are said to be, was not fetched.

**Supplements read and not kept (version 5.126).** Fetched on 2 December 2026; Europe PMC serves the supplementary files of an open article as one archive. The quotations in Q-036 were compared by script with the text extracted from these files.

| Source | Address | Bytes | SHA-256 | What was read |
| --- | --- | --- | --- | --- |
| `fares2020` | `https://www.ebi.ac.uk/europepmc/webservices/rest/PMC7592044/supplementaryFiles` | 4,151,929 | `43dccb3c2bf47651d7c6a6cc260efbee0f7a9d6d67531a4c2beeeea23d257620` | its document `41467_2020_19184_MOESM1_ESM.pdf`: the notes, the discussion and every legend read, 6,012 of its 16,758 words; the cells of its fifteen tables were not |
| `ianeselli2022` | `https://www.ebi.ac.uk/europepmc/webservices/rest/PMC8755537/supplementaryFiles` | 18,264,420 | `8ccd82f8ac85687b300ebe2140e0421c1656c7cc81ac593a7cd1a05412757784` | its document `41557_2021_830_MOESM1_ESM.pdf` read through; its four videos not viewed |
| `agrawal2024` | `https://www.ebi.ac.uk/europepmc/webservices/rest/PMC11338219/supplementaryFiles` | 20,304,323 | `31bc49938cb418230bf4231c52d4c6f0bea63e69cfd4e87d20b4f71d2357e5fd` | its document `sciadv.adn9657_sm.pdf` read through; its film not viewed |
| `li2025` | `https://www.ebi.ac.uk/europepmc/webservices/rest/PMC12447652/supplementaryFiles` | 73,397,561 | `477001b75657513a5569ba90358dbb6bc0ca5f9764aebcfed6a1c0a58deaeeb8` | its document `mmc1.pdf` read through; `mmc2.pdf` is the article with the same supplement bound in |
| `reche2025` | `https://static-content.springer.com/esm/art%3A10.1007%2Fs10533-025-01284-x/MediaObjects/10533_2025_1284_MOESM4_ESM.docx` | 105,982 | `f6fed79ddd57c4cde33b1c0f4a5c377b753100a0f0eb27fffc10a9c8f7e1d931` | read through |
| `reche2025` | the same folder, `10533_2025_1284_MOESM1_ESM.xls` | 125,952 | `a5b964c2bb7852c12c94622834e909d9ea081138e4877660ada603733e8d364f` | a spreadsheet of data in the old binary format, not opened |
| `reche2025` | the same folder, `10533_2025_1284_MOESM2_ESM.xls` | 37,888 | `677f0202318e2b9c09106b30eb35436cca7d0f8a1bdd147530043e18b11888d9` | a spreadsheet of data in the old binary format, not opened |
| `reche2025` | the same folder, `10533_2025_1284_MOESM3_ESM.xls` | 39,424 | `d1119d6e93629529e5e1d6a87c2d96c097f866737d9dfc0e647e55023c09a45a` | a spreadsheet of data in the old binary format, not opened |

The three spreadsheets of the last three lines were opened in version 5.130 with `analysis/xls_cells.py` and are kept, under the article's licence, in `analysis/lake-particles/`.

**One text read and not kept.** The article on nanobes, doi 10.2138/am-1998-11-1242 (Uwins, Webb and Taylor, *American Mineralogist* 83:1541-1550, 1998), was read on 2 December 2026 from the free archive of the Mineralogical Society of America, `http://www.minsocam.org/MSA/AmMin/TOC/Articles_Free/1998/Uwins_p1541-1550_98.pdf` (315,703 bytes, SHA-256 `6fdec328c5a5f9c920cb13dac2d8f895f1614a559eb27b445ec09c029cfcf2d1`). It is given to be read and carries no licence to copy, so the file is not in this repository. The quotations in Q-036 were compared by script with the text extracted from that file, with its ligatures spelled out; a clone can do the same after fetching it and checking the sum.

`szollosi2013-PMC3622898.xml` (version 5.137) is the article on gene transfer from extinct lineages, doi 10.1093/sysbio/syt003: Szöllősi, Tannier, Lartillot and Daubin, *Systematic Biology* 62:386, © The Author(s) 2013, an open-access article under the Creative Commons Attribution Non-Commercial licence 3.0 (http://creativecommons.org/licenses/by-nc/3.0), which permits non-commercial use, distribution and reproduction provided the work is cited. It is the file the Europe PMC open API served on 2 December 2026, `https://www.ebi.ac.uk/europepmc/webservices/rest/PMC3622898/fullTextXML`, 104,460 bytes, SHA-256 `bac2244b62709c44432c2a74fb1c744ddab3d36fb52b49fd68fda988f54fd92a`; the other articles here came from NCBI E-utilities. Its main text was read through for the regrading of clue 7.5 and its appendix was not.
