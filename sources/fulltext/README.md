# Open full texts held

Each file is one article as NCBI E-utilities returned it on 1 December 2026, by its PubMed Central identifier:
`https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=PMCID&rettype=xml`. The name is the bibliography key and the PMCID.

They are held so that a quotation written into a clue can be checked against the text it is said to come from, which the scripts that write them do. Which sources are open in full is listed by `python analysis/open_fulltext_survey.py`. A file here does not mean the article was read through: the clue that uses it says which passages were read, and the entry in `references.bib` says how far.

Two earlier full texts are in `sources/abstracts/identifiers-12-2026-12-01/` (versions 5.71 and 5.74).
