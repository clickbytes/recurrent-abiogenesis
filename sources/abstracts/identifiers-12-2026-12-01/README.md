# The second search for the twelve entries without an identifier (version 5.68, 1 December 2026)

Queries, in order. Crossref `works?query.bibliographic=` on title, first author and year, four rows each (`crossref-first-pass.json`; four queries were refused with HTTP 429 and repeated by hand with a pause, their results read and not kept). Europe PMC `search` on a DOI or on author and subject (`europepmc-candidates.json`). DataCite on the arXiv DOI (`datacite-arxiv-2406.19108.json`).

**Found and assigned (five):** `aguerayarcas2024`, `ghafari2021`, `kiguchi2025`, `kretsch2025`, `meng2025`. In four of them the title held was a paraphrase of the real one.

**Candidate, not assigned (one):** `katla2025`. Europe PMC returns PNAS 2025, doi 10.1073/pnas.2412514122, "Self-reproduction as an autonomous process of growth and reorganization in fully abiotic, artificial and synthetic cells" (Katla, Lin, Perez-Mercader). Its abstract reports vesicles that grow and multiply and says nothing of heritable variation, which clue 2.4 states and the held title names; the entry has no locator, so the paper cannot be shown to be the one cited.

**Not found (six):** `barrick2023`, `gianni2026`, `ictv2026`, `ling2025`, `schaeffer2022`, `vallejomarin2015`. For the last, Crossref and Europe PMC return the 2012 description of *Mimulus peregrinus* and later papers on the species, and none with the held title.
