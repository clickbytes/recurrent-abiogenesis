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
| `review-2026-12-01-v5.18.md` | v5.21, with five points left in `TODO.md` | an outside reading of version 5.18 in full: arithmetic and all 81 grades confirmed, eleven corrections of bookkeeping made; its own section below |
| `assessment-2026-12-01-seven-claims.md` | v5.23, with the full text behind clue 11.6 left in `TODO.md` | another assistant's assessment of seven claims in the author's own words, written without sight of this repository; six gaps entered as steps on existing questions, eleven sources read as abstracts, one clue and two sections marked |
| `outside-chat-2026-12-01-prereproductive.md` | v5.48; D-0033 in v5.60 | the author's conversation with another assistant on pre-reproductive life; nothing of this repository's overturned, one bridge narrowed, five of the conversation's own claims not found as stated; steps added to Q-005 and Q-032. This row was missing until 3 December 2026, so the generated brief said nothing had been done with the file |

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

**The index above did not list this review until version 5.23**, so the brief of versions 5.21 and 5.22 said of it *nothing done with it* while this section said what had been done. The brief reads the index and nothing else. Naming a file is not acting on it, and describing an audit is not listing it.

## assessment-2026-12-01-seven-claims.md

Another assistant's assessment of seven claims put in the author's own words: that life still begins, rarely and unseen; that there were many beginnings and the common ancestor is an appearance; that beginnings are eaten; that something may be forming and cannot copy itself yet; that living things were set aside because they would not grow in a laboratory; that some reproduce very rarely; and that a human lifetime is too short a window. The author pasted it on 1 December 2026 and asked for the gaps in research and in knowledge whose closing would establish those claims.

It was written without sight of this repository, so it is sorted here against version 5.22. **Entered in version 5.23**, on the author's word of the same day to add all of it: the one correction first and as far as an abstract reaches, then the gaps as steps on questions that already exist, then its sources, each read as an abstract against what the assessment says of it. What it leaves is in `TODO.md`.

**It overturns nothing the paper claims.** Its strongest verdict, that familiar organisms arising separately and converging on the look of common descent is strongly disfavoured, is the paper's own position (Sections 2.5 and 10.3).

| It narrows | Where the records stand |
| --- | --- |
| Separate origins of familiar organisms | **Nothing to narrow, and the first sorting of this assessment said otherwise.** Q-034 holds the author's words of 1 December 2026 that prokaryotes and eukaryotes were perhaps *two separate beings that developed separately*, and the sorting read the step that quotes them without reading the section of version 5.15 in the same record. That section already says what the assessment says, on the same ground: *the two partners were separate lineages, not separate beginnings: both use the same genetic code and the same machinery to read it* |
| A time is not one quantity: time to a first division, generation time in growth, time dormant, time needed to obtain a culture and the age of a lineage are five | Clue 11.6 says buried microbes *divide once in tens to hundreds of years* and Section 3.5 gives *generation times of tens to hundreds of years*. The abstract of the clue's source, which is the level it was read at, holds neither figure; it says growth rates are *orders of magnitude slower than laboratory-grown cultures*. The assessment says of the neighbouring literature that such figures are turnover inferred from measurement and a model, and no observed division. **Marked in version 5.23** in the clue and in Section 3.5, at the level of the abstract. The full text was not reachable, by the routes recorded in the entry of `starnawski2017`, so the figure is neither confirmed nor struck |
| A formal test of common ancestry examines nested relationships and not similarity alone | Section 2.5 said that any such test *ends up measuring sequence similarity*, on Koonin and Wolf 2010, and Section 10.3 gave that criticism of the test without the reply to it. The reply is the paper the assessment cites, Theobald 2011, and its abstract says that for real proteins *phylogenetic structure is much more important than sequence similarity*. **Marked in version 5.23** in both sections. Neither section used the test as support, and neither does now |

| It adds | Held before version 5.23? | Entered in version 5.23 as |
| --- | --- | --- |
| A system that copies itself rarely has to outlast the wait, so the slowest copying a setting allows is set by its rate of loss | In part. Q-033 and Section 9.1 hold three half-lives, for ribosomal RNA, and use them for what a search can see. Nothing stated the consequence for the claim: *reproduces very rarely* is open only where loss is slower still, and no rate of loss is recorded for any such setting | a step and a dated section in Q-033 |
| Slowness has three explanations with different predictions: a mechanism not yet efficient, an adaptation to scarcity, a missing partner | No. The records did not say what would tell them apart | a step in Q-036, with a first proposal marked unchecked. Q-005 gains a step and a caveat: its figure is for what translates, so its count cannot show a system without the common machinery |
| *Not yet* names a transition, and it has to be specified: the capacity missing, what would supply it, the observation that shows heredity acquired, the result that ends the reading | In part. Q-016 asks it of one RNA and Q-036 asks whether a crossing was ever measured. Neither required it before an object is called a precursor | a step in Q-036 |
| Taking the organisms out changes the chemistry as well as the eating | In part. Section 25.2 says filtrate keeps active enzymes; the comparison of whole water against filtrate was written as a comparison of loss alone | a step in Q-009 |
| Whether a system of another chemistry would be eaten at all is a measurement, and the biosphere may also feed it | In part. Section 25.2 has both signs. No step measured how long a polymer of another kind lasts in natural water; Q-006 asked only whether it is detected | a step in Q-006 |
| Mineral assemblies of living form made from natural spring water, as the control for shape | In part. Q-007 holds the lesson of the nanobacteria; the source was not in the bibliography | a step in Q-031, and `garciaruiz2017` |

**Out of date when received, because the records already hold it**, most of it in a sharper form: the bound of three over exposure times detection probability (Section 9.1, with the probability a function of time, and the result that the published searches would need a probability of 5.5 to 219); its four separate questions of persistence, transmission, independence and timing (the axis of D-0030, the four-part test of Section 4.3 and the three words of Section 1.4a); that the last common ancestor is not the first life and that one surviving genealogy does not count beginnings (Line 7, Q-011, Section 2.5); a survivor of an old independent origin against origins now (Classes I and II of Section 1.1); eaten before establishment, and rare formation against frequent formation with fast loss (Q-033, Q-009, Section 16.2); the gel that keeps a function while its material is replaced (Q-032); what a laboratory or a pipeline fails to show (Line 6, Q-005, Q-019); and counting over a population in place of watching one individual for a lifetime (exposure in litre-years).

**Its sources.** Eleven of the works it uses were not in the bibliography and are entered in version 5.23: McDermott and colleagues 2015, Zhu and Szostak 2009, Cleland and Copley 2005, Kaeberlein and colleagues 2002, Imachi and colleagues 2020, Lloyd and colleagues 2018, Lomstein and colleagues 2012, Morono and colleagues 2020, Kashyap and colleagues 2026, García-Ruiz and colleagues 2017, and Theobald 2011. Each was read as an abstract against what the assessment says of it, and the abstracts are kept in `sources/abstracts/assessment-2026-12-01.json`.

For nine, the abstract supports what the assessment says. For two it supports the substance and not the figures: the abstract of Imachi and colleagues has a *decade-long isolation* of an *extremely slow-growing* archaeon living by syntrophy, and not the twelve years, the lag phases of 30 to 60 days or the doubling times of 14 to 25 days; the abstract of Kashyap and colleagues has generation times inferred from the uptake of deuterium, *from days to years*, and not the 354 days or the cells that took up label late. Those figures are the assessment's and are unchecked. An abstract supports its own words and nothing more, so nothing here was read in full.

Its eleven identifiers were looked up at Europe PMC on 1 December 2026, and each is a paper of the authors and year it gives; five needed more than one attempt because the service returned errors or did not answer. The two works it names without an identifier were found by author and year: Morono and colleagues 2020 is PMID 32724059 and Kashyap, Caro and Templeton 2026 is PMID 41851130. Cleland and Copley 2005 was not found there under `AUTH:"Cleland CE" AND AUTH:"Copley SD"`, which is a statement about that index; Crossref holds it, in the journal the assessment links and again as a book chapter of 2010.

One citation is misplaced. Its opening sentence, that separate origins are *strongly disfavored by molecular evidence*, cites PMC6156271, which is Lloyd and colleagues 2018 on uncultured microbial cells, the paper it cites again further down for uncultured organisms. The verdict does not rest on that link: Koonin and Wolf 2010, which it cites later, is the source for it and is in the bibliography.

**`lifeform-wannabies-2026-12-01/`** (version 5.81) is not an audit received: it is this repository's own first pass over the numbers of the author's second repository, kept here so that it is not lost. Its README says what was reached and found. Acted on: the table of candidates in Q-036 marks that manuscript's statements as not compared.
