# The second search for the twelve entries without an identifier (version 5.68, 1 December 2026)

Queries, in order. Crossref `works?query.bibliographic=` on title, first author and year, four rows each (`crossref-first-pass.json`; four queries were refused with HTTP 429 and repeated by hand with a pause, their results read and not kept). Europe PMC `search` on a DOI or on author and subject (`europepmc-candidates.json`). DataCite on the arXiv DOI (`datacite-arxiv-2406.19108.json`).

**Found and assigned (five):** `aguerayarcas2024`, `ghafari2021`, `kiguchi2025`, `kretsch2025`, `meng2025`. In four of them the title held was a paraphrase of the real one.

**Candidate, not assigned (one):** `katla2025`. Europe PMC returns PNAS 2025, doi 10.1073/pnas.2412514122, "Self-reproduction as an autonomous process of growth and reorganization in fully abiotic, artificial and synthetic cells" (Katla, Lin, Perez-Mercader). Its abstract reports vesicles that grow and multiply and says nothing of heritable variation, which clue 2.4 states and the held title names; the entry has no locator, so the paper cannot be shown to be the one cited.

**Not found (six):** `barrick2023`, `gianni2026`, `ictv2026`, `ling2025`, `schaeffer2022`, `vallejomarin2015`. For the last, Crossref and Europe PMC return the 2012 description of *Mimulus peregrinus* and later papers on the species, and none with the held title.

**Third pass (version 5.73).** A web search named three of the six, and Crossref and Europe PMC confirmed them by DOI (`third-pass-web-search-candidates.json`): `gianni2026` (Science 2026, 10.1126/science.adt2760), `schaeffer2022` (JACS 2022, 10.1021/jacs.1c12591) and `vallejomarin2015` (Evolution 2015, 10.1111/evo.12678, whose locator in the note disagrees, said in its annotation). **Four remain without an identifier:** `barrick2023` (the search found a JoVE methods paper by Barrick and others, 10.3791/65342, 2023, which describes the procedures and 77,000 generations and does not hold the power-law fit the clue states, so it is not assigned), `katla2025` (the candidate of the first pass), `ictv2026` (a database release, not a paper) and `ling2025`.
