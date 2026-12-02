# Open full texts held

Each file is one article as NCBI E-utilities returned it on 1 December 2026, by its PubMed Central identifier:
`https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=PMCID&rettype=xml`. The name is the bibliography key and the PMCID.

They are held so that a quotation written into a clue can be checked against the text it is said to come from, which the scripts that write them do. Which sources are open in full is listed by `python analysis/open_fulltext_survey.py`. A file here does not mean the article was read through: the clue that uses it says which passages were read, and the entry in `references.bib` says how far.

`tenasolsona2018-PMC5966463.xml` (version 5.87) is the article on fuel-driven droplets, doi 10.1038/s41467-018-04488-y, which the functional-memory track cites ~~and `references.bib` does not hold~~; it is quoted in Q-036. It was entered in `references.bib` in version 5.99, when its main text was read through.

`sokolskyi2026-PMC13325874.xml` (version 5.99) is the article on vesicle populations under selection, doi 10.1021/acs.langmuir.6c00275, as NCBI E-utilities returned it on 2 December 2026. Its deposited spreadsheets had been analysed since version 5.85; the text was read through in version 5.99 and is quoted in Q-036.

`fares2020-PMC7592044.xml`, `agrawal2024-PMC11338219.xml`, `ianeselli2022-PMC8755537.xml` and `li2025-PMC12447652.xml` (version 5.109) are the sources of four rows of the table of candidates in Q-036, as NCBI E-utilities returned them on 1 December 2026 in the pass over the author's second manuscript. Each was searched for what its row says and its abstract was read whole; none was read through.

Two earlier full texts are in `sources/abstracts/identifiers-12-2026-12-01/` (versions 5.71 and 5.74).
