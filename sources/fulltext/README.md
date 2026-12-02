# Open full texts held

Each file is one article as NCBI E-utilities returned it on 1 December 2026, by its PubMed Central identifier:
`https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=PMCID&rettype=xml`. The name is the bibliography key and the PMCID.

They are held so that a quotation written into a clue can be checked against the text it is said to come from, which the scripts that write them do. Which sources are open in full is listed by `python analysis/open_fulltext_survey.py`. A file here does not mean the article was read through: the clue that uses it says which passages were read, and the entry in `references.bib` says how far.

`tenasolsona2018-PMC5966463.xml` (version 5.87) is the article on fuel-driven droplets, doi 10.1038/s41467-018-04488-y, which the functional-memory track cites ~~and `references.bib` does not hold~~; it is quoted in Q-036. It was entered in `references.bib` in version 5.99, when its main text was read through.

`sokolskyi2026-PMC13325874.xml` (version 5.99) is the article on vesicle populations under selection, doi 10.1021/acs.langmuir.6c00275, as NCBI E-utilities returned it on 2 December 2026. Its deposited spreadsheets had been analysed since version 5.85; the text was read through in version 5.99 and is quoted in Q-036.

`fares2020-PMC7592044.xml`, `agrawal2024-PMC11338219.xml`, `ianeselli2022-PMC8755537.xml` and `li2025-PMC12447652.xml` (version 5.109) are the sources of four rows of the table of candidates in Q-036, as NCBI E-utilities returned them on 1 December 2026 in the pass over the author's second manuscript. Each was searched for what its row says and its abstract was read whole; none was read through. **All four were read through in version 5.120,** supplements excepted.

Two earlier full texts are in `sources/abstracts/identifiers-12-2026-12-01/` (versions 5.71 and 5.74).

`reche2025-s10533-025-01284-x.txt` (version 5.116) is the text of the article on particles of lake water, doi 10.1007/s10533-025-01284-x: Reche, Pace, Peralta-Maraver, Mazuecos, Fernandez-Barbero, Calvo and Verdugo, *Biogeochemistry* 168:95, © The Author(s) 2025, under a Creative Commons Attribution 4.0 International licence (http://creativecommons.org/licenses/by/4.0/). It was extracted with `pdftotext -enc UTF-8` (Xpdf 4.06) from the file the publisher served on 2 December 2026, `https://link.springer.com/content/pdf/10.1007/s10533-025-01284-x.pdf` (1,294,804 bytes, SHA-256 `b892d14624cab8907955acc59c990443f2b886e145e7e03fc281f8828e9a0f15`), and is changed in nothing but that extraction; the text file's own SHA-256 is `6ccb32d1ebdaa2c41a1b879ec2287d61bdfb1a2c7b465a623e78b67b0fc54489`. It was read from beginning to end and is quoted in Q-036. Its supplement, where its data are said to be, was not fetched.

**One text read and not kept.** The article on nanobes, doi 10.2138/am-1998-11-1242 (Uwins, Webb and Taylor, *American Mineralogist* 83:1541-1550, 1998), was read on 2 December 2026 from the free archive of the Mineralogical Society of America, `http://www.minsocam.org/MSA/AmMin/TOC/Articles_Free/1998/Uwins_p1541-1550_98.pdf` (315,703 bytes, SHA-256 `6fdec328c5a5f9c920cb13dac2d8f895f1614a559eb27b445ec09c029cfcf2d1`). It is given to be read and carries no licence to copy, so the file is not in this repository. The quotations in Q-036 were compared by script with the text extracted from that file, with its ligatures spelled out; a clone can do the same after fetching it and checking the sum.
