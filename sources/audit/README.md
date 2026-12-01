# Audits, as received

Pasted outside assessments, kept whole and never rewritten. Every verdict in
the revision history traces to the file that produced it, and from version 4.5
`python tools/compile.py` lists any file the history does not name — because an
audit nobody acted on looks exactly like one that was integrated, until something
checks.

| File | Integrated in | What it was |
| --- | --- | --- |
| `results_1.md` | v2.6, Supplement I | the six-question literature audit; overturned four claims, corrected one calculation, supplied a rate the paper said was unmeasured |
| `review-2026-11-30-pattern.md` | v3.4 | the pattern review: the object search fails from every direction while the transition appeared to work; produced Section 27 and D-0016 |
| `verification-2026-11-30.md` | v3.6 | verification of the project's own citations; nine of eleven secondary entries resolved, three register records lowered |
| `cis-trans-2026-11-30.md` | v3.9 | whether any system shows copying in trans; removed the last record at evidentiary level 4 |
| `synteza-hipotezy-2026-11-30.md` | v4.0 | the synthesis: the withdrawn rate, the refutation of Q-024, and V12 separated from V10 |
| `pamiec-chemiczna-prog-transferu-2026-11-30.md` | v5.6.3, D-0029 | how long an apparently heritable chemical state can persist; narrowed the upgrade test of Section 5 and step 14 of Section 18 |

## The duplicate removed in version 4.5

`audyt-literatury-2026-11-30.md` was removed. It was **not a second audit**: it
was byte-for-byte identical to the first 80,067 bytes of `results_1.md` and then
stopped mid-sentence, 16 KB short, at line 247. Both entered the repository in the
same commit. Sources here are append-only, and a truncated copy of a file that is
already kept whole is not a source; keeping it would have meant two versions of one
audit with no way to tell which was authoritative.

## The one that waited longest

`pamiec-chemiczna-prog-transferu-2026-11-30.md` arrived against working version 4.3
from the functional-memory branch, was swept into the version 4.4 commit without
being read, was read in full in version 4.5, and was integrated only in version
5.6.3. Its result: **for any pre-fixed number of transfers there is a transfer
interval at which a bistable chemical state looks high through all of them and then
collapses.** A criterion based on a run of consecutive positive readings is never
sufficient, for any length of run. D-0029 records what that cost the paper.

Its note that the raw workbooks of the vesicle experiment could not be downloaded
is out of date: the functional-memory track later obtained the full deposit.

## review-2026-12-01-v5.18.md

An outside reading of version 5.18 in full, pasted by the author on 1 December 2026 and integrated in version 5.21. It recomputed the arithmetic and the grades of all 81 clues from the tables and found no error in either. What it found was bookkeeping.

| Its point | Acted on |
| --- | --- |
| Section 19.1 says one B and one C among the nine | Yes. Struck and corrected; the figure's own note carried the same words and is now computed |
| Supplement H opens with a count of 47 rows | Yes. Struck; the count is no longer typed there |
| Supplement D.5 says three of six | Yes. Struck and corrected |
| Record R2 holds level 3 against its own text | Yes. The field and the cell say 2-3 |
| D-0009 is counted as in force | Yes. The brief counts superseded decisions apart |
| The table at the head of the references loses 27 entries to two spellings | Yes. One spelling in the data, the validator rejects another, the table counts every level present |
| One work under two keys, twice | Yes. The later key carries `sameas`; the validator rejects two unmarked entries with one title |
| `vasas2015` is 2012 | Yes |
| The page holds neither its figures nor its bibliography | Yes. Both are inside the page |
| The companion's five records are not five candidates | Yes. Said beside the table |
| The obelisk figure is quotable as a rate | Yes, in version 5.20: it is written as an upper bound |
| Four placeholders print a bare backslash | Out of date when received: repaired in version 5.19, and there are six |
| Twelve of fifteen zeros unexamined | Out of date when received: nine, after version 5.20 |
| `legendre2018` is 2019 | **Not yet.** Recorded in `TODO.md` |
| 27 entries carry no title; 50 no reading level | **Not yet.** Needs the sources; recorded in `TODO.md` |
| Two works cited in Supplement K are not in the bibliography | **Not yet.** Recorded in `TODO.md` |
| Clues 3.3, 12.2 and 3.4 name a journal and a year where an entry exists | **Not yet.** Recorded in `TODO.md` |
| A field for the level that cannot part from the row's prose | **Not yet.** A change to the generator, for its own pass |
| A lead for Q-021 and Q-027 in a paper already held | Entered in both questions as the review's reading, unchecked |

Its confirmations of clue 4.1, of the attribution of `rnatemplated2025` and of the Sukunaarchaeum figures are its own reading of the sources and are secondary here.
