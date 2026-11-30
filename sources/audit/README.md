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
| `pamiec-chemiczna-prog-transferu-2026-11-30.md` | **not yet** | how long an apparently heritable chemical state can persist; see below |

## The duplicate removed in version 4.5

`audyt-literatury-2026-11-30.md` was removed. It was **not a second audit**: it
was byte-for-byte identical to the first 80,067 bytes of `results_1.md` and then
stopped mid-sentence, 16 KB short, at line 247. Both entered the repository in the
same commit. Sources here are append-only, and a truncated copy of a file that is
already kept whole is not a source; keeping it would have meant two versions of one
audit with no way to tell which was authoritative.

## The one not yet acted on

`pamiec-chemiczna-prog-transferu-2026-11-30.md` arrived against working version 4.3
from the functional-memory branch and was swept into the version 4.4 commit without
being read. It has since been read in full, and it carries a result this project
needs: **for any pre-fixed number of transfers there is a transfer interval at which
a bistable chemical state looks high through all of them and then collapses**, with
the critical interval computed and checked by a second method. That is the formal
version of what version 4.0 recorded informally when it refuted Q-024, and it is
stronger: a criterion based on a run of consecutive positive readings is never
sufficient, for any length of run.

It is listed in `TODO.md` as the next integration and in the brief as not
integrated, so it cannot be forgotten the way the hop-viroid plan was.
