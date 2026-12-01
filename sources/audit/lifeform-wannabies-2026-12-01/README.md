# A first pass over the manuscript of `clickbytes/lifeform-wannabies`

**What this is.** Not an audit received from outside: a check made by this repository, on 1 December 2026, of the author's second repository, read at commit `ebf1484f0847a20046bb6affab4d188a9f4f2e4e` (`life.md`, version 0.6.0). Nothing was written to that repository. It is filed here because this is where passes over other texts are kept, and so that it is not lost with the scratch folder it was made in.

**The question,** the one `analysis/clue_numbers.py` asks of this repository's clues, with the same conventions: which numbers in a paragraph are absent from the text that can be read of the sources that paragraph cites? It generates things to read. A number absent from an abstract may stand in the full text, a supplement or a dataset, and a number present may still be wrong.

**What was reached.** Of the 85 sources of its bibliography: a full text held for 31 (open, through NCBI E-utilities), an abstract for 37, a record with no text for 1, no record at Europe PMC for 13, and no DOI for 3.

**What was found.** In 117 paragraphs that carry citations: 23 numbers found in an abstract, 118 found in a full text only, 5 in paragraphs none of whose sources could be read, and **57 not in the text held** (`numbers-not-in-source-text.tsv`). Of the 57, seven stand in paragraphs that speak of the project's own analysis. Eleven stand where a full text is held for every source cited; those eleven were looked at, and all are the manuscript's own calculations from deposited data or from a table (two concentration bounds, the counts of the borehole spectra, a percentile, a ratio) and not figures quoted from the paper. **No misquoted figure was found; forty-six numbers remain to be read by hand,** most of them where only an abstract is held.

**How it was made.** `lw_audit.py`, kept as it was run; it expects the other repository's `life.md` and `references.bib` beside it and imports `analysis/clue_numbers.py` from this one. The abstracts it fetched are kept in `europepmc-abstracts.json` (added in version 5.83, so that the list can be re-derived); the 31 full texts are not kept and are fetched again by `--fetch`.

**What follows from it for this repository.** The table of candidates in Q-036 (version 5.81) uses that manuscript's statements and marks them as not compared with their sources, except three whose figures were looked for in the full texts held.
