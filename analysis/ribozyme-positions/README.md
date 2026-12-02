# Two families of ribozymes, for the count of question Q-045

Inputs of `analysis/ribozyme_shared_positions.py`: the seed alignments of two families of the Rfam database, release 15.1, in Stockholm format, as its site served them on 2 December 2026.

| File | Family | Address | Bytes | SHA-256 |
| --- | --- | --- | --- | --- |
| `RF00622.seed.sto` | CPEB3_ribozyme, the ribozyme in an intron of the mammalian gene CPEB3; 14 rows | `https://rfam.org/family/RF00622/alignment/stockholm` | 4,283 | `810b5d0a46ded9c385308ee28b84f1011f0da4c0d6c112de2e8959fcf4413087` |
| `RF00094.seed.sto` | HDV_ribozyme, the ribozyme of hepatitis delta virus; 33 rows | `https://rfam.org/family/RF00094/alignment/stockholm` | 6,459 | `8c57496d4865836fbc31b475544b213dd4cb14668282e5aeba1dc072f5bda53d` |

**Fetched after the design was committed.** The design, the gate, the reading rule and the prediction were written and committed first, as version 5.138, and question Q-045 holds them. What had been looked at when they were written is the two descriptions the database gives of the families: their names and their numbers of rows.

`results.txt` is the saved run of version 5.139. Its last block, under a line that says so, was added after the result had been seen and is not part of the test.

Rfam releases its data into the public domain (CC0), so the two files are kept here.
