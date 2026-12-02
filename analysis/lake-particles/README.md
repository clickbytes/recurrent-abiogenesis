# The data of the lake paper

Three spreadsheets, the supplementary data of Reche, Pace, Peralta-Maraver, Mazuecos, Fernandez-Barbero, Calvo and Verdugo, *Calcium and iron promote reversible self-assembly of dissolved organic matter into particles*, Biogeochemistry 168:95 (2025), doi 10.1007/s10533-025-01284-x, © The Author(s) 2025, under a Creative Commons Attribution 4.0 International licence (http://creativecommons.org/licenses/by/4.0/). The article says of them: "The datasets generated during the current study are available in the supplementary material." They are kept as the publisher served them on 2 December 2026, from `https://static-content.springer.com/esm/art%3A10.1007%2Fs10533-025-01284-x/MediaObjects/`, unchanged.

| File | Bytes | SHA-256 |
| --- | --- | --- |
| `10533_2025_1284_MOESM1_ESM.xls` | 125,952 | `a5b964c2bb7852c12c94622834e909d9ea081138e4877660ada603733e8d364f` |
| `10533_2025_1284_MOESM2_ESM.xls` | 37,888 | `677f0202318e2b9c09106b30eb35436cca7d0f8a1bdd147530043e18b11888d9` |
| `10533_2025_1284_MOESM3_ESM.xls` | 39,424 | `d1119d6e93629529e5e1d6a87c2d96c097f866737d9dfc0e647e55023c09a45a` |

They are in the old binary format of Excel. `python analysis/xls_cells.py FILE.xls` prints their cells; the reader was written for them in version 5.129 and run on constructed bytes only before that version was committed.

~~**None of the three had been opened when this was written.** What is expected of them is in question Q-036 under version 5.129.~~ **Opened in version 5.130.** `python analysis/lake_particles.py` recomputes the paper's supplementary table from them and sets the series of the second experiment side by side; `results.txt` is its saved run, and question Q-036 holds the result beside what was expected.

**What they hold.** `MOESM2` is the larger lake, Hummingbird, and `MOESM3` the smaller, Paul: a sheet of the assembly over time, five vials, and two sheets of sizes before and after a binder of calcium or of iron was added, two vials each at nine settings of the instrument labelled *First Delay*. `MOESM1` is the second experiment: the first phase, the binder at five concentrations, the ions added back, and a sheet of final data with six series of which the paper describes three.
