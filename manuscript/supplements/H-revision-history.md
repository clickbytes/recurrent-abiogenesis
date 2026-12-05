## Supplement H. Revision history


~~Eight passes, 1.6 to 2.3.~~ **Corrected in version 5.21:** every pass since version 1.6, newest first. Each row is one substantive change, with the version that made it and the direction it cut: **for** the hypothesis, **against** it, or **neutral** where it altered method without favouring either side. This table replaces seven separate changelogs, which together ran to 140 lines and restated the same corrections in several places.

The distribution is the point of keeping the record. ~~Of 47 rows, 12 cut against the hypothesis and 6 cut for it.~~ **Corrected in version 5.21:** that count was typed here at version 2.3 and stood unchanged through every version after it, while the abstract sent readers to it. The count is computed from the rows below and printed in `build/BRIEF.md` and by `python life.py stat`. It is not typed here again. A reader deciding how much weight to give the paper's own judgement should use that ratio rather than any single section.
### H.0 Changes by version, newest first

One subsection per pass. The thematic sections below, H.1 onwards, hold the same changes grouped by kind for the versions up to 2.6.

#### Version 5.208

| Change | Cut |
| --- | --- |
| **Q-032 now says that the sibling's iron case does not show the criterion, rather than that it fails it: no fresh-structure null was measured.** | neutral |
| **The shared vocabulary gains terms of flow (stock, flow, lifetime, threshold, drive) and the senses `heredity:limited` and `heredity:unlimited`; a threshold is claimed only when a breakpoint beats the best smooth model.** | neutral |

#### Version 5.207

| Change | Cut |
| --- | --- |
| **Clue 3.1 no longer reads that a prion strain can start from nothing but the protein; the source shows variation and selection within a lineage, and the de novo line is background it cites.** Clues 12.1 and 12.2 now say what their tests show: repeated recovery from random pools in vitro, and no link found rather than independence shown (task T-0363) | against |
| **The signatures of L1 and L2 no longer say an origin was observed: replication was detected, and provenance was inferred from sequence.** L3's "new initiation" is glossed as strand chemistry; its novelty stays `unit`, after a review found a first attempt to lower it wrong (task T-0363) | against |
| **Section 27.2 states the sense of the rate the track measures: a new unit from existing parts, not a chemical origin and not evidence of a beginning from nothing.** W-07 and W-25 say the same; X1 bears on a lineage only as a state in it (task T-0363) | against |
| **Q-032 and FM-007 record an iron exchange from the sibling on the fate of carbon, in which carbon-rich solids keep their form through a third new iron, and say that it does not answer them; Q-051 records the ladder of isotope clocks as substitutes for time.** | neutral |

#### Version 5.206

| Change | Cut |
| --- | --- |
| **Ninety uses of general words that carry evidence do not say which sense they mean, forty of them in this paper.** An audit of 1,125 uses of origin, independent, heredity, lineage, alive, new, arise and twin across five sibling repositories found them; each now carries a sense note, and the claims that rest on a stronger sense than their evidence are listed for regrading (T-0363). The weakest: clue 3.1's new prion strains are new within a lineage, not new to nature; the abstract's 'new hereditary systems' rests on new heritable states. | against |
| **A controlled vocabulary of likeness, `docs/VOCABULARY.md`, names six causes (homology, xenology, homoplasy, abiotic mimicry, method artefact, catalogue and time artefact), nine dimensions and the senses of general words, and makes 'unresolved' the default.** An independent start is claimable only when causes I, II, IV, V and VI are excluded. Adopted by D-0046; Line 14 gains 26.5. | neutral |
| **Supplement E.8 states the twin vector, and degeneracy as a general limit: a double solution to one function is not by itself evidence of separate origin.** | against |
| **Supplement D.4 adds four relation kinds (Elvis taxon, polyphyly, dubiofossil, deep homology), each with its rivals; Q-048 names non-orthologous gene displacement as the rival to doubled systems; Q-051 gains the Signor–Lipps effect; Q-052 asks which pattern of the vector would mark an independent start.** | neutral |
| **A warning tool, `tools/vocab_lint.py`, flags records that use a general word without a sense; it never blocks.** | neutral |

#### Version 5.205

| Change | Cut |
| --- | --- |
| **The lipid divide has a rival reading that this paper did not state: a mixed membrane in the common ancestor.** Hybrid archaeal and bacterial liposomes were stable (`shimada2011`, abstract) and *E. coli* with about 20-30% archaeal lipids grew normally (`caforio2018`, abstract); `lombard2012` is not read. Recorded in Q-048 (task T-0361). | against |
| **The limit on the neutral-site test in Supplement E.3 rests on de novo Qβ products whose reality was disputed as contamination.** The limit is the one that lets two independent origins share apparently neutral sites; Section 15 supports it without those products. | against |
| **The look-alikes classified apart are errors of splitting, which cannot hide an independent origin; hiding one needs lumping.** Supplement D.4 (task T-0361). | against |
| **Clue 10.6 separates descent from age.** The shared CRISPR spacers and phage regions of *Desulforudis* on three continents establish descent; the authors' 165-55 Ma is a tectonic argument, and a clock estimate reported by them gives about 2,800 years to 3.1 million years. Section 13.6 records the case. | neutral |
| **Supplement E.3 and E.4 add a compositional analogue of the neutral-site test, remote-homology methods and the point that capture defeats every homology criterion.** None is a result. | neutral |
| **The null of dispersal in Q-014 is mixed, not global, and isolated deep niches exist.** From `segawa2018` (full text) and `becraft2021`. | neutral |
| **Q-051 asks which substitutes for time can refute a conjecture about events rarer than a human window of observation.** Bathybius is recorded in Supplement D.5 outside the count until its source is read. The assessment behind these rows is in `sources/audit/assessment-2026-12-04-distant-twins.md`. | neutral |

#### Version 5.204

| Change | Cut |
| --- | --- |
| **The base rate of version 5.203 had reached three of the places that state it and not the others.** Supplement D.5, Section 19.2 and Section 26.3 said zero of five closed cases with two open; the abstract, Section 23.1, the row V1 of Supplement F and question Q-045 went on saying six, and the popular summary of version 5.203 repeated six from the abstract. All now say five. The count is held by no record, so its sentences are named in `manuscript/EXPECT.json` and the build stops when one moves without the others. Found by a review of the whole after the release (task T-0357) | neutral |
| **The abstract no longer says that not one clue rests on a source read in full, and the reading levels of 37 sources follow the readings.** The sentence was true from version 3.8 to version 5.6 and Section 19.2a struck it in version 5.12; the abstract kept it under a paragraph that says where the paper stands now. And for 37 sources a clue, or the list of numbers, records a reading in full made in versions 5.76 to 5.203, while the bibliography still gave the level as an abstract: the table of Section 19.2a said 31 of 81 clues rest on a source read in full, and it is 56. Two sentences of Sections 19.2a and 19.2b that said most clues rest on an abstract are struck. No statement mark and no grade is changed by it: a source read in full is not a clue confirmed. Nine sources that were reached and whose records do not say they were read through are left as they were (task T-0359) | for |

#### Version 5.203

| Change | Cut |
| --- | --- |
| **Section 9.1 went on saying that Line 6 carries two of the eight clues at the highest grade and is where the case is strongest; it carries none of the six.** Clue 6.5 was regraded to partly discriminating in version 5.143 and clue 6.1 in version 5.146, and Section 19 was corrected each time while this sentence was not. Struck and dated, and the words that the line is where the case is strongest are struck with it, since they stood on the count. Found through the generated list of gaps, whose entry in `manuscript/PRECISION.json` still quoted the struck *only 8*: the entry now quotes the live sentence. Task T-0338 closed | against |
| **Clues 3.3, 12.2 and 3.4 named a journal and a year as their source; they name the authors now.** *Nature Communications 2026* is Urayama and others, and *Virus Evolution 2022* is Sadiq and others. The entry for the first had no authors at all: they are transcribed, with the volume, the article number and the PMID, from the record Europe PMC returned for its DOI on 3 December 2026, and the entry says they were not read from the article. No statement and no grade changes. Task T-0220 closed | neutral |
| **The reference list printed `legendre2018` as a paper of 2018; it is of 2019.** The entry's year was corrected in version 5.78 and the line the list prints was not. The paper is Frontiers in Microbiology 10, 430. A separate paper of 2018 by the same group, which a review said clue 4.9 runs together with this one, is not added: read in full on 3 December 2026 under task T-0086, the paper of 2019 holds what the clue says of pandoraviruses. Task T-0223 closed | neutral |
| **Section 26.3 still gave the register's base rate as zero of seven; it is zero of six closed cases, with one reopened.** Supplement D.5 and Section 19.2 were corrected in version 5.60, when the fourth domain in metagenomes was reopened because its only source lists three possibilities and resolves none; this sentence was named in the task that asked for the correction and was not brought to it. Struck and dated in place. The other parts of that task were done in version 5.60. Task T-0101 closed | for |
| **The source of clue 7.1 had been held in full since version 5.76 and stood as read at its abstract; it is read in full.** `moody2024`, the one source of a clue that discriminates. Both halves of the clue are in the text, and the mark stays *found*. The text says what the clue does not: the ecosystem around the last common ancestor is inferred from the metabolism reconstructed for it and is not observed. No statement and no grade is changed in this pass; whether the wording and the grade stand is task T-0343. Four of the six clues that discriminate now rest on a source read in full, and two on an abstract, `leipe1999` under clue 4.3 and `yamaguchi2012` under clue 9.1, neither of whose full texts could be reached on 3 December 2026. **The table of Section 19.2a moves by five clues and not by one,** from 22 whose best source was read in full to 27: clues 5.5, 7.2, 7.3 and 7.4 cite the same article, and a reading level is a fact about the source. The text was set against clue 7.1 only; for the other four the mark of each says what was compared, and none of them was compared in this pass | neutral |
| **Three register records cited no source; each now cites the article its name or its figure is in.** R3: its 165 nucleotides are in `lee2023`, as the median of all the monomers of that survey, and the match is on the figure alone. R4: `daghino2026`, new in the bibliography, names DmlaVdlRNA1 and gives its 767 nucleotides; its circle is inferred and the absence of DNA rests on one sample. R5: `wu2025`, new, names CCAV at 114 nucleotides, and `wu2025concern`, new, is the journal's expression of concern, which places the sequence in the human genome and so bears on the record's kill criterion; whether it is met is task T-0345, and the record is not closed here. All three are marked *found in part*, and no record is left *not compared*: of 21, found 5, found in part 15, not found 1. Three open texts are held and one is read and not kept. No level and no signature is changed. Task T-0245 closed | neutral |
| **Record R1, viroids, was marked *not found* against the abstract of its source; the full text holds its size and its replication.** `diener2016` read in full: lengths of 246 to 401 nucleotides, of which the record's *about 250-400* is a rounding, and autonomous replication. `flores2022`, new in the bibliography, says in its own words that no helper virus is needed and no protein is coded. The founding reports of 1971 and 1978 were not reached beyond one abstract. R1 is *found in part*, and of 21 records none is now *not found*: found 5, found in part 16. The passage that record L3 quotes from `jain2020` was checked against the authors' manuscript itself and stands, with one character different. No level and no signature is changed. Tasks T-0183 and T-0178 closed | neutral |
| **Twenty-six bibliography entries that carried no identifier carry a DOI, nineteen of them a PMID as well, and one entry gains its title.** Found by a lookup agent by title or citation; each DOI was then asked of Crossref by itself, and the title, year and first author it returned were set against the entry by script before anything was entered: 25 agreed outright, one entry names no author (`dvgreview2024`) and one differs by an apostrophe (`ohara2016`). `karl1989` gains the title Crossref gives for the DOI it already held. None of the twenty-six is cited by a clue or a register record. Left as they were, with what was found recorded in task T-0133: nine entries for which the match is doubtful, and nineteen for which nothing was found, most of them proposals of the taxonomy committee, data sets and two books. 29 of 354 entries now carry neither a DOI nor a PMID | neutral |
| **Clue 5.6 was compared with nothing; the abstract of its source was reached and holds the half that is the source's.** `vaitilingom2012` gives no abstract at four services; a fifth route, the open archive HAL, has it, and it is held as the page gave it. It holds the counts of cells in cloud water. It does not hold one droplet in 20,000, which is this paper's own estimate, nor the volume of a droplet the estimate needs. The clue is marked *found in part*: of 81 clues, found 49, found in part 30, not compared 2. No grade changes | neutral |
| **Two entries of the reference list say how far they were read.** `hajimorad2009` is marked as read in full and `millar2008` as secondary, each from what its own annotation already said. 26 entries state no level, and for none of them does a record say that a reading took place; they are listed in task T-0224 | neutral |
| **Clue 7.1, that LUCA lived in an ecosystem, goes from the highest grade to the middle one and from certainty A to B.** Its one source, read in full on 3 December 2026, offers the ecosystem as its own inference from a reconstructed metabolism. One study is the condition of certainty B. Its authors draw the ecosystem from the metabolism alone, so the standard view predicts it with no added assumption and the condition of the highest grade is not met; the two views differ on what the clue names, whether the neighbours were relatives. The 81 clues stand at 5, 31 and 45, where they stood at 6, 30 and 45, and at the highest grade there are four of certainty A and one of C. The statement is unchanged. Sections 1.5, 9.1 and 19 follow. Task T-0343 closed | against |
| Section 6 still called clue 3.3 one of the nine clues with discriminating power 2. Nine was the count until version 5.31, and the sentence followed none of the regradings since. It says five | against |
| Found by the same reading and not filled: the certainty of a clue has never been read against its condition. Version 5.142 read every clue above 0 against the condition of its discriminating power only. 48 clues are graded A, undisputed in the literature, and 23 of them cite one source or none. Raised as task T-0346 | against |
| **Five sources known here through an abstract or through someone else's reading were read in full, and what was taken from them was found.** `imachi2020` and `kashyap2026`: the twelve years, the lag of 30 to 60 days, the doubling time of 14 to 25 days and the 354 days are in the articles; *labelled late* is the assessment's wording for a sentence that is there in other words. `rnatemplated2025`: an outside review's account of what it says of earlier reports is found, and questions Q-021 and Q-027 had put it more broadly than the article does, which gives the reports of 1973 and 2001 one sentence. `biebricher1996` and the study of false positives in occupancy, both held until now as an audit's reading: the figures are found; 281 cells is a sum of three counts and is not printed. Four files are held under their licences and one was read and not kept. Clue 2.1 now rests on a source read in full: of 81 clues, 28. **One statement of Section 4.1 says more than its source:** the cause the authors of 1996 gave for finding nothing in cells is one sentence about nucleic acid binding the polymerase, and the section joins to it a preference for DNA that the article reports in vitro and does not join. Owed in a pass of its own, task T-0347. Tasks T-0216 and T-0218 closed | neutral |
| **The two later papers on the formal test of common ancestry were read for what they say of its author's reply.** Section 10.3 says of that reply that the later criticism is not answered by it, and that the test is not shown to measure similarity alone. The papers of 2014 and 2016 answer the reply by name: they call its account of the simulated sequences incorrect, and the second concludes that the counterexamples found a drawback of the test, "of relying on sequence similarity". Neither disputes the common ancestry of the real proteins. Recorded in the three entries of the reference list; the three texts are held. The sentence of Section 10.3 is owed a correction in a pass of its own, task T-0348. Task T-0213 closed | neutral |
| **For the lentiviruses, the age the source of clue 10.5 calls biased is the young one, and the old one comes from copies preserved in host genomes.** That is the condition the clue itself names as what would end it for a family, met by the clue's own source. Recorded in the clue; what follows for its reading under the hypothesis and for its grade is owed in a pass of its own, task T-0148 | against |
| **All seventeen proposals that the virus lists name for a species leaving a placement have been read; fourteen had not been fetched.** The 106 species that left the order of tailed phages in 2021 are three things, all following from its abolition: 57 lost their family too, 29 passed into five families made that year, 20 kept their family. The three single movements, unread until now, were each made on a finding about the species: one shares no gene with the family the shape of its particle had put it in, one has a genome of two kinds, one was entered in a family by mistake. **The rise of the species with no family from 19 to 2,078 in one revision is counted to its cause:** 1,774 are in genera of the three families abolished that year, 285 in genera new to the list, 19 in genera that had none (`analysis/ictv_revisions.py --origin`, with a saved run and two new cases in its self-test). For the realm Volvereviria, of which the committee's document says its proteins suggest an independent origin, what is published on where the group came from was looked for by eight saved queries, and no abstract says. Section 21 and questions Q-043 and Q-037 record it. The route to the proposal files, which is not the one the lists' names give, is in the analysis folder. Tasks T-0003, T-0156, T-0152 and T-0002 closed | neutral |
| **The sources behind five of the closed cases of Supplement D.5 were read as far as they could be reached, and four of the rows say something their sources, as read, do not.** *The topology was artefactual*, of the giant viruses, is in no part of the paper it rests on, read in full: that paper says its trees refute the hypothesis and that the test rejected the rival topology "in only a subset of these cases". For the human origin of the hepatitis delta virus, the one source read in full says the origin "is unknown" and lists the human origin among current hypotheses; none of the four says it was refuted, and the years the row gives are those of the discoveries. The year 2022 of the ribozyme row was found nowhere. The retraction of the arsenic bacterium is found, in the journal's notice of 24 July 2025; its grounds were not reached, and *did not incorporate* is this supplement's wording where the abstracts say *not detectable*. The paper on the fourth domain in metagenomes, read in full, gives four explanations and settles none, and calls extremely unlikely one that this supplement had once given as likely; the row stays open. Each row says so in a dated addition; no verdict, count or base rate is changed in this pass. Owed: the wordings, task T-0350; whether the case of the human origin is closed at all, on which the base rate depends, task T-0351; six texts not reached, task T-0349. Tasks T-0151, T-0090, T-0091 and T-0100 closed | against |
| **The figures fifteen clues quote were looked for in the full texts of their sources.** Most are there as the clue gives them. In seven clues something is not: the depth of clue 1.1 is 173.15 m and the clue says about 175; clue 3.3 states a survey of 2025 for which it cites no source; *unknown until 2024*, of clue 6.2, is true of the description and not of the data; the 136,000 years of clue 8.1 rest on a university's announcement, the paper not having been reached; *first seen in 1995*, of clue 8.8, is in its source the first known appearance in a trade; clue 11.2 quotes a sentence with *one* where its source prints the numeral; and the 89 percent of clue 11.7 is this paper's division of two counts, 89.5. Each clue says so in a dated paragraph. No mark and no grade is changed, and the corrections are owed in a pass of their own, task T-0353. Eight open full texts are now held, seven more were read and not kept, and one abstract that no file held is saved. The check of figures lists 8 clues where it listed 17, after two defects of the check itself were repaired; a third is recorded as task T-0352. Task T-0192 closed | neutral |
| **Fifteen cited sources that this repository held only as abstracts were read in their texts, through a second route.** Six are the authors' manuscripts, five preprints, one an institute's interim report of the paper, and three published articles, of which two have their text layers held. Sixteen clues and records each say, in a dated paragraph, what the text holds. The marks stay, and in seven the text says less than the statement: the 70,000 years of clue 10.3 are in no part of its source; two of the three parts of clue 12.3 are not in `fontana1998`; the paper at the DOI of `ling2025` has another title than the entry and does not hold that its cage is larger than a ribosome; `krupovic2019` does state, as an observation, that the hallmark replication genes have no close cellular homologs, which the note on clue 4.2 said it did not; the zeta record says no database search is reported where the preprint reports one; and the two figures after rain of clue 1.5 are in no part of the article. Sixteen sources gave no text, one of them its supplement only, and each entry says why. The corrections are owed, task T-0354. Task T-0344 restated | neutral |
| **Seven of the ten numbers of Section 25.2 that rested on the audit's reading were read in their own sources.** Every figure is there and no state changed; fifteen of the eighteen numbers are now read here and three by the audit, whose sources were not reached (a supplement, a published article known only by its preprint, and one paper). What the texts add is conditions the section's sentences leave out: the turnover of dissolved ATP in one to two days is an estimate at the lowest rate seen; the DNA of the Adriatic sediments was compared with surface water outside one harbour, not the water above them; the half-life of environmental DNA is a model's for animals in tanks; the soil was mixed with maize tissue; and the paper on RNA after lysis says that in the sea the turnover would be faster. Section 19.2c says so in a dated paragraph, the sentences of Section 25.2 stand, and their correction is task T-0355. Two open articles are held. Task T-0169 closed | neutral |
| **Two of the gaps reported earlier in this version were not gaps.** The row on the second routes said that the 70,000 years of clue 10.3 are in no part of its source and that two of the three parts of clue 12.3 are not in `fontana1998`. Both are true of the source read and wrong of the clue: each cites a second source that holds what the first lacks, `sabin2020` read in full and the abstract of `schuster1994`, and both records already said so. The two notes are struck where they stand and the two items of task T-0354 are withdrawn. A source read against a clue is read against the whole of what the clue cites | for |
| **Seven clues corrected to what their sources say, and one sentence of Section 19.** Clue 1.1 gives the depth as 173.15 m, not about 175. Clue 3.3 gives 29,959 obelisks, not nearly 30,000, and no longer says they are widespread in the ocean: that rested on a survey of 2025 known here only as a title in a reference list, and Section 19 drops the ocean with it. Obelisks were first described in 2024 and not unknown until then (clue 6.2 and Section 19). The 136,000 years of clue 8.1 are said to come from a university's announcement, and the rail that came back is of the same family, not the same rail. The crayfish of clue 8.8 first appeared in a trade in 1995. Clue 11.2 quotes its source with the numeral the source prints, and clue 11.7 gives 10,181 of 11,378 where it gave about 89 percent. Task T-0353 closed | against |
| **What the second-route readings left owed, made.** Clue 2.6 says that self-replicating programs *tend to* arise, with no *explicit* fitness function, in about 40 percent of runs. Clue 4.2 no longer says its source does not state the lack of cellular homologs as an observation: it does, for the hallmark genes. Records P3 and P4 say the preprint searched by BLAST, where they said no search was reported. Three sources read in full have the level that says so. A third item of that row was not a gap either: the figures after rain of clue 1.5 were read from the deposit by an earlier pass. Task T-0354 closed | neutral |
| **Six sentences of Section 25.2 say what their sources measured.** The turnover of dissolved ATP is an estimate at the lowest uptake rate seen, in tests above the ambient concentration; the extracellular ATP of 0.48 micromolar is from the filtered broth of a laboratory reactor and its authors call it negligible; the DNA of the sediments turned over in about 10 hours in surface water outside one harbour, not in the water above them; the half-life of environmental DNA is a fitted model's, for two animals in tanks; the soil was mixed with maize tissue, and the range is 14 to 29 hours; and the RNA that persisted ten days is ribosomal RNA from one burst culture, whose authors expect faster turnover in the sea. No figure feeds a calculation, so no result moves. Task T-0355 closed | against |
| **The closed cases of Supplement D.5 say what their sources say.** The giant viruses: a reanalysis took its trees to refute the fourth domain, and nothing in it calls the topology an artefact; D.6 is corrected with it. GFAJ-1: no covalently bound arsenate was detectable, which is not the same as none incorporated, and the grounds of the retraction were not reached. HDV in humans: the years are those of the reports of deltaviruses elsewhere, and no source read dates a closure. The HDV ribozyme: nothing of 2022 was found. Task T-0350 closed | against |
| **Section 4.1 gives the reason the authors of 1996 gave, and their judgement against this paper.** The section said they proposed a specific cause, competition from DNA template together with the load of nucleic acid in the cytoplasm. The article, read in full, gives one reason, hedged, the binding of the polymerase by the nucleic acid in cells, and says that template-free synthesis seems unlikely to play an important role in cells. Both are now in the main text. Task T-0347 closed | against |
| **Section 10.3 says that the later criticism of the formal test of common ancestry answers its author's reply.** The note said it did not. The two later papers, read in full, answer it by name and conclude that the test relies on sequence similarity. The paper does not use the test as support, so nothing of the argument moves. Task T-0348 closed | neutral |
| **Clue 10.5 no longer reads the lentiviruses for the hypothesis.** It read the old dates of viruses as resting on an assumption of co-divergence. For the lentiviruses, the case its source names, the old date comes from copies preserved in host genomes, and the source calls the young one biased. The grade stays at A1, because what was observed is undisputed; the reading now holds, if at all, only for families with no such copies. Task T-0148 closed | against |
| **The human origin of HDV is no longer counted as a closed case, and the base rate is zero of five closed, with two open.** Supplement D.5 had it closed as descent. No source read says it was refuted; the one read in full says its origin is unknown and lists origination from the human transcriptome among current hypotheses. This paper counts a case closed only on a source that closes it, so the row is open until one is found. D.5, Section 19.2 and Section 26.3 follow; that none of the cases resolved in favour of independent origin stands. Taken on the author's delegation. Task T-0351 closed | for |

#### Version 5.202

| Change | Cut |
| --- | --- |
| **The sentence that a donor with a first detection of alpha is no more likely to be positive again says more than 2 of 48 later runs can carry.** Section 4.2 and Q-001 said so, and the row of version 5.199 repeats it. Struck and dated: the interval on 2 of 48 is 0.5 to 14.3 percent, against 1.5 to 4.4 for 15 of 561, Fisher's exact test p = 0.64, and a rate up to five times the background one is not excluded. The wording is now that no difference was seen. The comparison was made after the result was seen and the runs of one donor are not independent. Task T-0314 closed | against |
| **Q-026's third reason and the sentence that a chamber opened once has a detection probability that is zero for every purpose were too strong, and are struck and dated.** Written in version 5.156 on a table of the share left of a product made at one moment; for products released at times spread evenly through the wait the share left is 0.049 at a week for the shortest half-life held and about 0.001 to 0.005 at a year, not 1.44e-09 or zero. The first two reasons stand alone, so the answer, that there is no bound, stands. Task T-0299 closed | against |
| **The three media of the half-lives were named in two ways, and the older names are corrected where they are read as measurements.** The source's Table 1 gives half-strength natural seawater, seawater diluted to 1 percent and artificial seawater; the older text said natural, diluted and artificial water. Sections 9, 14, 19 and 25 had already been corrected, with the old wording struck; the rest of the older wording was Q-026's first table, Q-033's table and Q-006's line on a different experiment, which names no half-life. Q-033's ceiling sentence, which repeated the figure 1.44e-09 that task T-0299 had struck in Q-026, is struck there too. Tasks T-0298 closed | against |
| **Sections 25.2 and Q-009 did not say at what concentration of nucleotides an extension has been shown.** The reactions of `rnatemplated2025` ran at 1 to 4 mM by the audit's reading, against 0.48 micromolar free ATP in the richest setting outside cells held here and 138 picomolar in the ocean; whether a polymerase extends anything at those concentrations is not in the records. Said now in both; the search for what the enzyme needs is T-0329. Task T-0204 closed | against |
| **Eight entries of the index were found in part and four gave the atlas's downgrade criterion as its verdict; all are corrected in one pass of their own.** ENT-028 had stopped a quotation before "absent extraordinary additional evidence of an independent origin", the only one of the eight that changed how firm a control is; ENT-029 said reported where the atlas says estimated; ENT-002 attached "remain unresolved" to a list the atlas does not give it; ENT-038 wrote a symbol as words in quotation marks; ENT-046 gave its own translation as a quotation; ENT-045, ENT-047 and ENT-048 described a setting or a model in words the track does not use. Each carries the source's words now, checked against the atlas and the track's texts; the statement of the entries moves from found in part to found for 8, 34 found and none in part. ENT-025 and ENT-027 state the criterion as a condition. The old line of each entry is kept in its record. Tasks T-0173 and T-0175 closed | against |
| **Section 4.2 called a first detection after an empty sample an appearance, and Q-001 had shown in version 5.97 that the same pattern occurs in a donor already known to carry the element.** The word is now said to be the name of a rule and not a finding that anything began; the whole-cohort count already says first detection. The earlier uses are left standing and are to be read that way. Task T-0038 closed | against |
| **Clue 7.5 regraded from certainty A to B.** Its figure, 28 percent of transfers with the signature of extinct donors, rests on one study of 36 cyanobacteria that calls its analysis preliminary and says the accuracy of its method has not been assessed; Section 1.5 gives B to a finding on one study. The clue is at power 0, so no count of the paper moves. Task T-0005 closed | against |
| **Section 25.2's paragraph that opened *The factors now have measured values, for the first time in this paper* is struck and qualified.** Three of its figures are not measurements of what the sentence says: the 138 and 57 picomolar of dissolved ATP are the audit's division of pools by the thickness of the layer; the tens of picomolar of free nucleosides hold for adenosine alone; the 0.48 micromolar of ATP is from a reactor for phosphorus removal and not a natural biofilm. The comparisons were made in version 5.35 and the three were found in part, each left for a pass of its own, which this is. Task T-0170 closed | against |
| ENT-029 now names the paper that isolated its organism, `imachi2020`, which the atlas gives as the case's primary source and the entry did not cite; its statements are still compared with the atlas and not with the paper. Task T-0214 closed | neutral |
| **Clue 8.9 narrowed and regraded from A to B; clue 4.2 regraded from A to C; clue 12.3 marked as resting on one source.** Clue 8.9 said fitness had risen for more than 75,000 generations and fitted a power law; the sources held give 75,000 and 77,000 generations and power-law fits to 50,000 and 60,000 (two papers added as abstracts), and none says that fitness is still rising at 75,000. Clue 4.2 reports a scenario whose source says that no consensus on the origin of viruses exists; certainty A, undisputed, did not hold. In clue 12.3 the three properties are in the abstract of `schuster1994` and none in that of `fontana1998`. Both regrades are at power 0 and 1, so no count of EXPECT.json moves. Tasks T-0044 and T-0211 closed | against |
| The 15 percent figure of Supplement G has its origin (Kvist 2013, a barcode-coverage figure of one gene and not of sequence data of any kind), and the 2026 mirror-life proposal its primary paper (`mackenzie2026`, already in the bibliography). The 83 percent recovery figure of Section 20.2 was closed in version 2.6. Task T-0242 closed | neutral |
| Seven bibliography entries gain a PMID, and six of them a note saying that the title in their older note is the audit's wording and not the paper's (ghafari2021, gianni2026, katla2025, meng2025, schaeffer2022, vallejomarin2015, whose page locator also differs from the record found). Found by a title search of Europe PMC on 3 December 2026; four keys (aguerayarcas2024, salehiashtiani2006, vasas2010, ictv2026) returned no match and tasks T-0132, T-0133 and T-0220 to T-0224 stay open for them | neutral |
| Six sources read in full instead of in abstract (`cervera2016`, `lezzhov2022`, `lezzhov2025`, `roth2014`, `weinberg2015`, `sarcar2018`), all open access. R2 and M3 stay *found in part*. Not found in the full texts: R2's size of 150 to 700 bp, M3's size of 40 to 70 nt and its single origin plus transfer; differs: M3's signature HF, the discovery being a BLAST and CMfinder pipeline. R2 leaves out that the LTR is reported methylated and the loci silent. The marks were set and nothing corrected; the corrections are owed. Tasks T-0179 and T-0144 closed | neutral |
| **R2's size and M3's size and signature HF are struck.** The full texts give R2's element as 400 to 1000 bp, not 150 to 700; they do not give M3's 40 to 70 nt, and describe M3's discovery as a BLAST and CMfinder pipeline with homology searches, so HF, a discovery that did not presuppose similarity, is withdrawn (M3 now carries RC and MI). R2 gains the reported methylation of its LTR and silence of its loci beside its level 2-3, which is left. Task T-0332 closed | against |
| A script (`analysis/corrections_check.py`) asked Crossref and Europe PMC about every key the records cite. Of 124 asked, none has a retraction or an expression of concern; seven have a correction notice, not yet read (`bowers2017`, `cervera2016`, `glavin2025`, `jerome2022`, `kachale2023`, `ling2025`, `martel2008`); five keys are unchecked (three with no DOI or PMID, two with an arXiv or Zenodo DOI). Task T-0036 closed, and T-0333 raised for the notices | neutral |
| Seven clues found on abstracts were read against the open full texts of their sources (3.5, 4.4, 4.5, 4.9, 8.5, 10.5, 11.5; task T-0086, first batch of fourteen). No mark moved. Clue 4.5 says Inocles are of distinct origin, which its source does not say: a correction owed (T-0334). Clue 8.5's *parasite* is not in either source. The Blastocrithidia half of clue 4.4 rests on a paper that is not open and stays at abstract level | neutral |
| **Clue 4.5 is corrected:** it said that Borgs and Inocles are of distinct origin and found in archaea and in mouths; the full texts say so of Borgs alone, and describe Inocles as plasmid-like elements of bacteria (*Streptococcus*) in 74 percent of people. The grade is left; the mark stays *found in part*. Task T-0334 closed | against |
| Eight more clues found on abstracts were read against open full texts (7.1 to 7.4 and 5.5 on `moody2024`; 3.6; 10.3; 10.4; task T-0075, first batch). No mark moved. Found only in the full text: clue 5.5's 'soon after the Earth became habitable' is not the source's words; clue 7.3 drops the body's hedges ('may suggest'); the '1,000-year-old skeletons' of clue 10.3 is not in `sabin2020`; clue 10.4's viruses and animals are not in `duchene2016`, which covers bacteria | neutral |
| Robustness of the whole-cohort first-detection rates, three analyses with predictions committed before they ran (`analysis/obelisk_cohort_robustness.py`). 'Two thirds' of delta carriers' later runs empty is a pooled share (32 of 47, six donors, one supplying 38 percent), not a typical donor's. Alpha's rate depends on counting single fragments: 0.250 at one, 0.060 or lower from two. Delta's holds from 0.168 to 0.354. Four predictions failed. The clinical group could not be used (7 of 104 donors). Tasks T-0310 and T-0311 closed; T-0312 stays open for the clinical group | neutral |
| Six more clues read against open full texts (1.3, 1.6, 2.5, 8.4, 8.8, 12.6; task T-0086, second batch). No mark moved. Found only in the full text: clue 1.6's length of 100 to 300 nucleotides is 90 to 150 in the Discussion of its source and basalt is one of five glasses; clue 8.4's '60 days' is arithmetic on 60 daily transfers, and the 750-generation result was in two of five populations; clue 8.8's 1995 gap holds, with one of its three sources closed. All fourteen clues of T-0086 are now read against the open full texts of their sources; clue 12.6's `giovannoni2005` and clue 8.8's `lamichhaney2018` are not open. T-0086 closed | neutral |
| `ictv_revisions.py --unplaced-species` lists the fate of every species unplaced in a release (placed, still unplaced, not followed), saved in `analysis/ictv-revisions-q043-results.txt`. Most of Q-043 was already in the script: `--unplaced` printed the counts per release and `--leaving` the 254 movements by species. Predictions were written after the saved aggregate runs were read, so were not blind; three of six failed: the deltaviruses are 'not followed' in 2019 to 2020 (a rename with no table entry), 'not followed' is not dominated by one pair, and unplaced at the family is 19.9 percent in 2021, not under 2 percent. 'Not followed' mixes abolished species with renames without a table entry. Tasks T-0199 and T-0155 closed | neutral |
| First detections of alpha read at the 59 variable sites (`analysis/obelisk_first_detection_sites.py`; predictions committed first, two failed): the 12 single fragments each cover 1 to 13 usable sites (47 of 59 placed; the placement is the agent's and not checked elsewhere), but only 3 carry any alternative allele, none of the 15 first-detection donors is among the 7 carriers of the VCF, and no sequencing batch is held, so sharing a base with a carrier is not carry-over and nothing is shown either way. C3 and C6 of the whole-cohort count rest on single fragments: C3 holds at every threshold of two or more fragments; C6 gives 15 first detections as registered (12 single-fragment), 3 without them, 4 at two or three fragments. T-0309 (share of microbial RNA in a run) cannot be computed from the tables held. Tasks T-0306 and T-0307 closed | neutral |
| Two simulation variants, predictions committed first (synthetic; they model this repository's own assumptions and are not measurements). Persistence: a classifier told the false-break rate keeps its classification up to about 0.02 false breaks per interval when no breaks are missed, and 0.01 when 10 to 30 percent are; missed breaks make it confidently wrong in 31 of 80 cells it was predicted safe in (prediction failed). Fragment inheritance: a classifier told the noise turns the confident wrong answers into unresolved, but makes 66 to 98 percent of all answers unresolved, and no cell reaches the target. README notes say what a measurement would have to show (T-0295, T-0296). Tasks T-0291, T-0292, T-0295 and T-0296 closed | neutral |
| Three Q-050 variants (`simulations/granule-growth-or-sorting/variants.py`; predictions committed first, nine failed; synthetic, a model of this repository's own assumptions). With the two size classes of the source's abstract the window of the earlier blind test empties, so it could not be run as predicted; unconditionally, B and C are wrongly or not resolved in 43.5 percent of cases on means alone. With aggregation matched at 300 objects in every world and absolute carbon fitted, the separation is lost on means alone (41.2 percent bad) and recovered by the spread (8.8). With the starting level known to an error, growth by aggregates of 10 is lost from an error of 0.35 and growth by aggregates of 2 is kept to 0.5. Not done: letting the classifier see object counts, and the abstract's own per-class means, which are not held. Tasks T-0293 and T-0290 closed; T-0289 stays open for what was not done | neutral |
| All 26 abstracts of the dsRNA query behind Q-027's second pass were read through (T-0146): none says that an RNA made by in vitro transcription was copied again; five describe RNA-templated 3' extension, which the repository counts as extension. The hammerhead and biotin papers behind T-0141 are not open at Europe PMC; the task stays open for another route. Task T-0146 closed | neutral |
| Ten more clues found on abstracts were read against open full texts (10.6, 11.4, 2.2, 2.3, 3.7, 4.6, 4.8, 5.3, 5.7, 12.4; task T-0075, second batch). No mark moved. Clue 11.4's 'cannot depart from the built-in steady state' is in the abstract of `vasas2010` and not in `vasas2015`, whose main result is that compartmentalised networks with many autocatalytic cores can evolve: a correction owed (T-0335). Clue 3.7's 'ordinary serum' and 'heritable variation' go beyond its source. T-0075 closed: 25 clues in all, read against the open full texts of their sources, with the sources not open named | neutral |
| **Clue 11.4 is qualified:** it said that networks that inherit composition cannot depart from their built-in steady state; that is the abstract of `vasas2010`, and `vasas2015`, which it also cites, concludes that compartmentalised networks with many autocatalytic cores can evolve. The grade B and power 1 are left, and whether they should move is not decided here. Task T-0335 closed | against |
| Eleven clues found in part were read against the full texts that are open (1.1, 3.1, 3.2, 3.3, 3.4, 4.10, 6.1 to 6.5; task T-0209, first batch). No mark moved. Two sources (`hou2024`, `prusiner1982`) and the body of `menez2018` are not open. Words found beyond their sources, a correction owed (T-0336): clue 3.3's 'intracellular population of small circular RNAs', clue 3.4's 'never leave the cell as a particle', clue 6.1's 'sequencing enzymes' and 'every survey', clue 6.2's unqualified 'unseen before long-read sequencing', and clue 3.2's use of `kelly2013`, a commentary on rarity | neutral |
| **Four clue wordings are struck or narrowed to their sources:** clue 3.4's 'never leave the cell as a particle' (the source says only that they lack a capsid protein), clue 6.1's 'sequencing enzymes ... every survey of the biosphere' (the source speaks of PCR and of L-DNA sequencing being unavailable), clue 6.2's 'unseen before long-read sequencing' (two hedged reasons). Clue 3.3's 'intracellular population of small circular RNAs' is narrowed to the source's 'RNA-only element', and clue 3.2 already gives the primary counts; the use of `kelly2013` in 3.2 and the uncited ocean survey of 3.3 are left. Task T-0336 closed | against |
| Ten more clues found in part were read against the full texts that are open (8.1, 8.2, 8.3, 9.1, 10.7, 11.1, 11.2, 11.7, 12.2, 12.7; task T-0209, second batch). No mark moved. Five of them (8.1, 8.2, 8.3, 9.1, 12.7) have no open source at all. Differences found: clue 10.7's 'morphology alone' (the source names habitat, fabric and composition too), clue 11.1's prions among limited-heredity replicators (not in `szathmary2006`), clue 11.2's 'about one error per genome' (`drake1991` gives 0.0033 for DNA microbes), clue 11.7's 4,409 clusters (4,823 in the body), clue 12.2's 'both polarities' (some obelisks only): corrections owed (T-0337). Task T-0209 closed: 22 clues in the two batches and the earlier ones, read as far as the sources are open | neutral |
| **Five clue wordings are struck or restated from their full texts:** clue 10.7 (not 'morphology alone'), clue 11.1 (prions are not named among the limited-heredity replicators by `szathmary2006`), clue 11.2 ('about one error per genome' is the paper's own compilation, and `drake1991` gives 0.0033 for DNA microbes), clue 11.7 (4,409 species-level clusters, 4,823 at 90 percent in the body), clue 12.2 ('both polarities' holds for some obelisks only). Grades are left. Task T-0337 closed | against |
| Five literature searches recorded with their queries (Europe PMC, abstracts only): the 70,000 years of tuberculosis comes from Comas et al. 2013 and is used as an assumed age in three 2022 papers (T-0149); no proposal for telling three kinds of slowness apart was found, with a weak absence (T-0215); no published copying in trans of an RNA with no prior replicon architecture was found, the nearest being cis, unconfirmed or on existing replicons (T-0252); T-0203 was found stale; T-0034 found the eight clues that discriminate to be six in the claim files, with obelisks, viroid mutation rate and Parakaryon searched. Nothing in the paper changed. Tasks T-0149, T-0215, T-0252, T-0203 and T-0034 closed | neutral |

#### Version 5.201

| Change | Cut |
| --- | --- |
| **Record P2 (ambiviruses) no longer carries the host-unknown flag HU.** Version 5.33 found that the record said no replicative host was demonstrated while the title and abstract of its own source report replication in fungi, marked it `differs` and left it uncorrected because the pass that marks does not correct. This pass corrects it, on the abstract alone: the flag is struck and the signatures are NC and MI. Seven of the sixteen natural records carried HU and now six do. The statement of the record moves from `differs` to `found in part`, since its size of 1.5 to 5 kb and its level are still not in the abstract; the records found in part are 12 and those that differ 0. The full text was not read, so whether replication is shown for every member of the group is not known. Task T-0184 closed | against |
| Record R1 (viroids) stays `not found`: its source is a review of the origin of viroids and holds neither the size nor the level, so a correction needs a source that states them, which has not been found. Left as T-0183 | neutral |

#### Version 5.200

| Change | Cut |
| --- | --- |
| **D-0044: a version is closed on the branch `next` and released by its merge into the main branch, which the author approves; the pipeline sets the tag and nobody pushes one.** A version number now means a change to what a reader is given, so tooling takes none. Withdrawn with it: the rule of version 5.196 that a pushed tag makes a release, under which, in one day, three versions of tooling went out as versions of the paper, a merge changed the paper with no version, and nothing could be looked at before it was public | neutral |
| `README.md` is generated from a template and the records and checked like every other output. It was the one text an outside reader meets first that was written by hand, against this project's own rule, and on 2 December 2026 the counts of a result were typed into it. What it held for someone working here is in `docs/GUIDE.md` | neutral |
| D-0045: a thing owed is a record, the task, with a status, and the list of outstanding work is generated from the tasks. The list written by hand until now is kept whole; its 316 marked and unstruck items were made tasks word for word by a script that counts that none is lost, **all of them open and none of them checked**, so the count of open tasks is not yet the count of work owed. One part of what Q-030 named as the weakest part of this repository has a kind; the rest is still prose | neutral |
| The line under the title named a handle, `@KeaneV`, from version 3.0, and from version 5.197 stood above a line naming the author otherwise; on the author's word it now carries the author's name, Paweł Potępa. Four releases went out with the handle | neutral |

#### Version 5.199

| Change | Cut |
| --- | --- |
| **The whole-cohort count of two named elements, entered into the paper by the merge `3b87378` of 2 December 2026 without a version or a row, so that the release of version 5.198 does not hold it:** 762 runs of 104 donors, every count replayed by a second implementation. Of the six registered predictions three failed: alpha in 23 donors where 7 to 12 were expected, delta in 57 runs where at most 10 were, and a first detection after an empty run in 15 and 21 donors where at most 3 and 2 were. The project's expectation of how often these elements are first seen was wrong by a factor of five to ten | against |
| **A first detection in that count cannot be a formation, by the design: the assay matches two named elements, and a positive run holds a relative of something known.** Said in Q-001 before the follow-up was run and now in Section 4.2. The three readings of a first detection carried through the reassessment were two | against |
| With the time at risk counted, first detections are 0.250 per donor-year for alpha and 0.354 for delta; **for alpha twelve of fifteen rest on a single fragment and a donor so detected is no more often positive afterwards than anyone else**, so the failed prediction for alpha rests on single fragments, and requiring two leaves 4. Delta's first detections mark the donor, and delta is missing from two thirds of the later runs of its own carriers, so an empty run before a first detection is weak evidence of absence. Neither is a rate of appearance of a lineage | against |
| Of eleven verdicts on six predictions written before that follow-up, four failed: I expected the two elements to behave alike, carriers to stay positive, depth to explain delta, and the two elements' first detections to share donors | neutral |

#### Version 5.198

| Change | Cut |
| --- | --- |
| **Each release now carries a popular summary written by a language model and read by nobody before it is public** (`tldr.pdf`, five pages at most; the author's decision). The agent is given the generated brief and the two abstracts and nothing else; a script releases its text only if every number in it stands in that material, three sentences on the state of the evidence stand in it word for word, a list of overselling words is absent and the print fits. The page says above its first line who wrote it and that the paper is the text that binds. **This is the kind of text the project has been burnt by three times, and what the script cannot check is whether its sentences are true**: the first one read here added a clause that is not in its material | neutral |
| Three runs of the workflow by hand before it was seen to work: the instructions sent on the command line reached the agent cut short and its text failed every check; the runner installed an older command of nearly the same name, which answered with its help; the third wrote a summary of four pages that passed. In the first two the summary was left out and the rest was made, as meant | neutral |

#### Version 5.197

| Change | Cut |
| --- | --- |
| The author is named: Paweł Potępa, independent researcher, on the front page and in the declarations, where until now both said the names were to be supplied. Version 5.196 was released with that line | neutral |
| Figure 9: how often the growth-or-sorting model cannot tell sorting from growth, under five conditions and two growth rules, drawn by the figure script from two saved runs and set in question Q-050. It adds no result; its top row is the case withdrawn in version 5.194 | neutral |
| Decided by the author: a release is public at once and its pages are looked at afterwards | neutral |

#### Version 5.196

| Change | Cut |
| --- | --- |
| **A version tag now makes a release.** A workflow validates, runs the test suites, builds, prints and publishes; `tools/release.py` gathers the whole paper, the reading edition, the lead article, the brief, the evidence gaps, the open questions and the list of inputs, writes the notes from the rows of this history and lists every file with its SHA-256. A failed check, a failed test or a table that would be cut off stops it. Decided by the author: one large paper for now | neutral |
| The row of version 5.195 says three branches with nothing of their own were deleted. They were restored the same day at the same commits: `AGENTS.md` keeps each research branch after integration, the README says each remains, and three links led to them. The deletion had not been checked against either | against |
| Two attempts of the workflow failed before one passed, and both are kept in the history of the repository: the browser of a Linux runner aborted in its sandbox, and with that runner's fonts one table of the register was two pixels wider than the paper, which the print tool refused | neutral |

#### Version 5.195

| Change | Cut |
| --- | --- |
| **The main line had been without corrections made on a branch on 1 December 2026.** `research/sampling-phase-and-object-records`, based on version 5.61, is merged. Clue 11.6 gives its source's own figure, a mean generation time rising from months to tens of years over 0 to 7 m, where it said tens to hundreds of years; Section 25 no longer reads three half-lives as a measured coupling, because dilution changes the chemical matrix as well as microbial abundance. Of 81 clues the statement is now found for 48 and found in part for 30 | against |
| **Q-026 was answered in version 5.156 without the branch's correction, and its third reason is too strong.** The ceiling on detection it tabulates is for a product made at one moment; averaged over release times it is 0.049 at weekly sampling where the table gives 1.44e-09. Said beside the table and left as a correction owed | against |
| The branches are one line: `integration/unify-research` (versions 5.188 and 5.189) and the cryoconite simulations (5.190 to 5.194) were merged first, three branches with nothing of their own were deleted, and the well analysis of Q-005, the marine-gel analyses and the `sampling-cadence` model came in with this merge | neutral |

#### Version 5.194

| Change | Cut |
| --- | --- |
| **The observation that pointed to sorting, made in version 5.192 and repeated in 5.193, is withdrawn.** It compared the paper's smallest fraction with the whole of its sample, and the model's smallest fraction with the model's starting population. Against the whole of the final material the smallest fraction is below 1 in sorting (0.59) and under both growth rules (0.70 and 0.87): a whole lies between its fractions, and the published figure follows from the published ratio. Found when the author asked what might be wrong with the simulation | against |
| The blind tests that assumed the starting carbon level known describe a case that does not occur: a sample of a population that has grown does not give its starting level. Their counts stand as counts | against |
| Three properties of the model recorded and not corrected: the sorting world aggregates far less in the same time (about 715 objects against 290), the smallest fraction holds a few dozen objects, and the growth world's absolute carbon levels are two to three times the published ones where its ratio fits | neutral |
| The noisy-continuity table of the persistence model agrees with the closed formula 1 - (1 - p)^(n - 1) on 6000 cases; its figures from 300 cases carry about two points of sampling error (8.3 percent printed at 7 samples, 5.5 on 6000), and the model adds nothing to the formula | neutral |

#### Version 5.193

| Change | Cut |
| --- | --- |
| **The separation of sorting from growth is weaker than 5.192 left it.** With growth only in granules of ten or more particles and the starting carbon level unknown, means alone leave 60.0 percent (absolute) and 66.2 percent (relative) of the cases wrong or unresolved, against 22.5 and 42.5 when growth was in every aggregate and 1.2 when the level was known; the spread of carbon between single small particles brings them to 46.2 and 28.8. For this question the published kind of measurement is not enough on its own | against |
| **Two further expectations of the assistant's failed.** That the growth variant would raise world C's mean ratio to the centre of the window (it fell, from 2.79 to 2.44), and that the spread would not help the relative form by more than half (it took it from 66.2 to 28.8). Of the 18 expectations written for the comparison and its variants, seven failed in whole or part | against |
| **A classifier told the measurement noise was worse at the lower noise.** For fragment inheritance, at measurement noise equal to the spread between parents, its wrong answers were 29.2 and 24.0 percent against 24.7 and 17.0 for the first classifier; at twice that noise it halved them (26.8 and 27.7 against 57.0 and 54.2) by being silent in 42 and 33 percent of the cases. Removing the bias traded it for variance | against |
| The one observation that survives both growth rules, the smallest fraction standing below the whole in sorting and at or above it in growth, is kept as weak: two of five sites from the paper's text, and the model's own rules. The tables of the Supporting Information that would give all five sites are not held | neutral |
| The two variants were written by the assistant to expectations committed first; the READMEs of three models hold eight output blocks, each compared with a fresh run by script, eight of eight | neutral |

#### Version 5.192

| Change | Cut |
| --- | --- |
| **E3 of Q-050, recorded as failed in version 5.190, is not stable.** It failed in a model in which every world starts from one known carbon level. With the level unknown to the classifier, means alone leave 22.5 percent of the cases wrong or unresolved in absolute form and 42.5 percent in relative form, which is more than the third that was expected; the spread of carbon between single small particles brings the latter to 12.5. The verdict of 5.190 is kept as it was written | against |
| **Two readings of the assistant's own were wrong.** The reading of 5.190 that growth leaves the smallest fraction as it was (a prediction of 1.0, found 1.23: it holds aggregates of two or three particles); and the prediction that world C reaches a mean ratio of 3.3 (2.79, still rising). H3 failed strongly (0 of 80 wrong, against more than 20 percent), because of the known starting level. Four of eight expectations of Q-050 failed, in whole or part | against |
| **The noise-aware classifier did not help.** For fragment inheritance, with measurement noise twice the spread between parents, the confidently wrong answers fell from 57 to 43 percent at 40 granules and from 54 to 51 at 80, where 25 or less was expected; at the lower noise it lost 18.5 points of correct answers where under 10 was expected. Noise lowers the ICC toward zero, a bias that a standard error does not see | against |
| Noisy continuity for persistence: the three expectations held. An unbroken watch is robust to missed breaks if dense, and the denser it is the more false breaks it meets: at 0.02 per interval the wrong answers rise from 2.0 percent at 3 samples to 22.3 at 31, and at 0.1 no design reaches the target | neutral |
| A weak observation, flagged as post hoc: at the two sites whose totals the paper's text gives, the whole holds about 1.3 and 1.55 percent carbon and the smallest fraction at most 1.19, the side of sorting in this model. Two of five sites; it is a reason to run a variant of the growth rule, not a finding | neutral |
| The extensions were written by smaller agents to specifications and expectations that were committed first; each README output block was compared with a fresh run by a script, six of six matching | neutral |

#### Version 5.191

| Change | Cut |
| --- | --- |
| **Version 5.190's "not found in their source" was a matter of access, and is corrected.** The author supplied the full text of Uetake and colleagues (2016). The carbon ranges brought from the outside conversation are in it, word for word: 0.81–1.19 percent in granules of 30–100 µm and 2.10–4.54 percent in those of 250–1000 µm, ranges over five sites of the average total carbon, with the per-site values in a supplementary table not held. Its entry is raised to full text, with what was read of it; Q-050 and the working list are corrected, the old wording struck. The 5.190 row is kept as it was written | against |

#### Version 5.190

Made on the branch `research/cryoconite-simulations`, from `master` at version 5.187; versions 5.188 and 5.189 are on `integration/unify-research` and are not in it.

| Change | Cut |
| --- | --- |
| **E3 of Q-050 failed.** It was expected, in writing before any run, that sorting of carbon-rich particles and growth of carbon in aggregates could not be told apart from the means of size fractions; in the simulation 41 of 46 such cases were told apart. The expectation was the assistant's, and the question it bears on is a new one, so the result moves no claim of the paper | against |
| **Numbers brought from an outside conversation are not found in their source.** The per-fraction carbon ranges for Qaanaaq (0.81–1.19 and 2.10–4.54 percent, for 30–100 and 250–1000 µm) were not seen in what was read: the full text answered 403, and the abstract gives other classes, 30–249 and over 250 µm, and no percentages. The model keeps a synthetic target | against |
| **Three defects of the assistant's own specifications, found at review, two of them after a first run had been seen**: the blind test drew its true world from the stream that draws the model's first parameter (found before any model ran); production was added to every object alike, and merging was normalised by the largest weight, so that neither growth nor sorting could enrich large granules; the persistence model had no rule by which an unbroken watch could answer that an object persisted. Each is struck and corrected in its `SPEC.md`, and both runs are kept | against |
| A new thread, cryoconite, opened from the author's conversation with another assistant, with what it leaves written down first (the cohort count of Q-001 is not finished and not abandoned). Q-050 asks whether large cryoconite granules are richer in carbon by growth or by sorting. The map of simulations from that conversation is judged in the working list: three to do, two conditional, five not done with the reason | neutral |
| Five sources on cryoconite with their reading levels: two of Uetake and colleagues at abstract, the preprint of the second and the papers of Takeuchi and colleagues (Ürümqi) and of Irvine-Fynn and colleagues (Svalbard) in full. The Ürümqi paper prints 25 percent for 147 of 547; its age of 3.5 years rests on its own stated assumption of one layer a year; the Svalbard paper tracks the movement of granules and not their breakage, and states no deposit of its frames | neutral |
| A shared simulation core, `simulations/lib`, standard library only, each of its nine test cases seen to fail on a broken copy; three models, `granule-growth-or-sorting`, `fragment-inheritance` and `persistence-through-exchange`, specified with dated expectations before any code, written by smaller agents to the specifications, reviewed, and each README checked line by line against an actual run. Fragment inheritance: no design reaches the target once measurement noise equals the spread between parents, and noisy measurements give confident wrong answers. Persistence: function alone never decides; an unbroken watch, or labels sampled faster than turnover, do | neutral |
| The paths check no longer walks `external/`, which git ignores and which now holds a worktree of another branch; `test_check.py` 92 of 92. This change went into the commit of the results, because the commit gate refused it alone while the build was stale | neutral |

#### Version 5.189

| Change | Cut |
| --- | --- |
| The author moves active Q-001 work to ignored `external/cohort-work` and native Windows SRA Toolkit 3.4.1. All 250 verified runs survive the move. Download verification and count rules are unchanged | neutral |
| The whole-cohort counter requires one complete kept set per run against the pinned archive inventory and verified receipts. A complete SRA export replaces, rather than adds to, ENA files. The original C6 uses run order, with a separate same-date sensitivity check. No full-cohort result yet | neutral |

#### Version 5.188

| Change | Cut |
| --- | --- |
| D-0043 records the author's selection of *Steps towards life* as the lead article. The research programme stays separate. A blind sixteen-case worksheet and separate author key are prepared but not sent. The source audit identifies the missing same-object and offspring measurements for the natural microgel case | neutral |
| The speed of the cohort read through the cloud copy is corrected in the working list: the first five minutes at ten runs at a time had looked like one run a minute, and over the next 38 minutes it was about three a minute, 155 of 762 runs done by 13:55 with no failure line. It should take about three hours more. Nothing counted, no kept read opened | neutral |

#### Version 5.187

| Change | Cut |
| --- | --- |
| The stage is closed for now, on the author's instruction. The working list gets a section at its head with what is running (the read of the whole cohort, with its state, how to measure its speed without breaking the design, how to resume and stop it and what to do when it ends), what was left half done, what only the author can do, and what was learnt. The guide's row for the fetch script lists its new options. The speed of the cloud road at ten runs at a time was seen to be about one run a minute against 2.6 at six, and the working list says that no time can yet be promised | neutral |

#### Version 5.186

| Change | Cut |
| --- | --- |
| **The cohort is read by another road, about forty times faster.** The archive's own files came at 0.2 MB a second a connection, three to eight days for 458 GB. The SRA's copy on public cloud storage comes at 9 MB a second on one, and each run is taken through the SRA toolkit, built in the user's folder of the Linux environment, with the file's own checksums, the spots against the archive's count and the records against the spots all required. On a run that the archive's road had finished, the kept sequences of the two roads were identical; only the equality was printed. The script gains `--source sra`, the toolkit has an installer and a flag in `init.py`, and the self-test has eighteen cases. The first of the first forty runs without a normalized file in the public bucket was found by the run itself, and the route now asks the SRA's location service for each run's free file, size and MD5 and falls back to the lite file. No kept read was opened and nothing was counted | neutral |

#### Version 5.185

| Change | Cut |
| --- | --- |
| **The cohort fetch failed at eight files at a time and is repaired.** The archive closed connections early without an error and then refused with 403; most files failed after four tries, and the process was stopped at once. The fetch now resumes with a range request tied to the file's ETag, tests the MD5 of the whole and discards a file that fails it, waits five minutes at a refusal, and runs three files at a time. Its self-test gained three cases on a local server that cuts a file short, serves ranges and refuses once, and the script's has fifteen. No kept read was opened and nothing was counted | neutral |

#### Version 5.184

| Change | Cut |
| --- | --- |
| **The first fetch of a clone is one command.** `init.py` checks the machine, installs the commit gate, fetches the inputs that are not committed into `external/`, each checked against its size and checksum, and validates; it can build the aligner and fetch the large inputs on request. The inputs are listed once, with address, size, checksum, licence and the command that reads each, in `tools/inputs.tsv`. Run for real, it fetched three inputs, each matching its checksum, and the twelve ICTV lists, each matching theirs. Its self-test of ten constructed cases includes a wrong checksum, a changed file, a member with two dots in its name and a command that does not start with the analysis directory, each refused. Seven inputs are listed and the rest are in the working list | neutral |

#### Version 5.183

| Change | Cut |
| --- | --- |
| The working list gets a block at its head that says where things stand and what remains, on the author's instruction to close the stage: the cohort fetch that is running with how to resume and finish it, the pair of clue 12.2 with the aligner built, the deposit materials prepared and not sent, what only the author can do, and what can still be worked from here. The fetch script gains a count of files at a time and a one-word name for the whole cohort, so that one command resumes it | neutral |

#### Version 5.182

| Change | Cut |
| --- | --- |
| The fetch of the whole cohort is restarted with the archive's file report asked for once for the whole project and not for each run, after its first start spent half an hour listing at 16 seconds a request. The listing gives 1,492 files of 762 runs, 458.27 GB. Nothing had been fetched before the restart; the design of version 5.180 stands and no kept read has been opened | neutral |

#### Version 5.181

| Change | Cut |
| --- | --- |
| The materials for a deposit and for the registration of the analysis of Q-001 are prepared on the author's word, by a tool that sends nothing: the metadata, the archive of the latest tag with its checksum, a registration text generated from the record with the tag and date of each section written before a count, and a leak check of the archive. The tool tells a heading that says *written before* from one that says *fixed beforehand*, which a first version did not, and it refused an output folder inside the repository in its own test | neutral |

#### Version 5.180

| Change | Cut |
| --- | --- |
| The count of both obelisk elements over the whole cohort is designed, with its program and six expectations, before any kept read has been opened and while the fetch runs. The survey's own table gives a check that the predictions rest on: 28 of the 43 runs of its seven donors are above nought | neutral |

#### Version 5.179

| Change | Cut |
| --- | --- |
| **On the author's word the decision of version 5.131.1 not to read the whole cohort is reversed,** and the 762 runs are to be fetched, filtered and deleted, a few at a time, for both elements at once. The script gains a mode for it; its self-test passed. Which count is made of what is kept is fixed in a section of its own before any kept file is opened | neutral |
| A covariance-model aligner, Infernal 1.1.5, is built in the user's own folder of the Linux environment, which removes one of the two things the step for the pair of clue 12.2 waited on. Nothing has been run with it | neutral |

#### Version 5.178

| Change | Cut |
| --- | --- |
| The entry for the ICTV's species list and proposals, which the working list called the one still without a reading level, is an umbrella with no document of its own; the parts are entries with their own levels. It is left without one on purpose and the entry says so. Nothing is counted differently | neutral |

#### Version 5.177

| Change | Cut |
| --- | --- |
| Four items of the working list that still asked the author which paper a clue means are struck and dated: for two of them the bibliography settled the question in versions 5.74 and 5.93, for one five of six entries were settled and one stays, and for one the entry records that the held locator disagrees and what the identity now rests on. The record and the report of it had parted | neutral |

#### Version 5.176

| Change | Cut |
| --- | --- |
| **A figure of the paper is corrected where it stood.** Section 15.3 said that an obelisk lies above the demonstrated range of convergence by a factor of thirty. With the ligase of 93 nucleotides that an abstract gives from random sequence, it is about eleven. The thirty rested on a hammerhead core of a few tens of nucleotides, which was this paper's own round figure and not a measured length. The sentence is struck and dated; the conclusion drawn from it, that convergence does not explain an obelisk's lack of relatives, still follows at a factor of eleven, as it did at thirty | against |
| Section 15.2's table of sources notes the ligase at its row for motifs of tens of nucleotides. Section 16.5 says only *tens of nucleotides* and is left as it is | neutral |

#### Version 5.175

| Change | Cut |
| --- | --- |
| **The longest structure recovered from random sequence that an abstract gives is 93 nucleotides, a ligase's minimal catalytic domain** (Q-042, a second search). It raises the lower end of the unmeasured interval above the hammerhead core and the 14 pairs of the first search; it does not say that two selections recovered it, or what the pool was. The abstract itself concludes that such a large structure from a very limited sampling implies many distinct structures of equivalent complexity, which is the reading of the arithmetic of version 5.128, that how many positions must be right decides | against |
| Section 15.2 still says only that a hammerhead core of a few tens of nucleotides is recoverable; the consequence of the 93 is entered in the working list and not applied here | neutral |

#### Version 5.174

| Change | Cut |
| --- | --- |
| **Over the survey's 11,377 circular RNAs the count of groups changes by a tenth or less at each step from 0.80 to 0.97, and 394 of 475 of the authors' clusters stand apart** (Q-013, second step). By the rule fixed beforehand the boundaries are in the data, and the first sweep, over the named viroids of one database, said they were in the threshold. Three of the four expectations failed; the check that the estimate agrees with the authors' 90 percent clusters held | neutral |
| Across the whole range the count still moves by a third, 4,374 to 5,799, where the first sweep's moved about tenfold, so the survey's cluster count is not mainly a product of the threshold and not independent of it; the clusters are made at 90 percent by the authors, so a gap says the data break near it and not that the clusters are species. Whether the two sets differ in their biology or only in how they were collected is not shown | neutral |

#### Version 5.173

| Change | Cut |
| --- | --- |
| The same sweep of the boundaries between viroid-like RNAs is designed over the 11,378 circular RNAs of the survey that the paper's own counts of clusters come from, with four expectations and a check on the estimate, and its program is committed before it has read the table. The data are public under a licence that allows it; the table was opened for its header and counts of sources only | neutral |

#### Version 5.172

| Change | Cut |
| --- | --- |
| **No test of the three steps for origination in the deep crust has been reported in the abstracts of a pass of 31 records** (Q-014, proposed to open). No abstract gives a depth gradient of unplaceable sequence; the two that bear on flow paths point opposite ways; the one bacterium that bears on isolation age is explained by its authors either by dispersal of spores or by slow evolution over hundreds of millions of years, and neither reading gives the question the clock it wanted | neutral |
| The abstracts that report cells by depth find them stable or depth independent in basaltic and granitic crust, which is against a simple gradient of cells; the question's gradient is of unplaceable sequence, which they do not report | neutral |

#### Version 5.171

| Change | Cut |
| --- | --- |
| **No record that follows a single object keeping an activity while its material is replaced was found, by two passes** (Q-032, proposed to open). One is a pass of 30 November 2026 already in the repository, in `analysis/archive/mineral-function/`, which this question had not recorded and which now is; the other is six narrow queries of this version, three of which returned nothing. The cobalt precedent is an electrode film read as a population, with the tracer possibly returning from the film's own dissolved inventory, and not one tracked object | neutral |
| The question's own second-hand statement of the cobalt result is found at the level of an abstract as *self-healing*, repaired by phosphate; the words about cobalt returning are the archive's report and were not repeated here | neutral |

#### Version 5.170

| Change | Cut |
| --- | --- |
| The last step of the nested-or-flat question is done: the survey of viroid-like circular RNAs that the question started from builds clusters by identity and no tree of the circular RNAs, and does not test whether likeness inside a cluster is nested. Its one tree is of the protein of the delta antigen. It raises convergence for the resemblance of delta-like ribozymes to three known ones, among them a family found nested in version 5.165, and does not test it. The last of the question's original steps is done; the step for the pair of clue 12.2, entered in version 5.166, stays open, waiting on an aligner | neutral |
| The survey's reading level is raised from an abstract to a full text searched and not read through, which the entry says. The clue that quotes it has its source note extended: the 90 percent identity and the absence of a tree are found, the 89 percent as two numbers; its statement stays *found in part* | neutral |

#### Version 5.169

| Change | Cut |
| --- | --- |
| **The obelisks that carry the variant hammerhead are public and are now held:** 198 of 7,202 in the table the source of clue 12.2 deposits, in 25 clusters at 80 percent identity, free to use with attribution. The full text of the source says that the hammerheads are of type III by the Rfam model, that they differ from it so that its authors built a model of their own, and that only some obelisks hold a bidirectional pair; clue 12.2's statement stays *found in part*. The pair still cannot be aligned here: the aligner is missing, and the table does not give the position of the hammerhead | neutral |

#### Version 5.168

| Change | Cut |
| --- | --- |
| The step for the pair of clue 12.2 is checked and cannot be done on this machine as it stands: no aligner of a structured RNA is installed, and no obelisk hammerhead sequence or alignment is held. Recorded with what would complete it, a read of the source's supplementary material or an aligner installed by the author. Nothing measured | neutral |

#### Version 5.167

| Change | Cut |
| --- | --- |
| Whether the line on few possible forms ends for the families found nested is decided: it does not. The ender, read as the thread words it, is met for eight families, and not shown for the objects the clues rest on: of four hammerhead families one is nested, one is not told and two have too few sequences, and the HDV ribozyme has too few at the level read. The thread stays open and its status is not changed; what would end it for the two objects is named | neutral |

#### Version 5.166

| Change | Cut |
| --- | --- |
| The test of version 5.165 is not a test of the pair that clue 12.2 is about. The seed of the type III hammerhead family holds 85 members, of which 82 have accessions of the 1980s to early 2000s, before obelisks were reported, and three are of unread origin; so by the accessions it holds no obelisk. The clue's ender is neither met nor tested, and a step is added for the two kinds of hammerhead aligned together. The accessions' dates are known from their form and not from a record read | neutral |

#### Version 5.165

| Change | Cut |
| --- | --- |
| **Likeness inside a group joined by form is nested, for eight of ten self-cleaving ribozyme families that can be read** (Q-038 answered). The second method, committed before it read any family, calls all twelve RNAs that cells inherit nested, where the first called three of eight, and calls none of the ten families flat. This runs against the reading of Line 12 and conjecture W7, that a shared form without shared sequence is a sign of separate arrival, and is entered in Section 15.3 | against |
| The result is thin where it is asked to be strong. Nested is not one origin, and an Rfam family is gathered by likeness. The nesting thins with distance: at 70 percent 2 of 6 families against 8 of 11 controls, and the weakest of the eight has half the effect of the median control. The hammerhead family of clue 12.7 is not told at the level read; the prediction that it would be called nested failed | for |
| The consequence for clues 12.1, 12.2 and 12.7 is stated and applied to none. Clue 12.2 needs one more step, whether the type III family holds the sequences of both obelisks and viroids, which has not been looked at | neutral |

#### Version 5.164

| Change | Cut |
| --- | --- |
| **A second method for whether likeness inside a group joined by form is nested or flat is designed, and its program committed, before it has read any family** (Q-038). The statistic is the rank, by one half of a molecule, of each sequence's nearest neighbour by the other half; it was chosen on constructed alignments, where it keeps nearly the sight of the best of three and is the hardest to fool by composition. Twelve controls, sixteen groups, a rule, four predictions | neutral |
| The gate is changed and the change is said: how far the method sees now gates flat verdicts only, and a nested verdict rests on the null. That lets be read the outcome that withdraws this paper's reading of three clues; it can make nothing flat. A leak is measured and stated: independent sequences of two extreme compositions are called nested 4 times in 70 | against |
| **A fault of the first design is found.** Four of the twenty families it took as groups joined by form are RNase P and RNase MRP, which Rfam types as ribozymes and which every cell inherits. They are known descents. Counted so, the first method saw three of eight known descents, not two of four, and three of ten groups crossed its threshold, not four of fourteen. The record of version 5.96 is annotated where it stands | neutral |

#### Version 5.163

| Change | Cut |
| --- | --- |
| **A correction owed since version 5.96 is made.** Section 15.3 said that the line on few possible forms removes the need to explain why obelisks and viroids share a motif without sharing ancestry. That they do not share ancestry was never shown; what is known is that they share no detectable sequence. This project's own test of version 5.96 found that two of four RNAs inherited with every cell could not be told from independent arrivals once close relatives were set aside, so a shared form without shared sequence is also what known descent looks like at a distance. The sentence is struck where it stood | against |
| The conjecture that each origin converges on the same folds no longer says it is strengthened by that line: four of the five clues it rests on were regraded to 0 in versions 5.143 and 5.146, and its own test has been run by nobody at the length of a viroid. The working list had carried both corrections as owed for sixty-seven versions | against |

#### Version 5.162

| Change | Cut |
| --- | --- |
| The two conjectures about the root, and the programme's step 6, are brought to what the census of version 5.161 shows. That the common ancestor had neighbours of separate origin stands as it did: not excluded, and not supported over one ancestor with later loss. That there was never a single ancestor is not tested by the census at all; its own test, a model of the root as a community, has not been run. Section 18 now says that the step's hit is weaker than it sounds | against |

#### Version 5.161

| Change | Cut |
| --- | --- |
| **More core systems than replication exist in two unrelated versions** (Q-048 answered; step 6 of the programme has its count). Of thirteen systems fixed beforehand, four are said by a source to be doubled: the copying of DNA, the correction of mismatches, the packaging of the chromosome and the membrane lipids. The programme's hit is met, and the forecast of 1 December came out yes. Every word is an abstract's | for |
| The hit thins as it is looked at. Of the three beyond replication, one divides bacteria from archaea, which is the division the conjecture of separate neighbours needs, and its own source puts both versions in the common ancestor. Every abstract that gives a reason for a doubling gives one inside a single descent: invention twice by descendants, an ancestor with several versions and later loss, or an enzyme recruited from another task. None proposes a second beginning | against |
| Nothing found reports a gene entering the tree from outside it near the root, or a method that could show one; the other half of that conjecture's test has no method behind it, as far as this pass found | against |
| Two rows are left unclassified because no abstract uses the word the rule asks for, where memory expected them doubled; ten of twenty-five sources came from a fetch added after the first had been read. Both are said in the record | neutral |

#### Version 5.160

| Change | Cut |
| --- | --- |
| The census of core systems that exist in two unrelated versions (Q-048, step 6 of the programme) is designed before any source is fetched: thirteen systems with the part of each that is compared, four words for a row, a rule that counts a row only on a source's own words, fifteen queries, and a prediction row by row from memory. What a hit would not mean is written beforehand: two unrelated versions are what two origins give and also what one origin gives with a later replacement | neutral |

#### Version 5.159

| Change | Cut |
| --- | --- |
| **The joining of two lineages into one unit has been watched from its start, once** (Q-034, the literature pass). Version 5.148 said of the two organelle cases that nobody watched, and asked whether any series crosses the taking-in. One does: bacteria that infected a laboratory strain of an amoeba in 1966 were needed by it within five years, and when the infection was repeated by experiment the host came to depend on them in fewer than 200 generations. All of it is from abstracts of papers of 1967 to 2004, none of them open | neutral |
| No single series holds every part of the test. The amoeba series lacks the partner as it lived before. A series of 2025, read in its open full text, holds both partners beforehand and twenty rounds of passage, but is kept together by a sorter in every round and reaches no dependence. By the rule of one experiment and not two the parts are not added. Both are mergers of lineages that existed and say nothing about a beginning | neutral |
| The question's last step is the full texts of two sources that an automated client cannot reach; it is marked as needing access and no longer data | neutral |

#### Version 5.158

| Change | Cut |
| --- | --- |
| **No loss rate for free nucleic acid in sediment was found** (Q-033, the literature pass). Five queries fixed beforehand, and four of them sent again ordered by citations after the first run returned mostly the newest and unrelated records, gave 114 records; seven abstracts hold a rate. In water free DNA and RNA are lost in hours to days by five sources, which agrees with the half-lives already held. In soil the half-life is 4 to 14 days, and on a sheltered surface 276 days. The one study that sampled sediment says decay there followed no single rate | neutral |
| So a line of unmaintained units could wait at most days to months between copyings in soil, and years only on a sheltered surface and only if each unit leaves a thousand. Nothing found allows a wait of years in water or in soil | against |

#### Version 5.157

| Change | Cut |
| --- | --- |
| **The genome of the tobacco cultivar in which the satellite RNA appeared is in no public archive** (Q-046). Two archives were asked for every assembly of the species and their answers are kept: eight records of four named cultivars, none of them Ky 14. One assembly that the earlier screen had not named was fetched and screened by the same script at the same thresholds: 4.17 billion nucleotides, no candidate precursor, as in the other four. The step that asks for the cultivar itself cannot be done from data and is marked as needing a laboratory | neutral |

#### Version 5.156.1

| Change | Cut |
| --- | --- |
| Version 5.156 said in three places that the three half-lives it computes from are held from an audit and not from their sources. They were found in the full text of their source in version 5.35, which the list of the manuscript's numbers records. A step of Q-033 asking for exactly that had stood unticked since, and the thread on scale said the same as late as version 5.135; all are corrected where they stood. The half-lives are of ribosomes at 22 °C in the light; the source's table gives longer ones, 8.66 to 62.07 hours, at 10 °C in the dark, which nothing here uses | neutral |

#### Version 5.156

| Change | Cut |
| --- | --- |
| **No bound on the rate at which replication begins can be stated from any search, published or proposed** (Q-026, answered). The exposure of each published search held is too small by a factor of 5.5 to 219 even at perfect detection; none looked for the event; and for a product that is not maintained the loss rate takes detection to nothing within days. The paper's own proposed searches are no better placed: the one that is specified can bound only rates above a million events per litre-year, and step 10 of the programme has no volume or duration to compute from and, opened once after years, could detect nothing unmaintained | against |
| **How rarely a thing can copy itself and still persist** (Q-033, a step open since version 5.23): at the three loss rates held, all of RNA in water, a line of unmaintained units cannot wait longer than 5.7 hours between copyings if each leaves two, nor longer than about 13 days if each leaves a thousand. A thing said to copy itself once in years is either maintained or somewhere whose loss rate nobody has measured | against |
| ~~Both rest on three half-lives held from an audit and on figures for five searches as the script records them~~ **Corrected in version 5.156.1:** the half-lives were found in the full text of their source in version 5.35; the figures for the five searches are as the script records them | neutral |

#### Version 5.155

| Change | Cut |
| --- | --- |
| **The pattern found for viruses does not repeat for bacteria** (Q-037, now answered). When the taxonomy of bacteria was rebuilt from genomes, 117 groups were divided and 114 joined over four ranks, by the count designed in version 5.154; at the phylum and the class more were joined than divided. For viruses this question had counted 49 divisions against 17 unions. A catalogue revised apart is what happened to the catalogue of viruses in ten years and is not what revision by sequence does as such | against |
| The prediction gave 0.75 to the taxonomy by genome dividing more than it joins; the outcome is the one it gave 0.20 | neutral |
| Found after the result and printed apart: the floor fixed beforehand cannot see a group joined from many small ones, and the one union the source paper names is such a case. A second rule that can see it gives 111 against 78 and the same reading. Counted by the parts and not by the groups, division is the larger at the two lower ranks and union at the two higher | neutral |

#### Version 5.154

| Change | Cut |
| --- | --- |
| **Design and prediction for a count not yet made** (Q-037, its last step): when the taxonomy of bacteria was rebuilt from genomes, how many groups were divided and how many joined. The paper that made the comparison reports that there were both and counts neither; its database publishes a file from which they can be counted. The definitions are those used for viruses, with a floor so that one misfiled genome does not count, and a reading rule, all written before the file was fetched. The prediction: 0.75 that it divides more than it joins, 0.20 neither, 0.05 that it joins more | neutral |

#### Version 5.153

| Change | Cut |
| --- | --- |
| **Where an age was measured from dated material, it moved down as often as up** (Q-044, run by the rule committed in version 5.152). Seven abstracts give both a measured age and the earlier age it replaces: the measured age is the younger in three, the older in three, and the two agree in one. The tuberculosis bacteria of clue 10.3, whose age fell more than tenfold, are the largest fall and not the pattern. Section 13.2 keeps that most ages in circulation were never measured and no longer suggests that they would fall if they were; conjecture W6 says the same | against |
| The forecast of 1 December gave this outcome 0.10, the least of its three branches | neutral |
| The pass is of abstracts. Agreement is under-counted, because an abstract names what it revises; two of the seven rows are of one virus and point opposite ways; the publications behind the assumed ages were not sought and no calibration chain was followed, so the question stays open | neutral |

#### Version 5.152

| Change | Cut |
| --- | --- |
| **Design of a literature pass, committed before any query is run** (Q-044): lineages of microbes and viruses with an age measured from dated material and an assumed age set against it in the same abstract. Five queries, a rule for what enters, and a rule for reading the result against the forecast of 1 December, with a number put on *systematic*: three quarters. The assumed age is taken from the abstract that gives the measured one or not at all. The party that wrote the design expects a mixed result and says so | neutral |

#### Version 5.151.1

| Change | Cut |
| --- | --- |
| The paper behind the sharpest case of Section 4.3, a plasmid fragment that replicates once a gene of its host is mutated, was held as a search extract. Its abstract was fetched and read and says what the section says: such mutations "enable autonomous replication of a 310-bp pSC101 DNA fragment". Its full text is free to a browser and was refused to an automated client by six routes, which are recorded in Q-029 | neutral |

#### Version 5.151

| Change | Cut |
| --- | --- |
| **A rate at which new genes arise from sequence that was not a gene has been measured, in three lineages** (Q-035, answered from abstracts): 51.5 per million years in rice and its relatives, about 12 in mouse after a recount that removed more than half of earlier claims, and in fruit flies five to 11 new genes per million years by every route, about one in eight of them from non-coding sequence. Each is a count of genes that arose and were kept, over a time taken from a tree; one abstract calls such estimates contentious. It reaches the second meaning of *new* and is no beginning. It is named under the table of Section 4 and not counted with the three rates there, which are rates of appearance | neutral |

#### Version 5.150

| Change | Cut |
| --- | --- |
| **The surveys that found every variant genetic code to derive from the standard one could not have found one that does not** (Q-041, answered from the full texts of the two methods). Both read a code by first translating the sequence under the standard code and aligning known protein families to it; the authors of the larger survey write that protein domains "could fail to align in organisms using radically different genetic codes", and those of the other that a code is found "provided that homologous domains are found". The sentence of Section 2.2 is narrowed from every variant examined to every variant that could be read | for |
| The same result costs the paper its own step: step 5 of the programme hoped to recognise a second lineage by its code, and a code is read only through proteins already recognised. Section 18.1 now says what that step can and cannot see | against |
| It shows nothing about whether such a code exists: an absence that could not have been seen is not a presence. The forecast of 1 December, 0.75 for this outcome, is scored. The spike-in that would test it directly was not run; it needs tools that are not on this machine | neutral |

#### Version 5.149

| Change | Cut |
| --- | --- |
| **Of seven features shared by all known life, none can be placed as forced by chemistry on anything held here** (Q-040, answered from the records). Three are shown to be available without life: the bases, polymers forming at all, a short functional fold. Four are contingent: one handedness, the genetic code, the machinery that reads it and the machinery that copies DNA. Section 16.5 said a new system would look like a poorly known relative; that is narrowed to its chemistry and its short folds, since it would share the rest only by taking it from the life around it | against |
| **A row of Section 15.2 still cited a clue for what the clue had withdrawn.** Clue 12.6 was corrected in version 5.77 and no longer says that two lineages reached a small genome independently; the table of where convergence stops went on citing it for seventy versions. The row is corrected, and every row of that table now has its source and reading level or is marked as the authors' judgement | against |
| The forecast for Q-040 is scored: four of seven features contingent and none forced is the branch that had been given one half. The classes are this project's own placing, made from abstracts for six of the seven rows | neutral |

#### Version 5.148

| Change | Cut |
| --- | --- |
| **The integration of two lineages into one reproducing unit, set against the paper's own test of an origin** (Q-034, a step open since version 5.15). The two organelle cases of clue 8.3 reach the third meaning of *new*, meet the continuity of the unit best, and do not meet the order of events: in both the step is read off its result and nobody watched it. They stand where every record of the paper stands. Done from the two abstracts; the full texts were tried and not reached, one being refused to an automated client and the other by subscription | neutral |

#### Version 5.147

| Change | Cut |
| --- | --- |
| **The realm of viruses that was divided in 2025 was made in 2019 by a document that already called it polyphyletic**: "Phylogenomic analysis of ssDNA viruses strongly supports their polyphyly. Nevertheless, the close similarity of the genome structure and length as well as the gene compositions of these viruses justify the creation of a realm to encompass them all." Clue 4.1 reads the rising count of realms as data improving; for the three realms of 2025 the count rose because the committee stopped keeping together what it had itself called polyphyletic. Set in the clue | against |
| The same sentence is Line 13's argument in the catalogue's own words at its highest rank: a group was filed on likeness of genome structure, length and gene content while its polyphyly was stated in the filing | for |
| **The clerical error of 2018 is seen in the files and no longer rests on the committee's word** (Q-043). The text of the proposal that made the realm of RNA viruses names no viroid and sets the delta virus apart as an exception; the spreadsheet of the same proposal assigns the two families of viroids and the genus of the delta virus to the realm | neutral |
| All eleven proposals fetched have been read in their bodies, the last four from a clean extraction of the files' text. Of the 17 that the lists name for a movement out of a placement, 14 were not fetched; version 5.140 had written eleven, a miscount corrected where it stood | neutral |

#### Version 5.146

| Change | Cut |
| --- | --- |
| **The six clues that version 5.143 had marked and left are regraded.** Clue 6.1, that sequencing reads only two polymers of one handedness, goes from the highest grade to the middle one: it is a fact about a method, which the standard view expects as much as this paper does. Clues 3.2, 5.4, 12.1, 12.4 and 12.5 go from partly discriminating to not at all. The 81 clues stand at 6, 30 and 45, where they stood at 7, 34 and 40, and at the highest grade there are five of certainty A and one of C | against |
| Overturned with it: the reason version 5.143 gave for leaving them, that a rewording could cure them. A clue's statement is not rewritten in this repository, so a clue is not reworded to earn a grade | against |
| Three of *the seven clues that carry most weight* in Section 19.1 no longer hold the grade they held when that list was written (6.5, 6.1, 12.1). The list is kept as written with a note under it: what the three carry is weight against an objection and not for a beginning | against |

#### Version 5.145.1

| Change | Cut |
| --- | --- |
| Clue 9.2 said that resemblance "is what Line 11 shows to be unreliable". The line that argues from resemblance is Line 8, which is Section 11 of the paper; the number of the section had been written for the number of the line. Found in version 5.143, corrected here | neutral |

#### Version 5.145

| Change | Cut |
| --- | --- |
| **The document that proposed the realm of RNA viruses never mentions a viroid, and names the delta virus once, as an exception to the group.** That bears out the committee's correction of 2019, read in version 5.140, that their inclusion in the realm was at no time proposed | neutral |
| The document that first made the realm of single-stranded DNA viruses calls the repeated assembly of one of its groups, from a plasmid and the capsid gene of an RNA virus, "one of the most striking examples of large-scale convergent evolution in the virus world and beyond". The same route taken more than once is what Line 12 argues from; here it is the joining of two things that already replicated | for |
| Of the capsid protein of the group that is now the realm Volvereviria the same document says its provenance "remains uncertain". Three more documents were read as far as a paragraph view allows, which is not the whole of each, and their reading level is unchanged | neutral |

#### Version 5.144

| Change | Cut |
| --- | --- |
| **The search of version 5.141 had missed a sentence, and it cuts the other way.** Read through, the document that made the realm Adnaviria says the fold of the protein that defines it is "thus far, not observed in any other proteins", and that its members "do not appear to be evolutionarily related to other known archaeal, bacterial, or eukaryotic viruses". For this realm the documents do not name a source for the founding protein and say that none is known. It is the first sentence in them that the standard explanation of clue 4.1 does not already hold; the standard view has two ordinary accounts of it, and the document claims neither | for |
| Of the ten realms, by the documents that made or divided them: a source outside viruses is named for three; for two only the replication genes are traced, to plasmids; for three no source is named; for one an absence is reported; one is said to be a single ancient group. Version 5.141 had this as *the standard way where the documents speak*, which stands for three | neutral |
| Four of the eight documents searched are now read through, by every paragraph of 120 characters or more. Four are still only searched | neutral |

#### Version 5.143

| Change | Cut |
| --- | --- |
| **Seven grades moved on the marks of version 5.142.** Clue 6.5, an engineered case, goes from the highest grade to the middle one, so the paper has 7 clues at its highest grade where it had 8, six of certainty A and one of C. Clues 8.2, 8.6, 8.9, 11.5, 11.6 and 12.3 go from partly discriminating to not at all. A grade moved only where the clue had been marked as not meeting the condition of its grade and its own section on what would end it says it bears on something other than a beginning. By discriminating power the 81 clues stand at 7, 34 and 40, where they stood at 8, 39 and 34 | against |
| **Line 8, *Life repeats itself*, is kept as an analogy and is no longer counted as evidence** (decision D-0042, on the author's delegation, which the author's word undoes). All nine of its clues stand at 0, and in each what recurs does so inside lineages that already existed, which is the line's own ender met. What it illustrates, that a form can return and that a shared form is not kinship, stands | against |
| Six clues marked as not meeting their grade's condition were left where they are (3.2, 5.4, 12.1, 12.4, 12.5 at grade 1 and 6.1 at grade 2), because their own sections do not say they bear on something other than a beginning and a rewording could cure them | neutral |

#### Version 5.142

| Change | Cut |
| --- | --- |
| **Every clue graded above 0 was read against the condition the paper's own table sets for its grade** (Q-030, a pass that marks and moves nothing). Of the 39 clues graded 1, 11 name no further consequence on which the two views differ, which is that grade's condition. Of the 8 graded 2, the highest, 2 do not meet theirs: clues 6.1 and 6.5 are facts about a method and a design, which the standard view expects as much as this paper does. The marks are this project's own, in one sitting; each is a debt to the next pass | against |

#### Version 5.141

| Change | Cut |
| --- | --- |
| **The statement of clue 4.1 is now found in what was read**, where it had been found in part since version 5.29. The half no source had held, that no ancestry is established between the realms of viruses, is in the proposals that made three of them: "it is therefore currently presumed that viruses have several distinct points of origin, i.e., that they cannot be united under a single highest taxon rank on evolutionary grounds". The counts of Section 19.2b are 47 found and 31 found in part, where they were 46 and 32 | neutral |
| The five documents that made the other realms were fetched and searched, not read through. Where their sentences name what a realm's founding genes came from, it is a plasmid, with a capsid protein from RNA viruses, for Monodnaviria; for Riboviria they say its core is one group and ancient; for Duplodnaviria and Adnaviria nothing was found. Nowhere in them is a realm said to have begun from anything that was not already a replicator or a gene | against |

#### Version 5.140

| Change | Cut |
| --- | --- |
| **The removal of the viroids from a realm in 2019 was the correction of a clerical error, on the committee's own document, and this paper had read it as an act of the catalogue** (Q-043, now answered; Section 21 corrected). Their inclusion had at no time been "proposed or intended by the authors, or discussed by the EC or its subcommittees". No species has left a realm that anyone meant it to be in, so the sentence of Section 21 that placement is no ratchet loses its case at the highest rank. The viroids are kept out of the realm of RNA viruses by its criterion, a polymerase of the virus's own, which says nothing of their descent | against |
| **Both divisions of a realm were made because the parts proved unrelated to one another, and where the documents name what a part came from it is a plasmid or a cellular protein** (Q-037, the step on the committee's reasons). *Independent origin* in these documents is the standard explanation of clue 4.1 in the words of the people who divide the realms, and it is set in that clue; for one new realm no source is named | against |
| Every movement of a species out of a placement in the lists of 2015 to 2025 is now listed, 254 of them, with the proposal the later list names for each. Of the 221 that are not the clerical error, 218 are tailed phages left without an order or a family when their group was abolished or promoted. The committee writes that its families made by the shape of the particle "have been repeatedly shown not to be monophyletic": the catalogue saying of its own groups made by form what Section 21 says of such groups | for |
| Six proposals were fetched from the committee's site; three were read through and three searched. ~~Eleven~~ Fourteen of the seventeen named were not fetched (**corrected in version 5.147**: three of the six fetched are proposals about realms and are not among the seventeen), and the documents that made the other realms were not read | neutral |

#### Version 5.139.1

| Change | Cut |
| --- | --- |
| The front page of the repository said that seven historical candidates were examined to a conclusion and none survived. It now says what Section 19.2 says: none resolved in favour of an independent origin, six were examined to a conclusion, one was reopened (version 5.60), and one of the six was closed on a likeness that does not tell descent from a second finding (version 5.139). The page is kept by hand and had followed neither correction | neutral |

#### Version 5.139

| Change | Cut |
| --- | --- |
| **One of the three historical candidates closed as descent was closed on a likeness that does not tell descent from a second finding** (Q-045, now answered). The ribozyme of hepatitis delta virus and its counterpart in the human genome, set stem upon stem by a rule written before the data were fetched, share at most 16.3 positions beyond chance over 462 pairs, where a pool of random sequences is expected to hold 21 to 30 and relatives inside either family stand at 23 to 88. The claim that the ribozyme has no cellular counterpart stays closed; that the counterpart is a relative by descent is not shown by the letters. The outcome is the one the prediction gave its largest share, 0.41 | for |
| It does not show that the fold was found twice: a second finding is not excluded by the letters, and no more. Paired positions that changed together are not counted, and the setting of the two structures has been checked by no one who works on this ribozyme | neutral |

#### Version 5.138

| Change | Cut |
| --- | --- |
| **Design and prediction for a count not yet made** (Q-045): how many positions the HDV ribozyme and the ribozyme of the CPEB3 gene share, their two consensus structures set stem upon stem, with a gate and a reading rule written before either sequence or structure was fetched. Two measures were tried on constructed cases and dropped first: letters alone cannot see it, since two identical sequences of 70 letters stand only about 31 above their shuffles, and a column-by-column setting of structures could not tell one fold from another. The prediction: 0.25 that the gate is not passed, 0.41 that the largest figure is below 21, 0.23 that it is 21 to 29, 0.11 that it is 30 or more | neutral |

#### Version 5.137

| Change | Cut |
| --- | --- |
| **Five clues regraded from partly discriminating to not at all, each when its grade was set against what would end it** (the last step of Q-030): 6.3, 7.5 and 8.5 from A1 to A0, 7.7 and 8.1 from B1 to B0. By discriminating power the 81 clues stand at 8, 39 and 34 where they stood at 8, 44 and 29. A grade moved only where the clue names no further consequence on which the two views differ, which is the grade's own condition in Section 1.5, and where a sentence of a source read or of the paper itself settles its ender. A standard explanation taken at its word moved nothing, and three clues (4.1, 4.4, 4.10) were left for that reason | against |
| The source of clue 7.5 was read in full, being open. Its donors from extinct lineages are, by its model, branches of the same tree, and the genes it analyses are families the group shares. It calls the analysis preliminary and says the accuracy of its method "has not been assessed", which the clue does not say. The clue's certainty of A was not looked at | against |
| Found and not done: nine more clues whose own sections say they bear on something other than a beginning, one of them (6.5) at the highest grade; and the other 36 clues graded 1, which have not been read against the grade's condition | against |
| Question Q-030, on the negative record, is answered. Its forecast of 1 December is scored: 38 of the 81 clues have no ender that present data could meet, which is the branch that had been given one half | neutral |

#### Version 5.136

| Change | Cut |
| --- | --- |
| **Each of the 81 clues now says what would end it as a clue** (decision D-0041, on the author's delegation; counted until now as 0 of 81). The observation is not touched. 15 clues say they have no weight to lose, because both views predict them; many of the rest end on their own standard explanation taken at its word, which is a statement about the clue and not a finding that the standard explanation is right. The grades have not been changed to match and that is owed to the next regrading. The sections are counted and are not yet set in the paper's tables | against |
| Question Q-030, on the negative record, has one step left. Done: no new kind of record (version 5.61), one generated view of what is lacking (D-0036), and what would end a claim written down for every kind that carries an argument (D-0040, D-0041). Left: the grades of the clues set against their enders, which is a regrading and a pass of its own | neutral |

#### Version 5.135

| Change | Cut |
| --- | --- |
| **Each of the fourteen lines of argument now says what would end it** (decision D-0040, on the author's delegation; a gap measured in Q-030 and counted as 0 of 14). Each thread states the finding that would end it as an argument, and where the records stand against that finding. For five the ender points at a question that needs a laboratory or the author; for several no pass has been made at all. They are proposals by the party they bind, written after the lines were argued. The 81 clues still say nothing of what would end them | against |

#### Version 5.134

| Change | Cut |
| --- | --- |
| **For each of the 21 records of the register, what its copying is conditional on is set in one column** (Q-029, a step open since version 4.1). It is stated, in a record or an abstract held, for ten: the five laboratory records each on a polymerase put into a tube, and five natural ones each on a living cell. For eleven nothing held states it. No record of the register replicates on conditions that do not already contain life or its enzymes. A rate of entry into such a condition is held for one record, the yeast prion, and for no replicon | against |

#### Version 5.133.1

| Change | Cut |
| --- | --- |
| **A question's status stood in two places, the field and a line of its text, and the command that changes a status changed only the field.** Three questions said one thing in each (Q-045, Q-046, Q-049), two more had been corrected by hand in this pass, and one line carried a note that the same disagreement had been corrected by hand in version 5.4.6. The validator now compares the line with the field, the command changes both, and each has a case that was seen to fail: 92 cases in the suite of checks, seventeen in the suite of the command | neutral |

#### Version 5.133

| Change | Cut |
| --- | --- |
| **Among the named viroids the boundaries are set by the threshold and not by a gap in the records** (Q-013, its first pass after standing proposed since version 3.0). Groups by single links number 25 at 0.85, 39 at 0.90 and 79 at 0.95, with no stretch on which the count holds still; 28 of 50 names have no gap; at the taxonomy's 0.90 the threshold would join 32 of the 50 names to another and split 15. A count of clusters made at one threshold is a number about the threshold. It cuts both ways, and it was made on one database's named viroids and not on the set the paper's own counts come from | against |
| Four of 50 names hold two records less alike than 0.80, one of them two that share no word of ten letters, and 524 pairs of records of different names are alike at 0.99 or more. All four expectations of version 5.132 held | neutral |

#### Version 5.132

| Change | Cut |
| --- | --- |
| **A question proposed since version 3.0 gets its first pass designed, on records held since version 5.110** (Q-013): are the boundaries between named viroids in the data or in the threshold. A sweep of the threshold and a test for a gap, with what would count as each answer fixed beforehand and four expectations on record, the first that the number of groups keeps moving with the threshold | neutral |

#### Version 5.131.1

| Change | Cut |
| --- | --- |
| The closure of the satellite RNA by descent does not depend on the floor that Q-042 has not measured: 306 identical positions of 318 are ten times what the arithmetic of version 5.128 lets any pool hold. For the HDV ribozyme the step is narrowed to a count of shared positions in two public sequences, which is not held (Q-045) | neutral |
| Decided on the author's delegation, and reversible by the author's word: the whole cohort is not read for the two elements. No count of this cohort can change what Section 18 says of step 11, and the fetch would take the author's connection for a day and a half. What it leaves undone is said in Q-001: the second element has been looked for in seven donors of 104, and its one appearance has no rate | neutral |

#### Version 5.131

| Change | Cut |
| --- | --- |
| **For each of the ten objects placed at formation or maintenance, what it lacks, what would supply it, what would show it and what would end the reading are written down before any is called a precursor** (Q-036, a step open since version 5.23). For every natural object of the ten the record names nothing that would supply the missing capacity. The table is this project's proposal and cites nothing beyond the entries | neutral |
| One step of the same question stood unticked though the article has carried its answer since version 5.100: what measurement on a natural gel would fill the first empty cell | neutral |

#### Version 5.130

| Change | Cut |
| --- | --- |
| **A correction made in version 5.116 was too strong** (Q-036). It had the particles of lake water form again *with added iron no more than the control did*, on the paper's sentence. The paper's readings, opened with the reader of version 5.129, show a rise with iron at the dose it reports, to 3,998 nm against the control's 3,033, with five readings of ten above the control's largest; the paper's test does not tell the two apart. The cell is reworded, and the note on the author's second manuscript narrowed | against |
| **A reading is not a sample, and the paper does not say so.** The eighteen readings of a group in its first experiment are two vials each analysed at nine settings of the instrument, and the spread over an order of magnitude is the spread from setting to setting. One of the eight groups of its supplementary table is not reproduced from its data, 1,969 and 601 nm against 2,148 and 611; three series of its second experiment are in the data and not in its text | neutral |
| Of three expectations one held, one failed for one group of eight, and one held for calcium and failed for iron. Seven groups reproduced to the last figure are the test of the reader on real data | neutral |

#### Version 5.129

| Change | Cut |
| --- | --- |
| **A reader for the old Excel format is written, so that the data of one source can be opened** (Q-036). Version 5.126 recorded three spreadsheets of the paper on particles of lake water as fetched and not opened. The reader is short, runs on the standard library and has been tried on constructed bytes only. Three expectations are on record before any file is opened: that the paper's supplementary table can be recomputed from the readings, that the readings before a binder was added are of two kinds, and that the second experiment holds what the paper says of calcium and iron | neutral |

#### Version 5.128.1

| Change | Cut |
| --- | --- |
| The list of steps of Q-045 said that three things were not done which versions 5.39 to 5.60 had done: the seven closed candidates named, each set against a source read as an abstract, and the one closure by *likely* marked and then reopened. The lines are ticked with the versions. One step stays open, the lengths against a floor that is not measured | neutral |
| Whether to read the whole cohort for the two elements is put in `TODO.md` as a choice of three with what each costs and buys, and with this project's recommendation not to | neutral |

#### Version 5.128

| Change | Cut |
| --- | --- |
| **The ceiling of Line 12 is given its arithmetic, and the reason the paper gave for it is not the one that carries it** (Q-042, Section 15.2). The paper says a ribosomal RNA of 1,500 nucleotides cannot be found twice because no pool samples 4^1500 sequences. No pool samples the sequences of 100 nucleotides either. Counted on stated assumptions, a laboratory pool holds any one given run of 21 to 30 fixed positions and a mole of molecules 43: the count turns on how many positions must be right together and not on the length. A viroid of 399 nucleotides is beyond reach if more than eight in a hundred of its positions must be, and that number is not held here | against |
| Two steps of Q-042 that had stood since version 5.30 are done from the repository alone; the author's decision of version 5.63, that the quantity stays a length, is unchanged | neutral |

#### Version 5.127

| Change | Cut |
| --- | --- |
| **The route by which a recent beginning could pass unseen is documented for no object this repository holds** (Q-039, answered). Its four links, shared molecules, a familiar form, a filing by that form and an age taken over from the group, are tabled for the ten objects of the index placed at formation or maintenance as they were for the 21 records of the register: 0 of 31 have them together, and the link missing in every row is the age. Nine of the ten are filed nowhere, so the route does not apply to them; the one that was placed among organisms was placed by a sequence and the placement did not last | against |
| The consequence is stated where each link is argued alone, which the question had asked for since version 5.30 and no pass had done: a dated paragraph in Section 13 on the age, Section 15 on the form and Section 21 on the filing. The forecast had given 0.90 to this outcome | neutral |

#### Version 5.126

| Change | Cut |
| --- | --- |
| **The supplements that the last report called out of reach were open, and one of them weakens a row** (Q-036). For the particles of lake water the paper's sizes are means of readings spread over an order of magnitude: by the medians of its supplementary table, three of the four groups stood at about half a micrometre before anything was bound, and in one the median does not fall. The paper's test on ranks finds a fall over all groups, so the cell stands with this beside it | against |
| The supplements of the other four add to three cells and overturn none: droplets dried in buffer leave no sign of themselves, so those of the next cycle are made anew; the droplets held at an interface change in composition while they are held; one division took about 200 seconds. Not read: the cells of fifteen tables of fitted values, five films, and three spreadsheets of data in a format this repository cannot open | neutral |

#### Version 5.125

| Change | Cut |
| --- | --- |
| **The appearance of the second element stands by a criterion fixed beforehand** (Q-001). The five other donors' samples received on its date hold no fragment of the element in 26.8 million reads, one of them processed under the order of the donor whose densest sample is of that day. An artefact touching an order, a carry-over to what came in that day, and a leak from the dense sample into its own order are each ruled out by a count. Not ruled out: a contamination of that one RNA preparation alone. The design was the second, made after the first had nothing to count | neutral |
| Added after the count: by the cohort's table of organisms, the metagenome of the sample of the appearance is as like the donor's own other samples as they are like one another (0.26 against 0.31) and unlike the other donor's (0.67). The stool sample was not swapped or grossly mixed. Seven of the 104 donors have now been looked at for the element, and it is in two | neutral |

#### Version 5.124

| Change | Cut |
| --- | --- |
| **The two samples of the shared date were not processed under one order, and the test designed in version 5.123 has nothing to count** (Q-001). Three of its four expectations failed: each donor's five samples stand under an order of their own, and no other donor's sample shares both the order and the date with the sample of the appearance. An artefact touching a whole order is ruled out from inside: the donor's five samples under it hold 0, 0, 1,848, 6 and 0 fragments | neutral |
| A second design, made after the orders were seen and before any read is fetched: the five other donors' samples received on that date under any order are to be counted, with the criterion kept | neutral |

#### Version 5.123

| Change | Cut |
| --- | --- |
| **Version 5.122 said that whether two samples were prepared together could not be learned from here, and it can** (Q-001). The cohort's public metadata gives the order and the date of receipt of every sample. A test is designed before any sample's values are read: the other donors' samples received with the sample of the appearance are to be counted for the element, and the appearance is withdrawn if two or more hold 20 fragments or more. Four expectations are on record | neutral |

#### Version 5.122

| Change | Cut |
| --- | --- |
| **A second appearance by counted reads, of a second element, and it is brief** (Q-001). The survey's delta, counted in the ten metatranscriptomes of the two donors it was assembled in: in one donor, two samples counted and found empty, then 1,848 fragments two weeks later, six fragments six weeks after that, and none later. It falls on the day of the other donor's densest sample; on the other date the two share, that donor holds 563 fragments and this one none. It adds an event and no rate, since the element was counted in two donors of 104, and it is what arrival gives under either picture | neutral |
| The other first assembly of that element was not an appearance: 563 fragments six weeks before it. Of the four first assemblies in the cohort, three are now known not to be appearances and one is, which is what version 5.118 said of a catalogue made from assemblies | neutral |
| All five expectations of version 5.119 held, one of them on six fragments; four were not bold. Nineteen read files agree with the archive; thirteen attempts ended short and were repeated whole | neutral |

#### Version 5.121

| Change | Cut |
| --- | --- |
| **A doubt this record raised about its own figure is withdrawn** (Q-049). Version 5.115 said that the share found for the viroids at the loosest threshold, 0.94, was not known to be above chance, because among the obelisks 5 to 12 decoys in 100 meet that threshold. The control was run on the viroids: none of 50 decoys read backwards and one of 50 with letters in random order meets it, and none meets either of the other two. A threshold has to be tried on decoys in the database it is used on | neutral |

#### Version 5.120.1

| Change | Cut |
| --- | --- |
| In the print of the article after version 5.120, whose table had grown, the row that names the laboratory models stood alone at the foot of a page with its rows on the next. Found by looking at all 24 pages. A print rule now keeps a row that only names a group with the first row of the group; the page was printed again and looked at | neutral |

#### Version 5.120

| Change | Cut |
| --- | --- |
| **An error of this record against the author's second manuscript is withdrawn** (Q-036). Version 5.109 said one of its figures differed from the source, two days against the two and a half of a legend. The paper's own text has two days; the comparison had read the legend and not the text | against |
| **Two rows of the table of candidates are weaker than they read, found by reading their sources through.** In the droplets taken through five cycles of drying the RNA was added afresh after every step, so nothing carried went through a cycle. In the soil crust wetted again the sample had been fixed and stained first, so what swells is dead material. Neither row changes under the entry rule | against |
| The four sources that had been read in passages are read through, supplements excepted, and the six rows taken from the second manuscript now each rest on a source read from beginning to end. One row gains a number: twelve divisions of a droplet in 53 experiments of about two hours, two of them by stretching. The rainwater of one row was used for the test of merging alone | neutral |

#### Version 5.119

| Change | Cut |
| --- | --- |
| **The reads of a second element are to be counted, with what is expected written before any read file is fetched** (Q-001). The survey's delta was first assembled on one date in two donors of one site; ten metatranscriptomes of the two donors are to be read by the rule of version 5.79. Five expectations are on record, the second that a sample before a first assembly already holds the element in at least one donor, as it did both times for the first element. The fetch tool takes a second element; its seeds are those of the seven sequences of the cluster | neutral |

#### Version 5.118

| Change | Cut |
| --- | --- |
| **A catalogue of the class made from assemblies cannot serve step 11, and the yield computed from it is withdrawn in the pass that computed it** (Q-001). Of four first assemblies in the cohort, the two that can be checked follow samples in which the survey's own count of reads already has the element; the one appearance held by counted reads is of a donor in which nothing was assembled. What assembly records as a first is a crossing of its own threshold. The 0.056 appearances for a donor-year that the program prints is from a count half of which is wrong | against |
| All four expectations of version 5.117 held: 18 obelisks of two clusters in 104 donors, four first assemblies, and a test of the restated hit that does not reject (p 0.14) at a power of 0.05. They were not bold. The cohort holds two clusters of the class, and 300 appearances are some two orders of magnitude more than it can give by any rule | neutral |
| The two first assemblies of the second cluster fall on one date in two donors of one site, and no count of its reads is held to check them. Counting them is entered as the next step | neutral |

#### Version 5.117

| Change | Cut |
| --- | --- |
| **A first catalogue of the whole class in the cohort is designed, before the survey's table is joined to the cohort's runs** (Q-001). The table of 7,202 obelisks names the run each was assembled from, so first assemblies of a cluster in a donor can be counted and the test of the restated hit of step 11 applied. An earlier sample is one with no assembly in the table, and not one counted and found empty, so an appearance here is an upper bound. Four expectations are on record, the third that the test does not reject and has a power below 0.2 | neutral |

#### Version 5.116

| Change | Cut |
| --- | --- |
| **Two rows of the table of candidates said what their sources do not** (Q-036), found on the first reading of either source. The nanobes stood under *forms with no parent of its kind*, as reported in 1998; the paper reports colonies that grow from spores and pass on by inoculation, and what it claims is organisms. The particles of lake water were said to form again with calcium and iron; with iron they did no more than the control, and what returns is the mean size of the particles of a vial. Four cells are struck where they stand | against |
| **Two sources were written down as out of reach after one route had been tried.** One stood in the free archive of the society that publishes it and the other at its publisher under an open licence. No row of the table now rests on a manuscript alone; four still rest on passages of a source not read through. One statement of the author's second manuscript differs from its source and is recorded here; nothing was written there | neutral |
| The article still counted four examples that justify its rule after decision D-0039 had added a fifth in version 5.113. It now lists the fifth and says that four of the five have no source | neutral |

#### Version 5.115

| Change | Cut |
| --- | --- |
| **A calibration now exists for the class a cohort of people would catalogue, and it is not what was predicted** (Q-049). Of the 1,744 clusters of obelisks, 1,441 still have a recognisable relative when hidden (0.826, interval 0.808 to 0.844); fewer than half was expected. Of four expectations two held and two failed. Read against the simulation by the program, a cohort needs about 300 appearances to tell one beginning for every ten arrivals. Decision D-0038 said no such calibration existed; the catalogue of every cluster at each visit, its other half, still does not | neutral |
| **The loosest threshold for a relative is met by chance, and the calibration on viroids never asked.** A control added after the result was seen: of 1,744 decoys, none finds a relative at the threshold read, and 87 to 213 do at 30 columns and 80 percent. The figure of 0.94 given for the viroids at that threshold in version 5.111 is not known to be above chance | against |
| **The element whose appearance this project measured has no recognisable relative among the other clusters.** Hidden, Obelisk-alpha would have counted as an appearance with no relative, the kind the restated hit of step 11 counts; about 17 known clusters in 100 would. One element chosen because it was known tests nothing | neutral |
| The program committed with the design could not have printed its result: its exact interval overflowed at 1,744 trials. Repaired before the run, with a constructed case, and the saved run for the viroids reproduced exactly | neutral |

#### Version 5.114

| Change | Cut |
| --- | --- |
| **The calibration is designed for the class a cohort of people would catalogue, before any sequence is compared** (Q-049, its residual task). The survey that named the obelisks deposits 7,202 of them in 1,744 clusters at 80 percent identity; a lineage is such a cluster, made by sequence by another party before anything is hidden, which is what the calibration on viroids lacked. Four expectations are on record, the first that fewer than half of the clusters have a recognisable relative in another | neutral |

#### Version 5.113

| Change | Cut |
| --- | --- |
| **A population in a vessel can be a candidate as a population and cannot be a candidate for a beginning** (decision D-0039, on the author's delegation). Left open in version 5.99, when both measurements of the table of candidates turned out to be of populations. The third part of the entry rule is for a unit whose boundary and division are its own. By the second part alone a vessel that is stirred and fed is a candidate too, so the one positive entry among the models is worth less than the table made it look | against |

#### Version 5.112

| Change | Cut |
| --- | --- |
| **The step the programme marks as its most decisive had a hit that could not fail to be met, and it is restated** (decision D-0038, on the author's delegation). *Any non-zero appearance rate* is what arrival gives under either of the paper's two pictures. The hit is now an excess of appearances with no recognisable relative over what a calibration made on the same class allows, by a test that carries the calibration's uncertainty. Nothing this project holds can evaluate it: there is no catalogue of every lineage at each visit and no calibration on the class of a human cohort | against |
| **Question Q-049 is answered, against the programme as it stood:** no measurement in hand can tell beginnings that are frequent and get stuck from beginnings that were few and long ago. One task is left, the calibration on the class a cohort would catalogue. Its forecast is the first of this repository to be scored: 0.70 had been given to the branch that came. The forecasts program now scores a question that has closed and still asks every live question for a forecast | neutral |

#### Version 5.111

| Change | Cut |
| --- | --- |
| **A first calibration of how often a hidden lineage still has a relative: nine in ten in one viroid family and none of five in the other** (Q-049). The share on which the cohort design turns is not one number even inside one class of one database, so a calibration cannot be borrowed from one class for another, and the simulation's assumption that calibration lineages are like arriving ones is the part most likely to fail. For the class a cohort of people would catalogue it has not been made | against |
| **The design counted names of organism as lineages, and the database holds one species under two names.** By names, 44 of 50 species had a relative when hidden; with names joined into lineages by sequence, 30 of 38. The caution was written in the design and not acted on; the recount was made after the result was seen and is marked exploratory. Of five expectations two held and three failed: the share is higher, leans on the threshold less and has a narrower interval than was expected | against |

#### Version 5.110

| Change | Cut |
| --- | --- |
| **The calibration that the cohort design needs is taken once, for the viroids, and designed before any sequence is compared** (Q-049, its third step). Each named species with at least five records is hidden in turn from the 16,717 viroid records of the public database, and it is asked whether a relative is still found in another species, at the thresholds of Q-046. Five expectations are on record, the first being that the calibration will itself rest on fewer lineages than the hundred the simulation found to be the least that serves | neutral |

#### Version 5.109

| Change | Cut |
| --- | --- |
| **Four of the six rows of the table of candidates that rested on the author's second manuscript are compared with their own sources** (Q-036). Each open full text was searched for what its row says and its abstract read whole; none was read through, and the table says so row by row. Three rows stand as they were. One said too little: division of a droplet was reported in two ways and not once, and the cell is corrected. One figure of the second manuscript differs from its source, two days against two and a half. Two rows stay on the manuscript alone, their sources not being open | neutral |
| Four sources enter the bibliography at the level of an abstract with their full texts kept, and ten quotations were compared by script with those texts | neutral |

#### Version 5.108

| Change | Cut |
| --- | --- |
| **Section 18.1 now says, beside its table of steps, which of them can tell the paper's two pictures apart** (the result of Q-049, versions 5.105 and 5.106). Steps 1 and 11 as run cannot; step 2 only within about two centuries and for the host searched; step 10 with controls several times its size; step 11 with a full catalogue only through a calibration that has not been made. No measurement the programme has in hand tells the pictures apart, and the section says that the calibration comes before any further fetching | against |
| **The hit of step 11, any non-zero appearance rate, is met by arrivals under both pictures.** Found in this pass and not repaired in it: restating a criterion is a decision of its own | against |

#### Version 5.107

| Change | Cut |
| --- | --- |
| **The article is brought to the length aimed at, and nothing is cut.** Its Sections 5 to 7 held the old companion's statement whole, about 3,600 words. That statement moves to an appendix of the article, renumbered and otherwise as it stood; Section 5 keeps its claim and its table, Section 6 the limits of the classification with a paragraph on those of the narrower claim, and Section 7 the measurements that would enter a candidate with a paragraph on the narrower claim's own. A check in the pass that moved it found every paragraph of the three sections in the new text | neutral |

#### Version 5.106

| Change | Cut |
| --- | --- |
| **Of the measurements the programme names, none in hand can tell the paper's two pictures apart** (Q-049). Five cannot as a matter of kind. A cohort with every circular RNA catalogued can, only through a calibration of how often an arriving lineage has a recognisable relative: with twenty calibration lineages nothing short of one beginning for every arrival is told, with a hundred three for every ten, with a thousand one for every ten. No amount of watching lifts that ceiling. The cohort this project has holds one appearance of an element known in advance, which the design does not count | against |
| A test that takes a calibration's estimate as exact says that something begins 11 to 42 times in 100 when nothing does. A closed vessel needs controls several times its own exposure, or five events before its test speaks; with background, thirty to fifty beginnings must be expected. The order of work that follows is the calibration before any further fetching | neutral |
| Four expectations were written before the simulation was run: two held, one held in two parts of three, and one failed, that no case would be told with fewer than thirty appearances | neutral |

#### Version 5.105

| Change | Cut |
| --- | --- |
| **A question is opened on which measurements can tell the paper's two pictures apart at all** (Q-049), and a simulation of two designs is written with what is expected of it before it is run. Five measurements of the programme are listed as unable to, as a matter of kind and on the record: the age of a clade, a precursor not found beyond two centuries, the appearance of an element known in advance, likeness among distant members, and the organisms that go with an element. Two designs might, as a matter of amount: a cohort with every circular RNA catalogued, whose test turns on a share that only a calibration can give, and a closed vessel with controls | against |
| A question raised after the forecasts of 1 December 2026 gets its forecast in a file of its own date; the forecasts program reads every dated file and refuses a question forecast twice | neutral |

#### Version 5.104

| Change | Cut |
| --- | --- |
| **Whether the one appearance is the element or an organism that carries it cannot be told** (Q-017, its first step). The cohort's tables of organisms per sample were asked whether any goes with the element. Within the seven donors that carry it none does. The test would have found a host seen in every sample 92 times in 100, one seen in eight tenths of them 32 times, one seen in half 6 times: the prediction asked for 0.8 and it is not there, so *no candidate* is not *no host*. Thirteen organisms arrive in the sample of the first detection. Section 4.2 says so where the appearance stands | neutral |
| **One of the two tests fixed beforehand was badly made, and named an organism.** It gave each carrier the species of several samples and each other donor those of one, so a carrier held more species whatever it carried. By the letter of the rule the prediction of no candidate failed. With one sample for every donor the difference is not told from chance; that correction was made after the result was seen and is marked exploratory. The organism named does not go with the element inside any donor | against |
| Of four predictions two held and two failed. Two steps of Q-017 are done and the third, telling the three situations apart for one event, is not | neutral |

#### Version 5.103

| Change | Cut |
| --- | --- |
| **Whether the element or its host is what appeared is put to public data, with a rule and four predictions written before any abundance is read** (Q-017, its first step, open since version 3.2). The cohort publishes the organisms of each sample's metagenome; 742 of 762 metatranscriptome runs have one. Two tests for an organism that goes with the element, each paying for the several hundred species looked at; what the organisms of the one donor did at the one appearance; and the power, by a made-up organism put among the real ones. A result of no candidate is to be read only beside that power | neutral |

#### Version 5.102

| Change | Cut |
| --- | --- |
| **The record of the precursor search was behind its own results in three places, and is brought up to them.** Question Q-046 said *Not run* where it states how it stands, though both halves of the comparison were run in versions 5.44 and 5.52. Section 23.1 had not been extended by them, which the question lists as a step. And Section 18.1 still said that the comparison had not been run for this paper. The results themselves are unchanged: no candidate precursor in the helper virus or in four assemblies of the host species, a known satellite 96 percent identical, and the case closed as descent | neutral |
| What the two negatives can say is written into Section 23.1 with them: the cultivar of the experiment was not searched, a precursor diverged beyond the threshold is not seen, and by the hit of step 2 as restated in D-0037 the case is not one. Q-046 moves from proposed to open with one step left, the cultivar itself | neutral |

#### Version 5.101

| Change | Cut |
| --- | --- |
| **Step 1 of the search programme loses its hit, and the hit of step 2 is restated** (decision D-0037, on the author's delegation). *Any clade younger than 100,000 years* is met by the rate alone: at the rates this paper holds, a clade that can be dated is at most 82 to 560 years old by its own diversity, whatever its origin. A negative in the search for a precursor counts only for a replicon dated to within the 33 to 224 years in which the threshold could still find one, and only for the host that was searched. Both were read against numbers in version 5.64 and left for this pass | against |
| The row of Section 2.2 that set the two views against each other on the age of clades is marked as not separating them. The first three steps of the programme no longer settle whether the entities are *young* | against |
| For most replicons the programme points to no rate is held, so the time in which a negative would count cannot be computed: the programme's first possible hit is further off than the paper said, and the decision says so | against |

#### Version 5.100

| Change | Cut |
| --- | --- |
| **The companion document is the article** (decision D-0035): *Steps towards life: where each candidate stops*. The question in four steps, each middle step in a weak and a strong form with the number that tells them apart; the rule for what enters; sixteen rows classified; the two measurements that exist, with what each rests on; and the measurements that would enter a candidate. Its statement of result is the one the main paper's Section 1 already carries: listed objects and no candidate in nature, and no row with both strong forms or with either in a single object that was followed | against |
| The companion's own claim, that new units of propagation keep forming out of existing life, is not withdrawn. It is Section 5 of the article, with what it does not reach in Section 6 and its measurement in Section 7, renumbered by replacement and otherwise as it stood. Its last section, which set two claims side by side, sets three | neutral |
| The article's tables are not typed into it. A new marker takes the nth table under a named heading of a question record, the build stops if the heading or the table is not there, and a test compares each with the record line for line; the comparison was seen to fail on an altered table. Every quotation in the new sections was compared by script with the two full texts held, and sixteen figures with the record they come from | neutral |
| A count in version 5.99 was wrong: six rows of the table as it stands rest on the author's second manuscript alone, not five. Corrected in Q-036 where it stood | neutral |

#### Version 5.99

| Change | Cut |
| --- | --- |
| **The one model said to outlast its own material was not followed as an object, and its figure rests on a constant that was fitted** (Q-036). The main text of the droplet paper was read through: the reaction was imaged in fresh portions replaced every five minutes, so what outlasts its material is the droplet phase of a vial; and the solubility in the calculation of version 5.88 could not be measured and was fitted with the model whose assumption the figure would need to test. On the letter of the rule of D-0035 the droplets are a candidate as a population and not as an object. Section 1 says so | against |
| **The series kept since version 5.86 as the place to look for a difference that outlasts its material is withdrawn.** The vesicle paper, read through, says that series omitted the day of incubation: its material was not replaced | against |
| The vesicle paper's own conclusion is the ceiling of version 5.86: an immediate and short-lived response and no new heritable variation in twenty generations. Its *heritability* is the slope of offspring on parent, which is this repository's weak form of the third step. A recipient well takes 40 percent of its volume from its donor, and the fraction of a difference that survives one transfer, 0.35, 0.32 and 0.53, is of that size; noticed after every result was in, and recorded as exploratory. Dilution gives the size of the effect in the fed protocol and not its absence in the unfed one, which is the paper's argument and is not contradicted | neutral |
| Both papers enter the bibliography with their main texts read in full; neither had an entry. The table of candidates is written as it stands, in one place. The list of ways a result can be inexact gains ten cases, nine of them quoted from the two texts, and one way, a population read as an object | neutral |

#### Version 5.98

| Change | Cut |
| --- | --- |
| **What is lacking is listed in one generated file, `EVIDENCE_GAPS.md`** (decision D-0036, on the author's instruction of 2 December 2026). Computed from the records at every build: the paper's own list of what its case does not show, the rates never measured, the open questions with the steps not done by what each needs, how far the sources were read, the statements not found whole in their sources, and which kinds of record say what would end them | neutral |
| **A list of 80 ways in which a result can be inexact, from the taking of a sample to this project's own reasoning** (`manuscript/PRECISION.json`): human error at the bench, conditions unlike nature or not held, controls not run, what a method cannot see, what a report leaves out, what an archive gets wrong, and this project's own reading, programs and judgement. For each: which way it would push the reading, the cases already on record here, and whether the paper's sources were ever looked through for it. **25 were never looked for**, 52 in part and 3 throughout; 23 would push the reading towards the hypothesis if present | against |
| Every case the list says was met here quotes words from the file it names, and a new check, `precision`, refuses a quotation that is not there; nine negative cases were seen to fail, one of them by changing the record and not the list. The generated file is compared with the records by `tools/test_generators.py`. The list is kept by hand and is not a kind of record: the decision of version 5.61 stands and Q-030 stays open | neutral |
| The words for what a question needs were typed in two programs and are now in one place. `README.md` held one row twice | neutral |

#### Version 5.97

| Change | Cut |
| --- | --- |
| **The third test of the central measurement: four predictions held and one failed** (Q-001). Forty runs were counted, 36 GB, with the predictions of versions 5.79 and 5.94 committed before any was fetched. The control holds the element. In donor 2071 none of six later samples does. **In donor 3034 one of three does: two fragments on 11 December 2015, after a sample of 17 September counted and found empty in 15.3 million reads.** The loss in that donor falls as it was counted and stands, by the rule fixed beforehand, from the later date | against |
| **A sample counted and found empty was followed by a detection in a donor already known to carry the element.** The one appearance this paper has rests on the same pattern in a donor not known to carry it. The appearance stands: the sample before it that had not been counted is empty too, in a run that would have shown a low level two times in three, which was written down before it was read | against |
| **None of thirty donors that the survey reports as without the element holds a fragment**, each asked once in its deepest sample. It is the first check of that word in the reads. The bound is restated by the rule fixed beforehand and is unchanged: at most 0.081 per donor-year at 95 percent, now on 68.5 donor-years. All fifteen zeros of the survey's table have been examined and four held the element | neutral |
| How exact it is, said beside the result: one read file the archive lists could not be had and its run is counted on the other; four runs have one file in the archive; seven downloads went wrong, one of them at the full size with a different checksum, and were fetched again. The count of losses now follows the rule of version 5.79, a last detection followed by an empty sample, and no longer the first zero after a positive | neutral |

#### Version 5.96

| Change | Cut |
| --- | --- |
| **The test of nested or flat likeness fails its own gate, and nothing is read from it** (Q-038). Of four RNAs inherited with the cell, two are called nested once sequences more than 80 percent identical are removed; the small SRP RNA and transfer-messenger RNA are not. The design said that in that case no verdict is drawn about the ribozyme families, and none is. Four of fourteen cross the threshold, the hammerhead family of clue 12.7 among them, and that is recorded as seen and not read | against |
| **What the failure shows is against this paper's Line 12:** where descent is known, the likeness it leaves is carried by close relatives and is not found among distant members. So the absence of nested likeness among the distant members of a family is no evidence that they reached the form independently | against |
| Four amendments to the design are on record, two made before the data were opened and two after. The third repaired a power that had been overstated: the simulated family kept its close relatives while the data's had been removed, found when one verdict of *flat* came with a power of 1.00 at every depth; the repair could only turn flat into cannot be told. Of the four predictions one held, two failed and one could not be tested | neutral |

#### Version 5.95

| Change | Cut |
| --- | --- |
| **The test of whether likeness inside a group joined by form is nested or flat is designed, with the power it must show, before its data are opened** (Q-038). Groups: every Rfam family of type ribozyme with at least 20 seed sequences, by that rule. Controls: four cellular RNAs whose likeness must be nested. Statistic: the variance over pairs of the count of differing columns, against shuffles that keep each column, each base pair and the composition of the sequences. Read at the level where no two sequences are more than 80 percent identical. A flat result counts only where a simulated descent of the same size is detected eight times in ten. Four predictions are recorded | neutral |

#### Version 5.94

| Change | Cut |
| --- | --- |
| **The step of the central measurement that is running had less power than it needs, and a second stage is added before any count is seen.** On the author's instruction to do it with the best power known. Six unlisted donors would find a tenth of carriers with a probability below a half; with 24 more, drawn by a seeded rule and recorded now, it is 0.95, and an empty result bounds the carriers below 10 percent. The run on which the one appearance rests is the shallowest of the sixteen: if it is empty there remains about one chance in three that a level like the lowest seen elsewhere was missed, which is written down before the run is read | neutral |

#### Version 5.93

| Change | Cut |
| --- | --- |
| **The hypothesis is stated in steps, with a rule for what enters, and on that rule there is no candidate in nature today** (D-0035). Taken by the assistant on the author's delegation of 1 December 2026, after the forecasts of version 5.92. An object is listed when it forms with no parent of its kind; a candidate when one strong form is measured in it with its number; a candidate for a beginning when both are, in one object in one experiment. The strong reading of the title stays where it is, with nothing toward it. Section 1 says so | against |
| The decisions that had been waiting are taken and listed in `TODO.md`: the definition of one event in the closed-vessel experiment is accepted (D-0034); the classification is the article, written here as the companion document; no second reader can be named by this project; no DOI is taken out, which stays the author's alone; two papers are identified, one of them a paper of methods that does not support the second half of clue 8.9, a correction now owed; the started step of Q-001 is resumed | neutral |

#### Version 5.92

| Change | Cut |
| --- | --- |
| **Every live question now has a dated forecast of its outcomes, and on them the hypothesis is expected to lose more often than it wins.** At the author's request: 40 questions, 97 branches, each with a probability, what it would do to the hypothesis, and the ground for the number. A probability is a judgement of 1 December 2026 and not a measurement; it is recorded so that it can be scored when a question closes. Expected to come out for the hypothesis: 7.9 of 40; against, 10.7; neither, 21.4. Of the nine questions of most weight: 0.9 for, 4.1 against, 4.0 neither | against |
| The same file orders the work: uncertainty times weight over cost puts first, among what public data can reach, whether an appearing RNA is its host appearing (Q-017), the rate of appearance (Q-001), and whether likeness inside a group is nested or flat (Q-038) | neutral |

#### Version 5.91

| Change | Cut |
| --- | --- |
| What is to be done now is written out in order, at the author's request: seven decisions that are the author's, six pieces of work this project does unaided, what needs other people, and when the document is fit to send. It supersedes the order of the closing list of version 5.80 and adds nothing to the record | neutral |

#### Version 5.90

| Change | Cut |
| --- | --- |
| **What passes from a donor well to its recipient is the material moved.** Fifth pass. In the one series where every well is read before it is fed, a recipient resembles its donor at 0.29, and at 0.03 once what it was handed is held fixed. The claim withdrawn in version 5.86 is restated in the narrower form that the data show: the channel is the carried material; what that material then does in the recipient is not told apart. A second property, a dye ratio, is barely shared even by sisters and fades too | against |
| **All five parts of the prediction held,** one of them on fewer plates than it assumed, because the dye was read only at the first four transfers. Seen on the way and not predicted: on the first plates of one series, resemblance two to four transfers back is about 0.2, on 72 to 124 pairs; it is absent from the other two series and from the later plates, and is recorded and not explained | neutral |

#### Version 5.89

| Change | Cut |
| --- | --- |
| **A fifth pass over the table of candidates is predicted before its data are read.** The deposit holds a reading of every well before it is fed, which is the carried material measured, and a second property, a dye's emission. They bear on the claim withdrawn in version 5.86: whether the resemblance of a recipient to its donor runs through the carried material or through something it does not see. Five predictions are recorded, with what the failure of each would mean | neutral |

#### Version 5.88

| Change | Cut |
| --- | --- |
| **One model does outlast its own material, and it is the first strong form in the table of candidates.** Fourth pass. From the constants of the paper on fuel-fed droplets, the anhydride is lost at 5.2 mM an hour whatever the pool, a molecule stays 51 to 86 minutes in the droplet phase against 9 in solution, and the material was replaced about two to three and a half times in the three hours the droplets were watched, without their number rising. A lower bound, on the assumption that every molecule of a droplet is as likely to leave as any other | for |
| **The two halves are in two different objects.** The droplets are maintained and do not divide; the vesicle populations carry a difference for one transfer and their maintenance is not measured; no natural object has either measured. The experiment the table asks for is specific: maintained droplets that also divide, with a daughter's share of its parent's difference followed for more than two divisions | neutral |

#### Version 5.87

| Change | Cut |
| --- | --- |
| **The table of candidates had been reading a weak form of each middle step as the strong one.** Third pass. Keeping a property because the material is kept is retention; keeping it while the material is replaced is maintenance, and the two are told apart by the time the property lasts over the time the material stays. Of the droplet models that read *measured* for the second step, one is retention by its own source's account, one belongs to the composition and not to an object, and one is not computed. With the second pass on the third step, no object in either repository, natural or made, holds a strong form of either step outside a living cell | against |
| **Each form alone is passed by something that is not a candidate,** a bottle, a diluted dye, a flame, a prion strain; three of those examples are this paper's own and cite nothing, and are marked so. Only the two strong forms in one object are passed by none of them. An entry rule in four parts follows and is put to the author: listed, candidate, candidate for a beginning, and independence reported beside | neutral |

#### Version 5.86

| Change | Cut |
| --- | --- |
| **A claim of version 5.85 is corrected.** It said the resemblance between wells was *explained by material carried through one transfer*. The analysis shows a difference that decays at every transfer; it does not tell carried material from an influence of old vesicles on new, which the source argues for that protocol. Struck in place. What stands: no difference between wells is stable in any series of a day's generation | against |
| **A prediction for the thirteen other series failed in all three of its parts.** Resemblance does not fall with depth in one series, run at 30 minutes a transfer, where the material may simply not have been replaced; the unfed series do not hold more memory, and *unfed* had been misread, since the source supplies new amphiphile as vesicles made beforehand; and sisters resemble each other only where wells are resuspended, which explains what version 5.85 could not, why sisters resemble each other more than the donor's reading allows | neutral |
| **A reader that took columns in order gave two series a resemblance near zero** where the label-read report gives 0.37 and 0.36; caught by that comparison, and five series are still read by position and say so | neutral |
| **A transmission below one puts a ceiling on the response to selection,** *D\* = S b / (1 - b)*, derived after the results were seen and so exploratory. For the three fed and resuspended series it gives 0.045, 0.041 and 0.099 absorbance units against an observed lead of 0.049, 0.031 and 0.070 with no trend; it does less well for the other protocols. A rule for the heredity column of the table of candidates is proposed from it and put to the author | neutral |

#### Version 5.85

| Change | Cut |
| --- | --- |
| **The one measured case of heredity outside a cell is carried material, gone at the second transfer.** In the deposited data of the vesicle selection experiment, sister wells resemble each other at 0.36 to 0.45, wells whose common ancestor lies two transfers back at 0.13, minus 0.10 and 0.05, and anything further at the level of unrelated wells. Realised heritability is 0.01 to 0.08. No row of the table of candidates, natural or model, now passes the third step | against |
| **Of the four parts of the prediction, three held and one failed.** Resemblance was predicted to be gone by the fourth transfer back and is gone by the second. The part that failed said that sisters resemble each other partly by their position on the plate: unrelated neighbours do not correlate, so they do not. Sisters resemble each other more than carriage of the donor's measured reading explains, which was not foreseen | neutral |
| The program, `analysis/vesicle_memory.py`, is an instrument that can be used on any experiment that deposits its genealogy, and gives the third step a number: the transfers a difference survives. A prediction for the thirteen other series of the same deposit is written before they are opened | neutral |

#### Version 5.84

| Change | Cut |
| --- | --- |
| **The table of candidates is taken up again, as the author asked, and its one measured cell of heredity outside a cell is put to the deposited data, with the prediction recorded first.** The spreadsheets of the vesicle selection experiment hold every transfer map, so the resemblance of two wells can be computed against the number of transfers back to their common ancestor: carried material dilutes and resemblance falls; something made again in the recipient does not. Predicted, before the files are opened: resemblance falls with every transfer back and is gone by the fourth; part of it is position on the plate; realised heritability between 0 and 0.2. What was already seen in the other manuscript is listed | neutral |

#### Version 5.83

| Change | Cut |
| --- | --- |
| **What had been said to the author in conversation and stood in no file is written down,** on the author's instruction to save all of it: when the document is fit to be sent anywhere and why it analyses too little; five analyses proposed and none started, with the order recommended; and the recommendation that the classification of candidates become the article, with this compendium as its archive. `TODO.md` also states in one place what waits for the author and what was started and stopped. The abstracts behind the first pass over the second repository's manuscript are kept, so that its list can be re-derived | neutral |

#### Version 5.82

| Change | Cut |
| --- | --- |
| **Clue 1.2 is found, on an abstract that three services did not hold.** Acetate and formate make up more than 50 to 90 percent of the dissolved organic carbon in fracture water 2.4 km down, and their isotopes suggest an abiotic synthesis; the clue says the signature *is* abiotic where the source says *suggest*, which is said and not corrected. For the two estimates of this paper that stay not compared (clues 5.1 and 5.6), the abstracts of their sources are withheld by the publisher, by four routes now recorded. Counts of the mark: found 45 to 46, not compared 4 to 3 | neutral |

#### Version 5.81

| Change | Cut |
| --- | --- |
| **The candidates of two repositories are laid on one path, and every natural one stops at the same step.** On the author's remark that some candidates would compete for a place in a classification of when organic matter is recognised as life, the objects of this repository's index and the cases of the author's second repository are tabled in Q-036 against the four steps. Formation is measured for most of the eight natural objects; a function kept through the replacement of the object's own material is measured for none; it is measured only in laboratory models, and in the best-controlled one a fresh mixture of the same composition does as well. Heredity outside a cell is measured once, in a model, for populations in wells. Nothing sustains a lineage | against |
| A first pass over the numbers of the second repository's manuscript, read at a named commit and not written to: of its numbers in cited paragraphs, 141 are in the source texts that could be read and 57 are not; the eleven best placed to be errors are the manuscript's own calculations, and no misquoted figure was found. Kept in `sources/audit/lifeform-wannabies-2026-12-01/` | neutral |
| Whether the hypothesis is made broader is put to the author in `TODO.md` with three options and their costs, and not decided | neutral |

#### Version 5.80

| Change | Cut |
| --- | --- |
| **The pass is closed on the author's word, with the central measurement's next step predicted and not run.** The fetch of the sixteen runs was started three times: once stopped by a run with a single read file, once by a shell that wrote no output for six verified files, and once stopped after nine minutes to close. Nothing is counted and the prediction of version 5.79 stands untested; what was seen before the stop, one run empty and the control's first file holding reads, is said and not recorded as a result. The driver is now a script in the repository with a self-test, and Q-001 gives the command | neutral |
| `TODO.md` ends with one list of everything left: what waits for the author, what this project can do unaided, and what is blocked | neutral |

#### Version 5.79

| Change | Cut |
| --- | --- |
| **A prediction for the next step of the central measurement is recorded before any read is fetched.** Ten zeros of the survey's table and one run each of six donors it does not list, drawn by a seeded rule, will have their reads counted. Predicted: the control holds reads; at most one of six later zeros of donor 2071 does; none of three of donor 3034 does; none of the six unlisted donors does. Written down with what each failure would overturn, the one appearance among them, and with the rule by which the bound will be restated | neutral |

#### Version 5.78

| Change | Cut |
| --- | --- |
| **A rejection made in version 5.10 was wrong and is reversed.** The abstract held under `legendre2018` was set aside as a later paper by the same group; it is the paper the entry names, Frontiers in Microbiology 10, 430, and it was the entry's year that was a year early. Clue 4.9 is found: the Pandoravirus gene repertoire remains largely without recognisable homologs, and two isolates 96 percent identical differ mostly by genes without known homologs. `ratcliff2012` is settled as the paper of 2012; its abstract holds the rapid evolution of multicellular clusters in yeast and not the 60 days, and the article is not open, so clue 8.4 stays found in part. Counts of the mark: found 44 to 45, found in part 33 to 32 | neutral |

#### Version 5.77

| Change | Cut |
| --- | --- |
| **Two clues are corrected to what their sources say.** Clue 8.5 said contagious cancers arose *at least ten times in shellfish*; it now gives its source's count, five lineages in four species of molluscs in 2016, and no source for ten was found. Clue 12.6 said two unrelated marine lineages *independently converged on genomes below 1.5 megabases*; it now says that the SAR11 clade has genomes of 1.34 megabases on average, read as streamlining in a nutrient-poor habitat, and that its source names Prochlorococcus beside it; the size for both and the independent convergence are withdrawn. Both old statements are struck and dated in place. Counts of the mark: found 43 to 44, found in part 34 to 33 | against |

#### Version 5.76

| Change | Cut |
| --- | --- |
| **Six clues found in part are found, on open full texts.** What their abstracts lacked is in the articles: over 20,000 candidate viroid-like elements and the ambivirus by name (3.5); schreibersite in a fulgurite formed in 2016 (1.3); the smallest nidovirus family at 12.7 to 15.7 kb (11.5); 240 rounds, 1,200 hours (2.5); alternative genetic codes in over 30 lineages (4.4); rates from dated samples much greater than rates from the assumption of cospeciation (10.5). Counts of the mark: found 37 to 43, found in part 40 to 34, not compared 4, none differs | neutral |
| **Two clues state a figure their source does not give.** Clue 8.5 says contagious cancers arose *at least ten times in shellfish*; its source, read in full, counts five lineages in four species of molluscs in 2016, and the clue cites nothing later. Clue 12.6 says two marine lineages converged on genomes *below 1.5 megabases*; its source gives that size for the SAR11 clade and no size for Prochlorococcus. Both stay found in part and both are corrections owed, in their own pass. Two more stay in part: basaltic glass is one of five glasses in its source (1.6), and *soon after the Earth became habitable* is this paper's inference from two dates (5.5) | against |
| Eleven open full texts are held in `sources/fulltext/`, each quotation checked against them by script; seven entries are raised to full text on the passages read, and four are left as they were | neutral |

#### Version 5.75

| Change | Cut |
| --- | --- |
| **Forty-two cited sources are open in full and have been read less far.** Asked of Europe PMC for the 125 sources cited by a clue or a register record: 51 are open in full, 9 of them already read in full; 31 are in PubMed Central under a licence that does not give the body; 34 are not there; 7 have no record and 2 no identifier. So 32 of the 81 clues cite an open full text that has not been read in full, 18 with a statement found and 14 with a statement found in part, one of them discriminating fully. The survey reads and marks nothing; it turns *full texts unread* into a list (`analysis/open_fulltext_survey.py`) | neutral |

#### Version 5.74

| Change | Cut |
| --- | --- |
| **Two more cited entries gain an identifier, and two clues move.** The paper on the ROOL RNA nanocage (Nature 2025), whose abstract says the RNA is found in bacterial and phage genomes and that its function remains largely unexplored; and the polymer vesicle paper (PNAS 2025), unassigned a version earlier because its abstract does not mention heritable variation, whose open full text says the vesicles reproduce "exhibiting a loose form of heritable variation". Clue 2.4 is found, on a full text. Clue 4.8 is found: every part of it, bacteria, phages, cages larger than the ribosome, no protein, an unexplored function, is now in a source; the clue's word *unknown* against the abstract's *largely unexplored* is said. Counts of the mark: found 35 to 37, found in part 41 to 40, not compared 5 to 4, none differs. Two entries remain without an identifier | neutral |

#### Version 5.73

| Change | Cut |
| --- | --- |
| **Three more cited entries gain an identifier and two clues move.** A web search named the polymerase-ribozyme paper (QT45, Science 2026), the stochastic self-replicators paper (JACS 2022) and the allopolyploid *Mimulus peregrinus* paper (Evolution 2015); Crossref and Europe PMC confirmed each by DOI. Clue 2.3 is found: a 45-nucleotide polymerase ribozyme synthesises its complement and a copy of itself, in two separate reactions with yields of about 0.2 percent over 72 days. Clue 2.2 is found: two different replicators emerge stochastically from a mixture. Clue 8.8 stays found in part, its polyploid plants now compared and its crayfish year still not in its abstract. Counts of the mark: found 33 to 35, found in part 42 to 41, not compared 6 to 5, none differs. Four entries remain without an identifier | neutral |

#### Version 5.72

| Change | Cut |
| --- | --- |
| **Clue 5.7 is found, on two abstracts that could have been fetched since version 5.43 and were not.** The entry for the Kipping papers carried identifiers since version 5.43 and the clue still said that neither had one. The 2020 abstract gives odds of at least 2.8 for a rapid abiogenesis from the earliest microfossils, the 2025 abstract gives 3:1 from the same evidence and 13:1 on a 4.2 Gya LUCA. Counts of the mark: found 32 to 33, not compared 7 to 6, none differs. A note in the sources README on the route that reached an open full text when Europe PMC's endpoint failed | neutral |

#### Version 5.71

| Change | Cut |
| --- | --- |
| **Clue 1.4 is found, on a full text.** The open full text of the Science Advances paper on water microdroplets, held in the repository, says that spraying water into a mixture of nitrogen, methane, carbon dioxide and ammonia gives hydrogen cyanide, glycine and uracil, and checks the uracil by tandem mass spectrometry. The abstract does not name uracil, which is why version 5.69 found the clue in part; that comparison stays in the record. Counts of the mark: found 31 to 32, found in part 43 to 42, not compared 7, none differs. Reading level of `meng2025` raised to full text, on the passages that bear on the clue and not every section | neutral |

#### Version 5.70

| Change | Cut |
| --- | --- |
| **The abstracts of the Ghafari and Kiguchi papers are compared with the three clues that cite them, and no mark moves.** Clue 10.5 stays found in part: the abstract holds the clocks' underestimate of long-term origins and a sarbecovirus ancestor nearly thirty times older than earlier estimates, and not the contrast with host co-divergence that the clue draws. Clue 4.5 stays found in part: the Inocles are giant plasmid-like elements in 74 percent of a population, and the abstract does not say they are of distinct origin. Clue 6.2 stays found in part. Reading level of both entries set to abstract. Counts of the mark unchanged: 31, 43, 7 | neutral |

#### Version 5.69

| Change | Cut |
| --- | --- |
| **Three clues that were not compared are compared, with the abstracts found in version 5.68.** Clue 2.6 is found: the abstract says that when random, non self-replicating programs are placed in an environment lacking any explicit fitness landscape, self-replicators tend to arise, and adds a counterexample the clue omits. Clue 4.8 is found in part: nanocages larger than the ribosome, assembling without proteins, in three bacterial RNAs; phages and unknown function are not in the abstract. Clue 1.4 is found in part: electrical discharge between charged droplets and carbon-nitrogen bonds in an early-atmosphere gas mixture; **uracil, which the clue names, is not in the abstract.** Counts of the statement mark, three edits in data: found 30 to 31, found in part 41 to 43, not compared 10 to 7, none differs. Reading level of `aguerayarcas2024`, `kretsch2025` and `meng2025` set to abstract | neutral |

#### Version 5.68

| Change | Cut |
| --- | --- |
| **Five of the twelve cited entries without an identifier gain one, and four held titles were paraphrases.** Computational life (arXiv, by DataCite), Ghafari and others in Current Biology, Kiguchi and others on the Inocle elements in Nature Communications, Kretsch and others on ornate RNA-only complexes in Nature, and Meng and others in Science Advances. Two were fixed by the journal locator the entry already held. The abstracts were seen and **no reading level was changed**, which is the pass that marks. One more, `katla2025`, has a candidate whose abstract says nothing of heritable variation, so is not assigned. Seven entries remain without an identifier | neutral |

#### Version 5.67

| Change | Cut |
| --- | --- |
| **A blind sheet for a second reader of the register can now be printed** (`python life.py grader`), the preparation for decision 9 of the author's list, which recommended an independent second grading in version 1.7 and never got one. It lists the 21 records with their sources and how far each was read, the four levels and four meanings of *new* read from Section 1.4 and the signatures from Supplement D.1, and leaves the grade blank; it carries none of the records' own level, novelty or statement mark, which a test with sentinel values checks and which is run on a leaking copy and required to fail. `--key` prints the authors' own grading to be read after the sheet is back. Nothing is sent to anyone, and the grading itself still needs a second person, so Figure 8 and every count derived from it remain self-assessment | neutral |

#### Version 5.66

| Change | Cut |
| --- | --- |
| **What counts as one event in Q-022 is fixed, as a proposal.** D-0034, taken by the assistant as its part and not confirmed by the author: one event is a first product used as a template for a second round, detected apart; recombination of supplied RNAs is a background, counted and reported, not an event; no rate is fixed in advance and the design must state its floor. Two results would change what the paper says, a rate above the background and a bound below the floor. A positive result is a result about a step and not about a lineage | neutral |

#### Version 5.65

| Change | Cut |
| --- | --- |
| **The 28 clues that no conjecture rests on each say why.** The author's answer to the finding of `life orphans`: yes for the clues. Each carries a `no_conjecture_because` that says what the clue is used for and why no what-if of Section 17 takes it as a premise; nothing is added to the register or the conjectures (D-0011). The validator refuses a clue in no conjecture that gives no reason and a clue in a conjecture that still gives one, and `life orphans` prints the reason under each clue. Two new cases in `tools/test_check.py`, both seen to fail. The 19 questions that unblock nothing are left as they are, the author having answered for the clues | neutral |

#### Version 5.64

| Change | Cut |
| --- | --- |
| **Step 1 of the programme can be met by the rate alone.** Read against the rates the paper holds, every clade whose sequences are not saturated is younger than 100,000 years, since a clade would fail only at a rate 179 to 1,213 times lower. The hit as Section 18.1 words it separates the clades that can be dated from those that cannot and says nothing about an origin; stated for viroid-like RNAs only, as no rate is held for obelisks or mycoviroids. A prediction recorded before any clade is assembled | against |
| **A negative at the threshold of step 2 can speak only for an origin within about two centuries.** At 40 columns and 85 percent identity a precursor held fixed is found only within 33 to 224 years of the replicon's origin at the rates held. The absence in the helper and four assemblies stays as written; for an older origin it was expected | against |
| Q-033 is left open to the measurement (decision 3); the rate model of Section 25.2 stays as a known defect, not repaired (decision 18). Neither changes the paper. The wording of the hits in Section 18.1 is not changed, being a decision of its own | neutral |

#### Version 5.63

| Change | Cut |
| --- | --- |
| **The paper now says that no bench experiment, field observation or sample collection was made for it, and that part of the physical work it leans on was inexact or wrong.** The author's instruction on decision 5: Section 19.2 and the abstract state it, naming the two specified tests that are work not done (the search for the locus of a satellite RNA, Section 18.4, and the watching of a soda-lake shore, Q-031) and the physical work of others that was retracted or mineral (D.5) or unreachable in full text (Q-021) | against |
| **Figure 4 is withdrawn.** The detectability matrix of Section 9 had no record of its 48 cells and was never drawn; its caption and placeholder are struck and dated, and the sentence that cited it now says *the classes that the methods named in this section do not register*. Figures 2 and 5 stay as missing data | against |
| **The length stays as a ceiling in Q-042** (decision 15), said in Section 15.3 with the doubt that it may be the wrong variable. A computed figure is not marked separately (decision 8): nothing changes | neutral |

#### Version 5.62

| Change | Cut |
| --- | --- |
| **Q-039 is blocked by Q-040 and Q-038 only,** and not by six questions. The author's answer to decision 14: four of the six have had a first pass and the table is made; their edges are cut in the five files, Q-042 still reaching Q-039 through Q-038. The table is not made complete by it | neutral |
| **The word *stage* is defined in Section 27.3 as a stage of the measurement programme and said not to be a step of the axis of D-0030,** the field of the index being named `stage` as well (decision 22, D-0027). Both uses stay | neutral |
| **The main text keeps its struck-through claims in place, and the decisions, threads and index of objects get no supplement** (decisions 6 and 12). Nothing changes; the 97 headings and 55 KB of those kinds stay rendered by nothing, a declared gap | neutral |

#### Version 5.61

| Change | Cut |
| --- | --- |
| **The paper now says the ladder and H0b are one reading among two, and does not choose.** The author's answer to decision 4: Section 3 gains a paragraph saying the ladder stays as the reading in which the four properties are ordered, that Figure 1 draws the reading in which they are not, and that which the evidence favours depends on Q-033, which is undecided | against |
| **The construct is stated in Section 24.7 without a conjecture.** The author's answer to decision 13: a conjunction of four links documented separately and not together, with none of the 21 records holding all four and the age missing for every one. It has no conjecture of its own, because D-0011 admits no new record while a comparison of the programme stands undone | against |
| **A mark is shown beside the grade and moves nothing in it** (decision 7), and **what was never done does not become a kind of record** (decision 11). Dated notes on D-0032, Q-030 and Q-039; the second leaves the paper without a structural guard against a third loss of the kind suffered twice, which the note says | neutral |

#### Version 5.60

| Change | Cut |
| --- | --- |
| **The base rate is zero of six closed cases and one open, and no longer zero of seven.** The author confirmed the candidate sources as the sources of Supplement D.5. On them the fourth domain in metagenomes is reopened: its only source lists three possibilities, likely uncharacterised viruses, ancient paralogs and novel cellular lineages, and resolves none, where D.5 said *resolved*. Corrected, struck and dated, in D.5, Sections 19.2 and 23.1, the abstract and Supplement F | for |
| **Supplement D.5 now names the source read for every row, and two rows are corrected.** The giant-virus row has the year of its paper, 2014 and not 2015; the HDV-ribozyme row says that the direction of descent is a postulate of its authors ("We postulate that HDV arose from the human transcriptome"), while the closure of the claim that the ribozyme had no cellular counterpart stands, since a cellular relative was found. The HDV human-origin row names four sources, none of which says the human origin was refuted | neutral |
| **The object of V12 may fail before heredity (D-0033), and V10 and V12 stay side by side.** The author's answers: keep both, separated; fold the maintained, non-reproducing object into V12 as its pre-heredity step. The abstract and Section 1 each gain a sentence saying that such a system is at the second step of the axis, a failed beginning that step two can see, not a lineage and not a claim of life, and that whether it is called alive is not answered. No new variant and no new record (D-0011 not engaged) | for |
| The register level stays written twice and checked, the author's answer to decision 23. D-0033 was made with `life new` and the answers are in the last section of `TODO.md` | neutral |

#### Version 5.59

| Change | Cut |
| --- | --- |
| The register generator that the plan of version 5.31 named, so that a record's level exists once, is put to the author as decision 23 with three options and their costs and not built: it would change 21 records whose Level sections hold struck earlier levels and the sentences that say why a level was lowered, which are evidence and are never rewritten, and the check of version 5.43 already makes the duplication fail loudly | neutral |

#### Version 5.58

| Change | Cut |
| --- | --- |
| **For the human origin of HDV, four candidate sources are found and none says it was refuted.** Wille and others (2018, ducks), Bergner and others (2021, bats, rodents and an artiodactyl; emergence of the lifestyle "unknown"), Barreat and others (2025, termites; deltaviruses coexisting with them since about 141 million years ago) and McKellar and others (2026, helpers of three virus families). Together they hold the substance of the line of Supplement D.5, deltaviruses across vertebrates and invertebrates and helpers beyond hepatitis B; the two that bear on invertebrates and on helpers are later than the years the row gives, and the closest to a refutation is an age. Marked found in part. Candidates, identified by search and not by D.5 | neutral |
| Three bibliography entries at reading level abstract (`wille2018`, `barreat2025`, `mckellar2026`); the queries and records kept as received in `sources/abstracts/hdv-2026-12-01.json` | neutral |

#### Version 5.57

| Change | Cut |
| --- | --- |
| **For the HDV ribozyme, the one candidate source found states the direction as a postulate.** The identifier of `salehiashtiani2006` was found on Crossref (Europe PMC holds it under the DOI and not under the title) and its abstract read: the CPEB3 ribozyme "is structurally and biochemically related to the human hepatitis delta virus (HDV) ribozymes", it may have evolved "as recently as 200 million years ago", and "We postulate that HDV arose from the human transcriptome." Supplement D.5 states descent from a mammalian host ribozyme as a closure; the candidate gives a relatedness and a postulate, at 70 to 90 nucleotides. Q-045 says so and that the two HDV rows of D.5 are about different claims | for |
| **Two clues are re-marked by sources whose identifiers were found, and one is annotated.** Clue 11.4 goes from found in part to **found**: the abstract of `vasas2010` says compositional genomes propagate compositional information and cannot depart from the steady state already built into the equations, both parts the clue asserts. Clue 8.1 goes from not compared to **found in part**: the abstract of `hume2019` has the fossil rail, the two localities before and after the inundation and the independent flightlessness, not the date of about 136,000 years and with Madagascar only as *most likely*. Clue 10.7 stays found in part, with the abstract of `schopf2015` now held and saying the stasis is conditional on the molecular biology, as the clue says, while naming habitat and organization beside morphology. This is the three edits of a regrading: the clue, `EXPECT.json` and the sentence of Section 19.2b, which now gives 30 found, 41 found in part and 10 not compared | neutral |
| **Nine cited entries gain a DOI and four are read as abstracts.** Three DOIs were matched exactly by title and year, six where the held title is truncated and the record's begins with it, judged by eye and said so in each entry. Twelve cited entries still have neither identifier. Record M2 carries a dated note on the abstract that is now held | neutral |

#### Version 5.56

| Change | Cut |
| --- | --- |
| The last of the instrument items, one word used for two ladders (`stage` for the steps of the index's axis, *Stages* 0 to 3 in Section 27.3), is put to the author as decision 22 with its three options and their costs and not changed, since the two ways of changing it touch the entries, the validator and the renderers, or the prose of Section 27.3 and its references | neutral |

#### Version 5.55

| Change | Cut |
| --- | --- |
| **`life new`, given a kind (question or decision), an identifier, a title and `--threads`, makes a new record that cannot leave the repository failing.** It writes the record with the fields its kind requires and the headings its renderer reads, the version of the paper as `introduced`, and a body in which every section says it is to be written; runs the validator on the sources; and removes the file if the validator fails. A retired identifier (D-0025 is one), an identifier in use and a question with no thread are refused. A clue, a register record, an entry of the index and a conjecture are not made by it: each changes a count the manuscript quotes, which is edits to the record, `EXPECT.json` and the sentence that quotes it, made by hand with the record skill. Five cases are added to `tools/test_life_set.py`, which now has sixteen checks | neutral |
| The plan's last open instrument items are closed or declared: `life set` and `life new` exist; the register level, written twice, is checked against its own section (version 5.43) and not generated; the helpers of `assemble.py` have tests of their own (version 5.51) | neutral |

#### Version 5.54

| Change | Cut |
| --- | --- |
| **For the fourth domain in metagenomes, the only candidate closing source leaves open what Supplement D.5 calls resolved.** D.5 says the case was "resolved as likely uncharacterised viruses or ancient paralogs". The abstract of the paper that searched for it says some homologs "likely come from uncharacterized viruses while others may represent ancient paralogs", and that "a third possibility is that some come from novel cellular lineages". It resolves none, and it is the paper that raised the question and not a later one that closed it. Marked `differs`, not corrected in D.5; if the case is open the base rate of *zero of seven* is zero of six closed and one open | for |
| **For GFAJ-1 and the giant viruses the candidate abstracts say what D.5 says, in part.** Erb and others and Reaves and others for GFAJ-1 (the substance, not the retraction); Yutin, Wolf and Koonin for the giant viruses (the independent acquisition of universal genes from the eukaryotic hosts, in a paper of 2014 where D.5 has 2015, and without the phrase that the topology was artefactual). Candidates, identified by search and not by D.5 | neutral |
| No candidate was found for the two HDV cases. Four bibliography entries at reading level abstract (`erb2012`, `yutin2014`, `wu2011`, and `reaves2012`, which had none); the queries and records kept as received in `sources/abstracts/d5-2026-12-01.json` | neutral |

#### Version 5.53

| Change | Cut |
| --- | --- |
| **The second run of Q-016 is counted, and the 3' excess of the first does not reproduce.** On the first mate of the paired run, 286 of 18.4 million reads carry the 3' mark and 695 the 5' control: both predictions of version 5.37 held as worded, and the ratio is 0.41, the 5' end carrying more where the first run had the 3' end carrying more (2.27). By the bar written beforehand neither run has the 3' mark standing clear of its control, and the authors' figure stays an upper bound. The tails counted are of the order of 1 to 8 in 100,000 reads at either end and their excess changes sign between library layouts, which is what a step of the library could make | neutral |
| This closes the measurement the prediction of version 5.37 set out: both runs counted, both predictions scored, neither bar met. It leaves a bound and not a finding of absence, since a rate far below 1 in 100,000 would not show against this background | neutral |

#### Version 5.52

| Change | Cut |
| --- | --- |
| **The host half of step 2 is done at the thresholds written beforehand: no candidate precursor, as predicted.** The 606 words of 16 nucleotides of the satellite's internal region, both strands, were searched in 4 of the four tobacco assemblies named in Q-046, 15,585,981,222 nucleotides, with every hit extended by the local alignment of the helper comparison. Zero candidates at 40 columns and 85 percent, or 34 of 40 ungapped. With the helper half of version 5.44 this completes the comparison that the programme named in version 2.1, except for the cultivar of the experiment, which has no assembly, and the second instance, GSE63586, which is blocked | neutral |
| The screen is `analysis/host_screen.py`, with a self-test of five constructed cases (a planted copy with 4 percent substitutions is found near its position; a genome without it has no candidate), 12 worker processes that each stream the compressed assembly, and its saved run `analysis/host-screen-results.txt` | neutral |

#### Version 5.51

| Change | Cut |
| --- | --- |
| **The helpers every output passes through have tests of their own.** `tools/test_assemble.py` runs eleven cases on constructed input, for the joining of a paragraph, a table and a list item, the natural order of identifiers, the reading of a section by its heading, the detection of a table row of the wrong width, the striking of passages for the reading edition, the two spellings of a question's opening, the cutting of a supplement, and the two marker patterns. Each function's cases are also run against a deliberately broken stand-in and must fail there: seven of seven broken copies are noticed. `tools/test_generators.py` compares what the renderers produce with the records and would not see a defect in one of these, which changes every output alike | neutral |

#### Version 5.50

| Change | Cut |
| --- | --- |
| **`life set ID FIELD VALUE` changes one existing field of one record and changes nothing if the validator fails.** It writes the change, runs the validator on the sources and, if it fails, puts the file back to the byte and prints which check disagreed. It refuses `id` and `kind`, a field the record does not have (a new field changes the shape of the record and is added by hand, with the record skill) and a statement outside the five words. Hand-editing a record is how a regrade left three places disagreeing, a level was written twice and a statement was marked on a guess; this makes the common case one that cannot leave the repository failing | neutral |
| **One third of a regrading is refused and undone, and the test found its own mistake first.** Changing the certainty of clue 3.3, which the paper counts, fails the `grades` check and the file comes back as it was. The first version of that case used clue 2.1, whose certainty the paper does not count, and the change passed, which is correct and showed that the case did not test what it said. `tools/test_life_set.py` has eleven checks, each touching a real record and restoring it whatever happens | neutral |

#### Version 5.49

| Change | Cut |
| --- | --- |
| **The count of Q-016 on the first of its two runs is made and scored against the prediction written before it.** On the single-end run SRR12047715 of PRJNA640168, 621 of 12,008,820 reads carry the 3' mark and 273 the 5' control: both predictions held as worded, the 3' mark within a factor of ten of the authors' 1 in 100,000 and the control at 44 percent of it. **By the bar written in version 5.37, a ratio above three, the 3' mark does not stand clear of the control (2.27), and the authors' figure stays an upper bound on the mark.** The paired run was downloaded and not counted | neutral |
| **There is a 3'-specific excess all the same, of about 350 reads in 8.1 million, and these data cannot say what it is.** It is far from equal rates and also below a ratio of three. Whether it is an extension in cis in the cell or a step of the 3' end of the library is the limit of the only control that public data allow; a library by another method or a spike-in would tell. Reported as descriptive, after scoring | for |
| The saved run, with the checksums of the genome and of both runs, is `analysis/cis-extension-count-results.txt` | neutral |

#### Version 5.48

| Change | Cut |
| --- | --- |
| **An outside conversation on pre-reproductive life is integrated, in the order of the skill: nothing of this repository's is overturned, one bridge is narrowed, and five of the conversation's own claims could not be found as stated.** Of 13 checkable claims, 5 are found in the abstracts, 2 in part, 3 not found (a pair of papers by Luisi of 2016 and 2022, a study of 2022 on aggregates destroyed by pumps and nets, a review of 2026 on agnostic biosignatures), 1 not compared, 1 found in this repository and 1 agreed by the same absence. The claim on which its definitional argument rests, that reproduction is a consequence and not a condition of life, is among those not found | neutral |
| **The bridge from autopoiesis is narrowed.** The abstracts held say that the tradition is "not a theory about the origin of life" and that autopoiesis "alone is only a necessary, but not sufficient, condition for life". It is an argument to be made and not a result to be cited. The author's idea, systems at a stage classified as non-living because the classification presumes reproduction, is steps one and two of the axis of D-0030 documented and step three not, and the track's FM-005 already states it as a working hypothesis | neutral |
| **What it adds.** The autopoiesis tradition, new to the repository; survivorship as a reason a failed system is invisible by construction; the time for which an object keeps its organisation under turnover as the quantity that separates maintenance from lineage, added to Q-032 as a step; a literature audit of which routine sampling steps destroy a fragile object, added to Q-005 as a step; one decision for the author, item 21, put as a choice between three options; and seven sources read as abstracts, one raised from title to abstract (`ivan2026`, which names a signature to seek in experimental systems) | for |
| Nothing enters the register, the clues or the conjectures: D-0011 says no new record while a comparison named in the programme stands undone, and two do. The scores out of ten given by the other assistant are not carried | neutral |

#### Version 5.47

| Change | Cut |
| --- | --- |
| The report given to the author at the end of versions 5.33 to 5.46 is entered in `TODO.md`: what each version did, what it overturned, what is unfinished and which data would move the work. Nothing in it is new; it is the stage's own record in one place, so that it can be resumed from the file and not from a conversation | neutral |

#### Version 5.46

| Change | Cut |
| --- | --- |
| **The measurement of Q-016 was started and is not finished, and the record says so.** The prediction (version 5.37) and the counting script (version 5.39) are committed. The script was run on the single-end run SRR12047715 of PRJNA640168 and had not finished after 27 minutes; timed on 42,000 reads it needs about 450 seconds per million, so 12 million reads take about 90 minutes and the paired run, 18 million reads of 83 nucleotides, longer. No count is entered and none is reported. The reads and the genome are in a scratch directory that does not survive this session | neutral |
| A section at the end of `TODO.md` lists the data and texts that only the author can supply and what each would move, in order, so that the work can be resumed from them | neutral |

#### Version 5.45

| Change | Cut |
| --- | --- |
| **The choices that need the author are put together once, with their options and costs, and the top of `TODO.md` that stood thirty-two versions out of date is superseded.** Twenty-two items marked `[decide]` were spread through the file; the last section now holds them as twenty numbered choices in four groups, with what happens if each is left as it stands and the order in which one settles another. None is taken. The old heading, "What is open now (version 5.12)", is struck and dated, not deleted, and a new one says where the live state is read: `life work`, `life blocked`, `life statements`, `build.py --check` | neutral |

#### Version 5.44

| Change | Cut |
| --- | --- |
| **The helper-virus half of step 2 is done: no candidate precursor, as predicted.** The 318 internal positions of the satellite deposited as DQ975201.1 compared on both strands with the three genomic RNAs of its helper, CMV-Fny, at the thresholds written in Q-046 before the run: no local alignment of 40 columns at 85 percent, no ungapped window of 40 with 34 identical, best alignments of 13 to 31 columns scoring 18 to 24, which is what chance gives. The programme had named this comparison since version 2.1. It does not touch the host half, which has not been run, nor a short similarity at the ends that the prediction said was to be expected | neutral |
| The three records of the helper are archived in `analysis/data/` beside the five of Section 23.1, and the script, with a self-test of six constructed cases of which one was seen to fail first, is in the analysis guide | neutral |

#### Version 5.43

| Change | Cut |
| --- | --- |
| **The agreement of every DOI with its entry is now a check and not a script run once.** In version 5.27 a script compared the DOIs of the bibliography with Europe PMC and nothing kept it true; the next entry could join the title of one publication to the DOI of another, as `hou2024` did. The record Europe PMC returns for each of the 166 DOIs was taken on 1 December 2026, 157 of them answered, and kept as received in `sources/abstracts/doi-check-2026-12-01.json`. The validator compares every entry with it offline: a year within one of the record's, a title that shares most of its words with the record's, and no two entries on one DOI unless one says it is the other's. **158 DOIs agree and none disagrees**, so the pass of 5.27 had not missed one. Three negative cases, built on a real entry, are seen to fail | neutral |
| **The level of a register record is written twice, and the validator now says when the two differ.** The field and the head of the `## Level` section diverged four times, R2 the last, which carried 3 in its field until version 5.21 while its section said 2-3. All 21 records agree now; putting R2 back is seen to fail | neutral |
| **Six cited entries that had no identifier have one, and four that had no title have one.** `biebricher1986`, `kipping2020`, `kipping2025`, `lancaster2010`, `lezzhov2022` and `ratcliff2012` were found by title, accepted only where the normalised title and the year agreed with the entry's. `chao1994`, `jenkins2000`, `ivan2026` and `karl1989` have their titles from the Europe PMC record of their PMID or DOI. Twenty-one cited entries still have neither a DOI nor a PMID, and the search for them said how it failed | neutral |
| `CLAUDE.md` and the `record` skill say what is true: the statement mark covers clues, register records and index entries, and the numbers of three sections are listed in `manuscript/NUMBERS.json` | neutral |

#### Version 5.42

| Change | Cut |
| --- | --- |
| **No object of the register has the conjunction of the four links documented, and the missing link is the same for every one.** The first table of Q-039 sets the 21 records against the four links of the invisibility route with *none* where the repository holds nothing and no cell inferred. Link 4, an age inherited from the group, is documented for 0 of 21: no record has an age in circulation with its calibration chain held here, and the first pass of Q-044 found that the paper's own record holds one pair of ages, for a lineage that is not in the register. Link 1 is taken as true, as the question itself says, and is not counted | against |
| **For the viroids, the nearest row, the filing documents an absence.** The catalogue files them into two families of their own and, from 2019 on, into no realm (Q-037, Q-043). The route's third link needs a group whose age could be inherited; above their families there is none, and the filing the viroids received is not the filing that would pass them an age. Links 2 and 3 are documented for four records each, link 2 for three of them because the object is itself a structural family | against |
| The table was made before the six questions that block Q-039 are closed, and says so. It does not say that the conjunction cannot be satisfied or that any object is recent: a diverged member of an old group satisfies every link as easily as a beginning. The candidates of the index at formation or maintenance have not been tabled | neutral |

#### Version 5.41

| Change | Cut |
| --- | --- |
| **No abstract found says that a structure of the length of a viroid was recovered twice, and none gives a length for a structure recovered by independent selections.** Six queries to Europe PMC for the words that would describe a floor for Q-042 returned six works, four of them bearing on it and read as abstracts. The independent recoveries they report are of short motifs: an internal loop recovered in the selections of 11 whose random tracts were 22 to 90 nucleotides, and a pseudoknot with 14 conserved base pairs, whose total length is not stated. This is an absence of an answer in abstracts, with its queries, and not a result in the literature | neutral |
| **A threshold in length does not capture how easily a structure is reached.** The hammerhead is the most common self-cleaving structure in a random sample, and the HDV ribozyme, at a similar size, is called a rare event by the authors of a selection from its own pool: "just because a self-cleaving RNA motif is small does not imply that it occurs easily". The abundance of a motif in random sequence differs between motifs of one size and, for one motif, with the length of the random tract, 20- to 40-fold. Whether Q-042's quantity should be a length or an abundance is a reformulation and goes to `TODO.md` as a decision | against |
| **The selection of the HDV ribozyme points toward descent for the case where length could have mattered.** Q-045's first pass noted that the closure of the HDV ribozyme by a relative rests on 70 to 90 nucleotides and that its power depends on a floor not yet measured. An abstract now says the structure has a low probability of appearing, which supports the closure by descent and does not settle it | against |
| Three bibliography entries at reading level abstract; the six queries, their hits and every record kept as received in `sources/abstracts/q042-2026-12-01.json` | neutral |

#### Version 5.40

| Change | Cut |
| --- | --- |
| **The two reports the first pass of Q-027 knew only by their titles are read, as abstracts, and the count of twelve has its zero.** `lopezaguilar2013` found run-off transcripts "longer-than-expected" with a 3'-terminal hairpin and proposed the RNA-dependent activity of T7 RNA polymerase, an anomaly traced to a template; `sarcar2018` describes an activity that adds specific ribonucleotides to recessed 3' ends and calls it editing, which is something else than copying. Four reports recognised as copying, four met as an anomaly, four read as something else, **and none an origin that went unrecognised**, between 1973 and 2018 | neutral |
| **The literature of the byproduct does not say that it is copied again, and does not know how long it is.** Of 26 records, 23 distinct works, a scan of the abstracts for *replicat* finds no match and for *amplif* one, on a designed replicon; the four that bear most on it say that dsRNA is 0.1 to 0.5 percent of transcribed RNA, that one of its two kinds arises from 3' extension of the run-off product, that the RNA-dependent activity "extends the complementary region formed by self-pairing", and that "the sizes of dsRNA byproducts are largely unknown". The measurement Q-027 needs is the one the people who handle the material say is not made. It does not show that none can be copied again | neutral |
| Two bibliography entries at reading level abstract; the two abstracts and the 26 records of the query kept as received in `sources/abstracts/q027-second-2026-12-01.json`. Only four of the 26 were read through; the rest were scanned for words, and the pass says so | neutral |

#### Version 5.39

| Change | Cut |
| --- | --- |
| **The table Q-044 asks for cannot be built from the paper's record.** The seven clues of Line 10 give one lineage with both an assumed and a measured age, the tuberculosis bacterium, 70,000 years against less than 6,000 and 2,190 to 4,501, which is 12 to 32 times; one ratio of rates, ten or more; and no row with a calibration chain followed to its anchor. Both ages are molecular estimates | neutral |
| **The one pair of ages points the other way for the lentiviruses.** The abstract of `aiewsakun2016`, which clue 10.5 cites, says that standard analyses calibrated on dated samples made the lentiviruses very young where other evidence makes them millions of years old, and attributes it to rates that depend on the timescale. The dated-sample age is the biased one there, against the reading in clue 10.5. A ratio of an assumed age to a measured age does not say which is wrong | against |
| **The base rate "zero of seven" rests, for five of the seven, on one line each of Supplement D.5.** No source for the closure of GFAJ-1, the fourth-domain claim from giant viruses, the fourth domain in metagenomes, the human origin of HDV or the HDV ribozyme is held here at a level that contains it. Two, the nanobacteria and the satellite RNA, can be checked here and distinguish descent from convergence; one, the fourth domain in metagenomes, closed on the word *likely*; one, the HDV ribozyme, closed at a length of 70 to 90 nucleotides whose power depends on the floor of Q-042, which has not been measured. The paper's sentence is not moved, and how much of it is checked is said | against |
| Both questions are filled as far as the repository's own records go and say in each cell what it rests on. No new source was read for either; the finding is what the record is made of | neutral |
| The counting script of Q-016, `analysis/cis_extension_count.py`, is committed here with its self-test of nine constructed cases and its row in the analysis guide, as the instrument the prediction of version 5.37 specified. It had been run on the real reads when it was committed, and the result is in the next version | neutral |

#### Version 5.38

| Change | Cut |
| --- | --- |
| **Section 21.1 called filing practically irreversible, and placements are withdrawn.** Species that had a taxon at a rank and had none in the next release of the virus catalogue number 33 at the realm in 2019 (the viroids and one deltavirus), 106 at the order and 57 at the family in 2021, and 56 at the family in 2024; at the family the unplaced set went from 19 species in 2020 to 2,078 in 2021. A catalogue that withdraws placements can correct the error this line says it cannot. Section 21 now says so. Why each was withdrawn is in the proposals, which were not read | against |
| **The unplaced set does not empty with work.** Species with no realm rose from 438 in 2019 to 636 in 2023 while the list grew, and fell only when a revision made taxa for them (485 in 2024, 173 placed). At the realm, in every pair from 2019 to 2020 on except 2023 to 2024, 97 to 100 percent of the followed species with no realm still had none. The reading that unplaced means not yet placed, which Q-043 named as the outcome that would cut against the paper, is not what the lists show | for |
| **Viroids are thirty-four times over-represented among the species with no realm, and are not the main residue.** 45 of 520 in 2025, 8.65 percent, against 0.26 percent of the list. Two families whose names mark them as satellites hold 226 of the 520, and the largest single group is the Baculoviridae with 104. The last block of the report, by family, was added after the predictions were scored and is descriptive | neutral |
| **All four predictions written in version 5.37 failed as worded.** The set is not stable in every pair (16 pairs and ranks fall below 90 percent); the share at the realm fell gradually between revisions while the count rose; the viroids unplaced at the realm in 2025 number 45 and not 33, the 33 being the number removed in 2019; and small replicators are 5.6 to 9.3 percent of the unplaced and not under 5. Two held in a weaker form. The prediction was in the record before the report was run, and the result is in the main text | neutral |
| `analysis/ictv_revisions.py` gains `--unplaced DIR`, which prints the report of Q-043 and leaves the saved run of Q-037 as it was; its self-test runs eleven constructed cases, four of them new, and the run is saved in `analysis/ictv-revisions/results-unplaced.txt` | neutral |

#### Version 5.37

| Change | Cut |
| --- | --- |
| **Two predictions are written down before the measurements that test them.** Q-043 gets definitions fixed in advance, of *unplaced*, of *followed* and of *small replicator*, and four predictions about the unplaced set of the virus catalogue; Q-016 gets the count it will make on the public reads of PRJNA640168, a control and the limit of that control, and two predictions with what each outcome would mean. Nothing else is in this version, so that the commit with the prediction precedes the commits with the results, which is the third obligation of the negative record and the one the history of this project says it has broken by moving criteria after the result | neutral |
| What had been seen before the Q-043 prediction was written is said in it: the totals of events per rank in the saved run of Q-037, and not the unplaced set. For Q-016 only metadata was read, the run list and the size of each run | neutral |

#### Version 5.36

| Change | Cut |
| --- | --- |
| **The graph of questions had a cycle, and nothing reported it.** Q-001, the central question of the paper, was blocked by Q-017, and Q-017 by Q-001. With Q-007 and Q-010, which wait on Q-001, they were absent from the work order `life blocked` prints, which showed the cycle as a word and went on; the validator did not mention it. The edge from Q-017 to Q-001 was the wrong one, because Q-017's first step needs paired data and not Q-001's answer, and it is cut and the reason written in Q-017. The validator now refuses a cycle and names it, `life blocked` and the validator read one function, and putting the edge back is seen to fail | neutral |
| **Read from both sides, Q-001 waits on six questions and not two.** The work order used only `blocked_by`, and Q-013, Q-018, Q-029 and Q-030 declare `blocks: [Q-001]` without Q-001 declaring it back. The edge is one edge, said from either end, and the six are now the prerequisites it shows. Whether it really waits on all six is not decided here | neutral |
| **Three steps of the search programme had no question.** Step 2, the precursor search for the satellite RNA of 2009, now has Q-046; step 1, dating, has Q-047; step 6, the census of doubled core systems, has Q-048. Each says why no existing question holds it. Steps 3, 5 and 7 are held only in part, and `TODO.md` says what each lacks, without new identifiers | neutral |
| **Step 2's thresholds and prediction are written before the comparison was looked at.** A local alignment of 40 nucleotides at 85 percent identity, against the three RNAs of the helper CMV-Fny, whose GenBank headers were read on 1 December 2026, and against four tobacco assemblies; the prediction is that there is none. Section 23.1 found 306 of 318 internal positions identical to a known satellite, so a hit would be a statement about the family and not about this appearance. The comparison itself was not run | neutral |
| **A feasibility probe of the host genome failed, and how is recorded.** NCBI's BLAST service on the whole-genome-shotgun database restricted to tobacco, asked with a decoy of random nucleotides so that the test could not see the result, stayed in the state WAITING for 617 seconds and was abandoned. None of the assemblies is named for Ky 14, the cultivar of the experiment, so an absence in them is an absence in another cultivar | neutral |
| **Step 1's hit may not discriminate.** A rate as fast as the within-host rates the paper cites may make nearly any clade that can still be aligned younger than 100,000 years, so the criterion would be met by a rate and not by an origin. Q-047 records this as a worry and not as a result, since it depends on whether a within-host rate may be applied to a lineage | neutral |

#### Version 5.35

| Change | Cut |
| --- | --- |
| **Section 25.2 describes an experiment that was not done as described.** It says the same ribosomal marker was followed in natural water, in a tenth of that water and in artificial water. The open full text of Endo et al. 2025, retrieved for this pass, says the seawater was diluted with artificial seawater to 50% and to 1%, so the first treatment is half-strength natural water and the second is one hundredth, not a tenth; that what was followed was purified *E. coli* ribosomes added to every bottle, not a native free marker; and that the bottles were incubated for 24 hours. The three half-lives themselves, 5.72, 18.71 and 30.70 h, are in its Table 1. Marked `differs`, not corrected | against |
| **Section 9.1's table of survival over seven days extrapolates from a measurement at one day.** Each half-life is derived from the ratio of concentrations after 24 hours (0.055, 0.412 and 0.590 for the three treatments), so the seven-day column takes a single exponential to seven times the time that was measured, and the shortfall of about 4 x 10^9 that the section draws from it rests on that. The section does not say so. It is the sentence that says the published searches could not have worked for a transient product, and it is a numerical consequence of an extrapolation. Marked found in part, not corrected | against |
| **Three figures Section 25.2 gives as measured are not what it says.** The 138 and 57 pM of dissolved ATP are the audit's own division of an areal pool by a layer 100 m thick; the 0.48 µM of extracellular ATP is from a reactor for the biological removal of phosphorus, which the audit says does not establish a value for a natural marine biofilm; and the tens of picomolar of free nucleosides hold for adenosine only. The section opens the paragraph with "The factors now have measured values, for the first time in this paper" | against |
| **The third place D-0032 named is marked: the numbers in the paper's own sentences.** `manuscript/NUMBERS.json` lists 18 numbers in three sections, 3.5, 9.1 and 25.2, each with where it comes from, whether it was read here or by the audit, and whether it was found in the text held: 11 found, 5 found in part, 1 differs, 1 not found. Section 19.2c renders it. **It is not a list of every number in the paper and a check cannot make it one:** the validator holds that every listed number stands in the section it names, and does not catch a number added to the prose and left out of the file, which 19.2c says | neutral |
| The audit read the sources of ten of the 18, and this repository holds the audit and not the sources, so *found* for those means that the audit says it. Five were compared with a full text held here, that of Endo et al. 2025, which is open access and is kept as passages with the abstract as received in `sources/abstracts/numbers-2026-12-01.json`; three were compared with abstracts already held. Section 3.5's sentence of tens to hundreds of years for a generation time stands above the note that says the abstract does not give it, and is marked not found | neutral |
| The mark is carried to a fourth object that is not a record: a check `numbers`, a renderer, a marker `<!-- numbers -->`, seven negative cases seen to fail, 233 comparisons added and two demonstrations that a listing losing a number or showing a different state is noticed. The new tables of Section 19.2c, Supplement D.9 and Supplement K.1 were printed and their pages looked at: none is cut off | neutral |

#### Version 5.34

| Change | Cut |
| --- | --- |
| **Every entry of the index of objects now says whether the statement written in it is in the source it names.** D-0032 reached the clues in version 5.24 and the register in 5.33; this is the third kind. Of 52 entries the statement is found for 26, found in part for 8 and not compared for 18. The 18 are the entries known here only from a register record, which quote nothing, and the validator refuses any other state for them, as it refuses *not compared* for an entry placed on a step. The mark follows the step in the table of Supplement K, and K.1 lists every entry not found in full | neutral |
| **Eight entries are found in part, and each says where; none is corrected here.** The atlas's sentence for Nanoarchaeum, "Established archaeal ancestry and reproduction make this a control, absent extraordinary additional evidence of an independent origin.", is quoted up to "a control" and closed with a full stop, which makes the control firmer than the atlas does (ENT-028). An atlas phrase is attached to a list the atlas does not give it (ENT-002); one word is changed, estimated to reported, in a doubling time (ENT-029); a symbol is written as words inside quotation marks (ENT-038); a translation is given as a quotation (ENT-046); three entries describe a setting or a model in words the track does not use (ENT-045, ENT-047, ENT-048). The one with a direction is ENT-028: correcting it keeps open what the entry closed | neutral |
| **The rule written in the plan, that an entry is unassessed exactly when it is not compared, was wrong.** Seven of the 25 unassessed entries quote the atlas or the track and can be compared, and are: six are found and one is found in part. What decides whether an entry can be compared is whether it names a source, an `atlas:` or `fm:` alias, and not the step it holds | neutral |
| **The first comparison of the quotations was case-sensitive and reported nine as not found.** Six were the atlas's words with the first letter lowered by the entry, which is a change of print and not of wording; three were real, the truncation of ENT-028, the paraphrase of ENT-038 and the translation of ENT-046. The notes quote the source in its own case and say where an entry lowers a letter. The atlas was extracted twice, with its layout kept and in plain reading order, and a quotation has to be in one of them | neutral |
| *Found* here means that the atlas or the track says it, and both are secondary to the papers they name. Several of the sentences the entries quote are the atlas's downgrade criteria, the conditions under which a case would be retired, and four entries give one as the atlas's verdict (ENT-025, ENT-027, ENT-028, ENT-029). The atlas states in its own README that nothing in it is entered as evidence, and K.1 says this again where the count is | neutral |
| The mark is one mechanism for three kinds: `atoms.statement_tally(kind)`, `render_statements(kind)`, the marker `<!-- statements: kind=K -->` and the `statement` check, which for an entry asks for an alias that names a source, in place of a citation. Six negative cases on the index are seen to fail, and a renderer that drops the mark from the Step cell is noticed | neutral |

#### Version 5.33

| Change | Cut |
| --- | --- |
| **Every register record now says whether its level and its signatures were found in what was read of its source.** D-0032 made the rule general, on the author's instruction of 1 December 2026, and version 5.24 applied it to the clues alone. Of 21 records the statement is found for 5, found in part for 11, differs for 1, not found for 1 and not compared for 3. The three that are not compared are the three that cite no source and could be nothing else. The mark follows the Level cell of the register wherever the statement was not found in full, and Supplement D.9 lists them | neutral |
| **Record P2 says that no replicative host is demonstrated for ambiviruses, and the abstract of its own source reports that they replicate in fungi.** The paper is titled "Hybrids of RNA viruses and viroid-like elements replicate in fungi" and its abstract says that "fungal ambiviruses are viroid-like elements that undergo rolling circle replication and encode their own viral RdRp". Marked `differs`. It is not corrected here: the full text is closed to this machine, and the pass that marks does not correct | against |
| **Record R1, viroids, cites one source, a review of their origin, which holds none of the record's size or level.** Marked `not found`. What the review supports is the record's novelty, undetermined: "My analysis reveals no unequivocal evidence for an ancient origin of viroids". The statements of size and of level need a source that gives them | against |
| **Record R2 gives 150 to 700 bp, and the abstract of its source gives long terminal repeats of about 350 bp around a variable region of 600 to 1000 bp.** The record does not say whether it means the element or the circular RNA, and no abstract held gives a size for the circle, so it is marked found in part and the size is flagged and not decided | neutral |
| Twelve abstracts that were missing were retrieved from the Europe PMC open API and are kept as received in `sources/abstracts/register-2026-12-01.json`. Four reading levels are raised from search extract to abstract on that reading, and `lancaster2010`, which had none, is given one. The abstract of `salehiashtiani2006` was not found by its title, and record M2 says so | neutral |
| **Version 5.32 declared that the `Note` of a record and of a conjecture was read by a renderer, and neither is.** Eighteen notes of the register, 7,741 characters, and one of conjecture W21 are rendered by nothing. The table in `tools/atoms.py` now says so, which is the declared gap that version 5.32 made for decisions, threads and entities, and not a silence | neutral |
| The mark is one mechanism for two kinds. `atoms.statement_tally(kind)`, one renderer that takes a kind, one marker `<!-- statements: kind=K -->` and one check that carries the same five words and the same rule, that a statement other than `not compared` needs a source read as far as a search extract. Five negative cases on the register are seen to fail, 142 comparisons are added, and a renderer that drops the mark from the Level cell and a listing that loses a record are both noticed | neutral |

#### Version 5.32

| Change | Cut |
| --- | --- |
| **Section 22 had been dropping the sections that say what would close a question, for the twelve questions that have a discussion, and it had been dropping the opening of the other seventeen altogether.** The renderer was `if discussion: ... else: ...`, so an entry that had a discussion gave that and nothing else: what would close Q1, the central question of the paper, stood in its record and in no output. Measured from the built paper: 36 sections, 7,374 characters. Found by the design of this pass, not by any check, and the test written to see it fails 82 times on the old renderer | against |
| **Twenty-five of 45 question files held 103,322 characters under headings that reached neither the paper nor the supplements**: the five dated measurement sections of Q-001, which hold five corrections of one count, the openings of seventeen questions, and the notes. CLAUDE.md had named this defect, a silent loss, and nothing checked for it. The records are now rendered, whole and in order, in a new Supplement L, and Section 22 gives each entry its opening and the three sections that say where it stands | against |
| **The validator refuses a heading that no renderer reads.** `atoms.SECTIONS` is the one table of where each section of each kind comes out; the check `sections` fails on a heading it does not name and on a kind it does not describe, naming the file. Four ways of breaking it are seen to fail. Questions are rendered whole by design, so no question heading can be unread. Decisions, threads and entities are declared as rendered by nothing, 97 headings and 55 KB of them, which is a gap said in one place and not a silence | neutral |
| The row count that checks every clue, conjecture and register record was rendered once now ignores the text of the questions, which may carry tables of their own: a row of one whose first cell was L3 would have been counted as a register record and failed the build with a message about the register | neutral |
| Four lines of question records brought to a shape every renderer reads whole: Q-039's opening, spelt with extra words in its heading, and three `###` lines inside `##` sections of Q-001 and Q-027, now bold text. A renderer must not rewrite a line of a record, because the generator test compares each rendered block with the record's own | neutral |
| The main text grows from 121 pages to 142, the supplements from 32 to 103 and the whole from 180 to 275, and every table still fits the page. The pages of Section 22 and Supplement L were looked at: a table of Q-001, its struck figures and its headings print as written | neutral |

#### Version 5.31

| Change | Cut |
| --- | --- |
| **Clue 6.6, one of the nine that discriminate, asserted two things its source does not say, and the source made its full text open.** It says that genome pipelines reject assemblies lacking expected marker genes and set aside sequences with no database match. The paper is a standards paper, not a pipeline: it grades an assembly into four tiers and everything less complete "should be reported as 'low-quality drafts'", so **nothing is rejected**; and its decontamination tools "remove contaminant sequences from query genomes based on user-defined contaminant databases", which keys on matching a database and not on failing to match one. Both halves struck, the clue rewritten to the source's own words, and its reading under the hypothesis narrowed: a hereditary entity that is not a cell has no rRNA genes and no tRNAs, so this framework cannot grade it rather than removing it | against |
| **Clue 6.6 regraded from C2 to C1, which takes the discriminating clues from nine to eight.** The corrected observation, that standards for cell genomes grade by cell markers, is predicted by both views; what they predict differently is whether the archives under-represent what falls outside the framework, and that is power 1. Line 6 now carries two of the eight, not three of the nine, and the counts follow in Sections 1.5, 9.1, 19.1, 19.2, 19.2b, in W13, in the brief and in the repository's own description of itself | against |
| **Clue 12.3 was right and our mark on it was wrong.** Version 5.24 marked it `not found` against the abstract of `fontana1998`, because `schuster1994`, which carries the three properties the clue states, had no identifier and no text of it was held. Found by its title, its abstract holds all three in its own words. The entry gains its DOI and its reading level. **This is the second such case after clue 6.3 in version 5.26, and both for the same reason: the source read was not the source cited** | for |
| **Clue 4.2 states as an observation what its source presents as a scenario**, that the replication genes defining viral realms have no counterparts in cells. Narrowed to the source's own words. Clue 6.3's second half, that most of the species found were already in public databases, is in the abstract of the paper it cites and is struck; clue 8.8's date of 1995 is in no text held and says so where it stands | against |
| **No clue now differs from its source or asserts what is absent from it.** Of 81 the statement is found for 29, found in part for 41 and not compared for 11. That is the first version in which none does, and it took seven versions after the marking of 5.24 | neutral |
| A pass that compares every figure a clue quotes with the text held of its sources is written down as `analysis/clue_numbers.py`, with eight constructed cases and a saved run. A pass of this kind was run in version 5.11, found that most clues quoting figures quote one that is in no abstract held, and its output was left in a scratch directory and lost. The saved run: 35 of 81 clues quote a figure, and 22 of those quote at least one that is in no text held | neutral |
| **One error of this pass, caught before anything was committed.** Its first attempt at clue 6.3 replaced the struck half with a sentence quoted from the preprint's abstract, which is the very error version 5.26 corrected in that clue. The script that checks each quotation against the text it names caught it | against |

#### Version 5.30

| Change | Cut |
| --- | --- |
| **The route by which a recent beginning would be invisible is a conjunction of four claims, and this project had been arguing them one at a time.** The author asked on 1 December 2026 for the thesis to be extended as a construct of questions in branches. It is built as twenty questions in four branches and one check, of which thirteen were already here: the molecules are shared but their use may not be, the form would be familiar, the filing would be wrong, the age would be inherited. Q-039 is the keystone and holds the map: is there **one object** for which all four links are documented at once? Stated as a conjunction the route is falsifiable, which no single link is | neutral |
| **Two measurements the programme has named since version 2.2 had no question holding them**, so nothing scheduled them and nothing recorded what they would cost: the convergence threshold, the longest structure recoverable twice from independent random pools (step 9, W15, now Q-042), and assumed age against measured age with each calibration chain (step 4, W6, now Q-044). Both can fail against the paper, and Q-042's likelier outcome does: a threshold well below 400 nucleotides would take the first two links away from every object this paper holds | against |
| **Q-045 asks the question the author's hypothesis implies about this paper's own strongest evidence against itself.** Of seven candidates closed historically, none resolved in favour of a separate origin. If likeness can be arrived at twice, a closure that found a relative would close a convergent case the same way. The expected answer is that the number holds, and the question is recorded so that it cannot be used to explain the record away: a closure stands until something specific overturns it | neutral |
| Q-040 and Q-041 enter the author's own addition, that all organisms share RNA and DNA: the material is shared and may be forced by chemistry, while the use of it, the code and the ribosome, is not. Clue 4.3 is the paper's own best case for it, one molecule taken up twice with two unrelated machines, inside a descent nobody disputes. Q-041 asks the detection question about the one concession the paper makes most completely, that every variant code examined derives from the standard one: a code with no standard assignments has no reference to be compared against | neutral |
| Q-043 comes from a result of version 5.29 that nobody predicted: the catalogue does not file the viroids wrongly, it declines to file them. Is being unplaced a property of the object or of the effort spent on it, and does the unplaced set empty? If it empties steadily, Section 21's argument from empty categories is weaker than it reads | neutral |
| Seven identifiers added in one version, which Q-030 records as this project's standing defect: the records have grown faster than the evidence for ten versions. Each new question says why no existing question covers it, and two of the seven close a gap between the programme and the question graph rather than widening anything | neutral |

#### Version 5.29

| Change | Cut |
| --- | --- |
| **The catalogue of viruses, asked directly, has only ever found that it joined too much at its highest rank.** Q-037, raised by the author on 1 December 2026 and answered from the twelve master species lists of 2015 to 2025, with a prediction written before any list was opened. Above the genus, revisions divide 49 taxa and join 17. At the rank of realm two were divided and none joined: nine species left Varidnaviria for a new realm in the list of 2024, and Monodnaviria was divided four ways in the list of 2025. Three of the four parts of the prediction held; the first failed, by one union | neutral |
| **Nothing of this reaches the small replicators the paper relies on, and one line in the run cuts against the paper.** The catalogue does not over-join viroids: in the list of 2018b the 32 viroid species and the one *Deltavirus* species were placed in Riboviria, and in the list of 2019 all 33 were taken out of it and given no realm, which they still have not. The divisions at the realm are of DNA viruses, whose separate lineages the standard view already explains by separate recruitments of cellular genes | against |
| **Clue 4.1 was compared with its source for the first time.** Of its four assertions the list holds two: ten realms, and three made in it by dividing one. It does not hold that no ancestry is established between realms, which is this paper's reading of the framework, nor that the divided realm's kingdoms proved unrelated, which is in a proposal nobody read. The list is entered as read in full; `ictv2026`, which the clue had cited alone, carries no reading level | against |
| The rate at which placements are reopened, which Q-002 has recorded since version 2.3 as something nobody appears to report: 1.27 percent of virus species a release change placement above the genus, from 0 to 2.53 percent. Q-002's step is answered for viruses and left open for the other codes | neutral |
| Q-038 raised, and it can fail either way: inside a group joined by a shared form, is the members' likeness nested, as descent leaves it, or flat, as convergence would? Nested likeness would withdraw this paper's own reading of a recurring form as a recurring origin, in clues 12.1, 12.2 and 12.7 | neutral |

#### Version 5.28

| Change | Cut |
| --- | --- |
| **The parser of the bibliography dropped the last field of every entry, for as long as it has existed.** That was the annotation of 187 entries and the full citation of 49, so the rendered list of references gave those 49 by title alone, without authors, year or journal. It was found because a title written in version 5.27 did not come back. No count changed: no entry ends with its reading level. The conventions said the annotation was a field *which no tool yet parses*, which was true for a reason nobody had seen. Fixed, with a comparison that counts the fields from the file by a pattern of its own, seen to fail on the old parser with 240 fields dropped, and one that checks every rendered line against its entry's citation | against |

#### Version 5.27

| Change | Cut |
| --- | --- |
| **Five bibliography entries carried a title that is not the title of the paper**, though the conventions say a title not in hand is left out and never invented. Two of them were read in full: `deoliveiramartins2016`, recorded as *Infinite-branch limits and permutation-based tests of common ancestry*, is *Infinitely long branches and an informal test of common ancestry*, and `endo2025`, recorded as *Cell-free RNA in seawater*, is about extracellular ribosomal RNA. The others are `hadland2025`, `cohen2024` and `tutolo2024`. Each title is now the one in the record held for the entry's DOI, and the old one is kept in its annotation | against |
| Three titles were cut short or had the journal's name run into them, and 21 entries had no title; all now carry the title of the record held for their DOI. Five entries remain without one | neutral |
| The test that found them was run for the possibility that `hou2024` was not alone: for 151 DOIs held at Europe PMC, journal and year agree with every entry. It could not have caught `hou2024` itself, and it is a script run once, not a check | neutral |

#### Version 5.26

| Change | Cut |
| --- | --- |
| **Three clues corrected to the figures of their own source's abstract**, the first corrections owed by the marking of version 5.24. Clue 1.6: RNA chains averaging 100 to 300 nucleotides, not 100 to 200, found in version 5.10 and left eleven versions. Clue 8.8: a finch lineage isolated within three generations, not two. Clue 11.5 and Section 3.4: the largest RNA genomes known reach 64 kilobases, not 41.1, which was the largest before the survey the sentence cites. Each struck and dated where it stood | against |
| **One mark of version 5.24 was wrong, and the clue it marked was right.** Clue 6.3 had been compared with the abstract of a preprint, which gives 180,571 species, because its bibliography entry recorded the preprint's title and DOI beside the published paper's journal and pages. The paper's own abstract gives the clue's 161,979. The entry is corrected and the clue is found in part. One error in 81 comparisons, of the kind the comparison exists to catch | for |
| No clue now differs from its source. Three are still not found in it, and those need full texts | neutral |

#### Version 5.25

| Change | Cut |
| --- | --- |
| **The first step toward an RNA that can be copied was on laboratory benches for decades and filed as something else; no origin that went unrecognised was found among those reports.** Q-027's first pass, from the full text of a paper already held and seven abstracts: ten reports between 1973 and 2018 of RNA made on RNA by a polymerase whose work is to copy DNA. Three were read at the time as tailing or as a switch of templates, three were met as an anomaly and traced to a template, four were called replication by their own authors. The challenge the question tests holds in its weaker form and fails in its stronger | mixed |
| **Inside a living cell the first step is about a hundred thousand times rarer than in a test tube, on the only two figures there are.** Beside a DNA template, 88 percent of full-length transcripts carried an extension made on the transcript itself; in published data from wild-type E. coli, reads with the mark of such an extension were about 1 in 100,000. The authors infer that the extension is suppressed inside cells and name the Gre factors. Q-016 gains the figures, the candidate and a step that needs public data only. The two figures were not measured to be compared, and the second is an upper bound on a mark | against |
| The route from extension to a replicating RNA was put forward by enzymologists in 1994, in the last sentence of an abstract, thirty years before Section 27 of this paper | neutral |
| Five works entered in the bibliography and one completed, each read as an abstract; the reading of the 2025 paper's Introduction by the outside review of version 5.18 is checked and holds. One discrepancy carried: that paper calls the product of 1973 repetitive, and the abstract of 1973 calls it nonrepetitive | neutral |

#### Version 5.24

| Change | Cut |
| --- | --- |
| **A reading level was being read as a check of the clue, and it is not one.** Every clue now carries a field saying whether its own statement was found in what was read of its source, and says under its own heading what it was compared with and what was missing. In every clue table the source is followed by a mark where the statement was not found in full; Section 19.2b renders the count and the list; `life statements` prints it. The validator requires the field, and six ways of breaking it have been seen to fail. D-0032, on the author's instruction of 1 December 2026 that everything of the kind be marked and go on being marked | neutral |
| **Four clues say something that the abstract of their own source contradicts.** 1.6: 100 to 200 nucleotides against 100 to 300, known since version 5.10. 6.3: 161,979 species against 180,571 in the version of the work whose abstract is held. 8.8: two generations against three. 11.5: 41.1 kb as the largest RNA genome known, where the same abstract reports one of 64 kb. Two of the four carry certainty A. Marked and not corrected | against |
| **Three clues assert what the abstract of their source does not contain**: 4.2, 12.3 and 6.6, which is one of the nine that discriminate. Marked and not corrected | against |
| **Thirty-five clues hold a figure or a detail that is not in what was read, and twelve were never compared with any text.** Of 81 the statement is found for 27; of the nine that discriminate, for four | against |
| Twenty-seven statements were found in what was read, among them clue 4.3 and clues 7.1 to 7.4 against abstracts retrieved for the purpose. Found means the words are in the text read, which for most is an abstract, and not that the source is right | neutral |
| Nineteen records retrieved from Europe PMC and kept, eighteen of them abstracts. Three reading levels raised to abstract on the reading: `biebricher1996`, `prusiner1982`, `vasas2015` | neutral |
| The choice of *an evidence layer*, open in the working list since version 3.8, is taken in its smallest form and for the clues only. Register records, the index of objects and the figures in the manuscript's own sentences carry no such mark, and the working list says so | neutral |

#### Version 5.23

| Change | Cut |
| --- | --- |
| **An outside assessment of seven claims in the author's own words overturned nothing the paper claims.** It was written by another assistant without sight of this repository, and most of what it asks for was already a question here. Kept as `sources/audit/assessment-2026-12-01-seven-claims.md` and sorted point by point in the index beside it. The author asked for the gaps whose closing would establish the claims and then for all of them to be added; no gap establishes a claim, and the entries below say where a measurement could | neutral |
| **Clue 11.6 and Section 3.5 give an interval between cell divisions that the source's abstract does not contain.** *Divide once in tens to hundreds of years* is this record's wording; the abstract of the source, which is the level it was read at, says growth is orders of magnitude slower than in culture and gives no interval. Marked in both and not struck, because the figure is not shown wrong, only not shown: seven routes to the full text failed and are recorded in the entry. A neighbouring study gives such times as turnover from a model, not as cells seen to divide | against |
| **Sections 2.5 and 10.3 gave the criticism of the formal test of common ancestry without the published reply to it.** Section 2.5 said that any such test ends up measuring sequence similarity. The author of the test replied that for real proteins it is nested phylogenetic structure that decides it. Marked in both sections from the abstract of the reply. Neither section used the test as support, and neither does now | against |
| **Rare reproduction is open only where loss is slower still.** A unit has to outlast the wait between its copies, so the rate of loss in a setting limits how rarely anything there can copy itself. The three half-lives this project holds are of hours, and it holds none for any setting where slow copying could be proposed. A step and a dated section in Q-033; nothing is computed yet | against |
| **Q-005's count cannot show what the claims about slow or unfinished reproduction need.** Its figure is for the translationally active fraction, and what translates has a ribosome, so the count measures established cells that sequencing misses and not a system without the common machinery. A caveat, and a step for the same count on a label that does not presuppose translation | against |
| Five further gaps entered as steps on questions that exist, with no new identifier: the transition named before an object is called a precursor, and what would tell three kinds of slowness apart, with a first proposal marked unchecked (Q-036); the control that separates being eaten from a changed chemistry (Q-009); whether a polymer of another kind is eaten at all (Q-006); mineral assemblies of living form as the negative for shape (Q-031) | neutral |
| Eleven works the assessment uses are entered in the bibliography and read as abstracts against what it says of them. Nine support it. Two support the substance and not the figures, which stay the assessment's and unchecked. One of its citations is misplaced, and its verdict does not rest on it | neutral |
| **The index of audits did not list the review of version 5.18**, so the brief of versions 5.21 and 5.22 said of it *nothing done with it* while the same file said what had been done. Listed | against |

#### Version 5.22

| Change | Cut |
| --- | --- |
| **Three of the six missing figures are drawn**: 3 (search effort), 6 (five fates) and 7 (the programme). Each reads its numbers, headings or steps from the sentences of Sections 8.1, 16 and 18.1 that state them, and the script stops when one has moved. Figure 3 marks the effort of each published search from the exposure script beside the assumed laboratory total and the crust | neutral |
| **Three are not, and the paper now says so where each stands.** Figure 2 needs the table of 50 rates that was not carried into this document set; Figure 5 needs seven counts of which the clues hold three; Figure 4 is a judgement of 48 cells no record of which exists. A placeholder that said *embedded content* told the reader a figure was there. None was invented | against |
| **A reading edition**, `build/paper-reading.*`: the paper and supplements with the struck passages left out and Supplement H not included, generated and checked like the other outputs, and never to be cited. It says so in its first paragraph, and that a passage mostly about its own correction reads there as a fragment | neutral |
| The paragraph of Section 4.2 that carried three struck figures in the middle of its sentences is set as a list of each figure struck and what overturned it, so that it survives omission | neutral |
| **The PDF is printed in parts**: main text, supplements, revision history, beside the whole and the reading edition. The history was 28 of 179 pages | neutral |
| **A clue is set as a card, not a row of seven cells**, in the page and its prints. The Markdown tables are unchanged and are what the tests read | neutral |

#### Version 5.21

| Change | Cut |
| --- | --- |
| **An outside review read version 5.18 in full, recomputed its arithmetic and regraded all 81 clues from the tables, and found no error in either.** What it found was prose and fields that had left the records. Kept as `sources/audit/review-2026-12-01-v5.18.md` | neutral |
| **Section 19.1 said the nine discriminating clues were seven A, one B and one C**, thirteen versions after clue 6.6 went from B to C. Struck. The note inside Figure 8 said the same and is now computed from the clues | against |
| **Supplement H opened with a count of 47 rows, 12 against and 6 for**, typed at version 2.3, and told the reader to weigh the authors' judgement by it. Struck; the count is printed by the brief and is not typed there again | against |
| **Record R2 held level 3 in its field while its own text had said 2-3 since version 2.0.** The fourth record on which a level field and the prose beside it parted. Corrected to 2-3 | against |
| Supplement D.5 said three of six where Section 19.2 says three of seven. Struck and corrected | against |
| The brief counted a superseded decision among those in force. It counts them apart now | against |
| **The table at the head of the references lost 27 entries, 13 of them full texts**, because two reading levels were each spelt two ways and the table knew one. The sentence above it said every entry had a level; 50 have none. One spelling in the data, a validator that rejects another, a table that counts every level present | against |
| Two works stood under two keys each, with two reading levels. The later key now names the entry to cite, and the validator rejects two unmarked entries with one title. Both additions to the validator have been seen to fail | against |
| `vasas2015` was dated 2015 and is 2012 | against |
| The page now holds its two figures and its bibliography inside it. Sent on its own it showed neither | neutral |
| The companion's five records at the third meaning are three candidates, one control and one record at level 2, and the companion says so beside its table | against |
| Left open and listed in the working list: 27 entries without a title, two works cited and not listed, one further year, three clues that name a journal for a source | neutral |

#### Version 5.20

| Change | Cut |
| --- | --- |
| **The return and one loss recorded in versions 5.16 to 5.18 were neither.** Reads counted in three more runs found nine fragments in the zero they both rested on; that donor carried the element in all three of its samples. Corrected: one appearance in 68.6 donor-years at risk and two losses, each resting on a zero counted in the reads and found empty | against |
| **The figure is written as an upper bound and no longer as a rate**: at most 0.081 per donor-year at 95 percent, from one event. An outside review of version 5.18, received the same day, pointed out that a number which had fallen at every check was being quoted with a central value in three files | against |
| The prediction written in version 5.18 before those read files were opened held in both of its parts | neutral |
| The paragraph of Section 4.2 that carried three corrections one inside another is set out again: the present figure in plain words, and the three superseded ones struck beside it with their versions. Nothing struck was removed | neutral |
| Six of the fifteen zeros in the survey's table are examined and three held reads. A resumed download gave a file of the right size and a wrong checksum five times in six; every file used was fetched whole and checked | neutral |

#### Version 5.19

| Change | Cut |
| --- | --- |
| **The register table was broken in every output, and nothing checked it.** Two records hold a table inside their own text on the level they were lowered to. The table was built by pouring each record's whole section into a cell, so those two rows had 18 and 26 cells under a header of 6. On a screen the table scrolled sideways; on paper it ran as a narrow strip for some thirty pages. A cell now holds the first paragraph and the rest is set out below the table, where the two tables inside it are tables. The build fails on any table with a row that differs from its header, and that has been seen to fail | against |
| **The print rule of version 5.18.1 set narrow columns one letter to a line.** It was added to stop tables being cut off and was checked only by measuring that nothing overflowed. Found by looking at the pages, which 5.18.1 had not done. Corrected, and the convention that a print is looked at before it is called good is written down | against |
| **Six figures the paper refers to do not exist.** Where Figures 2 to 7 would stand the manuscript holds a placeholder and a caption, and the placeholders printed their own markup. They print as bracketed notes now. The working list said three figures needed amending; it is six to be drawn | against |
| The page gains a list of contents and named headings; the PDF gains page numbers, a running title and bookmarks. 155 pages, where the first print had 228 and the second 188 | neutral |
| Figure 8: a mark too small to hold its number carried it above, on the rule of the row before, where it read as that row's. The number now stands at the mark's right | neutral |

#### Version 5.18.1

| Change | Cut |
| --- | --- |
| **The paper can be printed.** `python build.py --pdf` prints the built page and the companion to PDF with a browser already installed. Nothing is installed for it, and the PDFs are neither tracked nor checked, because a PDF carries the moment it was made | neutral |
| **The first print cut the register table of Supplement D off at the edge of the paper.** On a screen a wide table scrolls sideways and on paper it cannot. Laid out at paper width, one table of 128 was wider than the page by 1,422 px; the page now carries print rules and none is. The tool measures this before it prints and refuses a page on which anything would be cut off, and that refusal has been seen on a page with the rules removed | neutral |

#### Version 5.18

| Change | Cut |
| --- | --- |
| **One of the two first detections was not one.** Counting the reads in the run itself found two fragments of the element in the sample before it, which the survey's table gives as zero. The element rose some twentyfold in that donor in eleven days from below what the table records; it did not arrive. Corrected: two appearances in 68.9 donor-years at risk, 0.029 per donor-year (0.004 to 0.105), one of them a first detection | against |
| **The prediction written in version 5.16 before any read file was opened failed for one run of four.** Both controls held and one earlier sample is empty as predicted; the other was predicted empty and is not. The failure criterion did not name its unit, which is recorded as a defect | against |
| The other first detection stands and is the one appearance whose earlier absence has been checked in the reads: none in 10.4 million, then eleven fragments in 4.9 million | neutral |
| The cross-check of version 5.16 pointed at the wrong donor. It doubted the zeros of one donor and cleared those of another, and the reads say the opposite of the two samples tested | against |
| Of the fifteen zeros in the survey's table three are now examined and two held reads. The remaining return and all three losses rest on unexamined zeros, and the next test is written in Q-001 with its prediction | neutral |

#### Version 5.17

| Change | Cut |
| --- | --- |
| **One appearance and one loss recorded in version 5.16 were neither.** A sample the survey's table gives as zero has reads of the element in the survey's own variant file, at 27 of 59 called sites. Corrected: three appearances and three losses in 69.0 donor-years at risk, 0.043 per donor-year (0.009 to 0.127). The two first detections and their rate are unchanged | against |
| The count part of the prediction of version 5.15 held after all: it said zero to three, and the corrected count is three. Its main part, that the public data could not support the depth condition, stays failed | neutral |
| A zero in the survey's table is now shown not to be a count of zero, where version 5.16 could only suspect it. The other fourteen zeros are untested, and the test that would settle the two the first detections rest on is the one already written in Q-001 | against |
| The deposit's small archive of working files holds names and no content: 5,867 files of zero bytes and one with content. The files that would say which runs were searched are among the empty ones, and the route is recorded | neutral |

#### Version 5.16

| Change | Cut |
| --- | --- |
| **The first measurement this project has run from public data.** For one named RNA element in one cohort of 104 donors, a first detection against a prior sample deep enough to have shown it occurs four times in 69.2 donor-years at risk, two of them in donors never positive before: 0.058 per donor-year (0.016 to 0.148), or 0.029 (0.004 to 0.104) for first detections alone. It is a rate of showing up in a host, by arrival, bloom or stray read, and not of origin; it is the baseline a claim of a new appearance has to beat | neutral |
| **The prediction written before looking failed in its main part.** It said the public deposit could not support the depth condition. Joined to the archive's run table it can. On the count it said zero to three and the definition gives four | against |
| **The definition written beforehand had two defects**, found by running it: it did not separate a first detection from a return after a gap, and its depth condition is undefined for a donor never positive. Both are recorded with what was done instead, labelled as done afterwards | against |
| The first run of the script reported seven appearances; three were gaps in the survey's table read as zeros. Caught before anything was recorded, and the four runs concerned are now excluded as unknown | neutral |
| **A zero in the survey's table is not shown to be zero reads.** The deposit's per-donor summary is not reproduced by its per-sample sheet, and for one of the two first detections it implies more reads than the one positive sample holds. The test that would settle it, counting reads in four runs, is stated in Q-001 with a prediction dated before any read file is opened | against |
| Section 4.2 said of the rate of appearance from repeat sampling that *the measurement has never been made*, and Section 19 said the same. Struck in the first and narrowed in the second: made once, for one element named in advance, which is a baseline of arrival and not the quantity either sentence asks for | neutral |

#### Version 5.15

| Change | Cut |
| --- | --- |
| **The author's reading of Q-034 is recorded: integration, and more than one case.** The two kinds of cell as lines that developed apart and joined, with clue 8.3 as later cases of the same step. Recorded beside it: the partners were separate lineages and not separate beginnings, so the question reaches the third meaning of *new* and no further | neutral |
| **Q-035 is raised from the author's thought that genes may form commonly.** The half of that thought which reads the small share of DNA in common with other kingdoms as a sign of separate beginnings is contradicted by what the paper already holds on genes without detectable relatives, and the question says so. The other half, that new genes arise from sequence that was not a gene, is a lead for a measured rate | against |
| **Q-036 is raised from the author's question about the successor of a gel.** It lays the objects of the index side by side as counterparts, not made by a lineage against living, step by step. On the present records the chain breaks between maintenance and heredity | neutral |
| **Q-001 has its event defined and a dated prediction, before any table is opened.** An appearance is a first detection in a donor against a calibrated prior negative, which is not an origin. The prediction is zero to three qualifying appearances and, more likely still, that the public tables cannot support the depth condition at all | neutral |

#### Version 5.14

| Change | Cut |
| --- | --- |
| **The generators have tests of their own.** `tools/test_generators.py` reads each rendered table back and compares it with the records cell by cell: grades and strengths of the 81 clues, levels of the register, steps, roles and aliases of the 52 objects, the sums of the novelty and provenance tables, the handover list, the open-questions file, the rendered bibliography and the computed lines of the brief. It swaps two columns of one renderer in memory and confirms that the comparison notices. Until now a renderer that was consistently wrong would have passed every check | neutral |
| The sentence of Supplement K that counts candidates beyond formation is bound to the entries through `manuscript/EXPECT.json`, with a negative case. The brief's compiler stops with a message when a wording it depends on is missing, instead of writing "version unknown". The commit gate can be installed as a git hook with one command and is installed in this checkout | neutral |

#### Version 5.13.1

| Change | Cut |
| --- | --- |
| **Version 5.13 was tagged and pushed with the commit gate's own test failing, two paths of eight.** The command chain piped the test into a filter, which hid its exit code; the same class of error as version 5.1.1, one rule later. The cause of the failure was real: the test rebuilt with `--quick`, which leaves the HTML page alone, and the build check extended in 5.13 now compares that page. The test uses full builds, `build.py` says what `--quick` leaves stale, and all eight paths pass. The tag was not moved | against |
| `CLAUDE.md` gains the rule: a test whose result gates a commit is not piped through a filter; its exit code is what is tested | neutral |

#### Version 5.13

| Change | Cut |
| --- | --- |
| **The check that the committed build matches the sources did not check four of the generated files.** It listed the brief and never regenerated it, and it left out the rendered bibliography, the page and the figures, so a stale copy of any of them passed. Found when the author asked whether the build framework is complete, by altering each output and running the check. It now reruns all five generators and compares every generated file; three negative cases cover it, 41 in all | against |
| Four limits of the framework are recorded in `TODO.md` and not repaired: the commit gate is a Claude Code hook only, four generators have no tests of their own, counts in prose are bound for three kinds of record only, and the brief's compiler reads three things by their English wording | neutral |

#### Version 5.12

A closing pass before further work: no new source and no new record.

| Change | Cut |
| --- | --- |
| **Section 19.2a said that not one clue rests on a source read in full, and its table said "read in full: 0", after both had stopped being true in version 5.8.** The table was typed by hand in version 3.8. It is now labelled as the state of that version, the two present-tense sentences are struck through, and the current distribution is rendered from the records at each build | against |
| The same sentence stood in `CLAUDE.md`, the README and the working list, and is corrected in each. The README's counts from `life orphans` are marked as the figures of the version that found them | against |
| `TODO.md` had grown fourteen dated sections, several superseded by later ones. It now opens with one list of what is open, and the dated sections are marked as a log in which the later holds | neutral |

#### Version 5.11

| Change | Cut |
| --- | --- |
| **Q-034 is raised**: whether prokaryotes and eukaryotes are two rungs, and in which sense. As a limit on heredity, the ladder of Section 3, they are on the same rung. As a step of integration, the third meaning of *new*, the eukaryotic cell is a different one, reached inside one lineage. Either way it concerns the second or third meaning and cannot count toward the paper's claim. Status proposed; the first step is the author saying which reading he means | neutral |
| A further pass on the sources was begun in this version and stopped part-way by the model's safeguards. What it had found and not yet recorded is listed in `TODO.md`, so that it is not mistaken for work done | neutral |

#### Version 5.10

| Change | Cut |
| --- | --- |
| **Clue 10.1 is confirmed against the full text**, and the mark of version 5.9 calling its wording unverified is withdrawn. Diener 2016 says, word for word, that his analysis "reveals no unequivocal evidence for an ancient origin of viroids" and suggests they "may have evolved de novo more recently". Two page fetches had failed; the Europe PMC open API returned the article | for |
| The same route reached the hot-spring Obelisk paper, which confirms a figure quoted in register record P1, and the full abstracts behind clues 6.5 and 10.1. "All tested viruses" in clue 6.5 is not in its abstract and stays marked | neutral |
| **64 sources under the weaker clues gain a reading level of abstract.** A sixty-fifth match was a later paper by the same group and was rejected on reading its abstract. The abstracts are kept in `sources/abstracts/` as received. Only their openings were read against the clues, and each annotation says so; this is a recorded minimum, not a verification. 21 entries were not found or returned a record of the wrong year and stay without a level | neutral |
| **Clue 1.6 disagrees with its source's abstract**: the clue says RNA chains of 100 to 200 nucleotides, the abstract says they average 100 to 300. Marked in the clue and not corrected | against |
| A lead from the author, that prokaryotes and eukaryotes may be two rungs, is recorded in `TODO.md` with what the records already hold on it; it is not entered as a conjecture in this pass | neutral |

#### Version 5.9

| Change | Cut |
| --- | --- |
| **Three discriminating clues carried words their sources, as read, do not carry, and now say so in the observation itself.** Clue 10.1 on what Diener concluded, clue 9.1 on the depth, the worm and the count of one cell, clue 6.5 on "all tested viruses". Each is marked unverified with what was actually read. No grade changes, because the unread text may contain them | against |
| **A register record that cites no source must now say why**, as a clue already had to. R3, R4 and R5 carry the reason, each after recorded attempts; the validator refuses a record without one. Before this, a record that could not be sourced and one nobody had tried to source were indistinguishable | neutral |
| **The 30 entered three times in panel 6B of the FM-006 workbook is the length of the run.** No G8N14G8 trace falls below the threshold in its 61 readings, and the Methods give a 30-minute run, so the three values are right-censored. Computed from the workbook; the authors do not state it. FM-Q20's step is checked | neutral |
| **The abstract says what the index of objects shows**: nothing is documented beyond formation except fossils and one heritable state of an existing cell, and nothing is documented crossing from one step to the next. The fourteen lines remain the spine of the paper; the abstract is not reorganised by step. Decided under the author's general approval | against |
| The term *origin* was searched for a second definition outside Section 4.3 and none was found | neutral |

#### Version 5.8.1

| Change | Cut |
| --- | --- |
| Version 5.6.3 narrowed the upgrade test of Section 5 and in doing so wrote "a replicator", the noun D-0016 withdrew from the paper's claims. Struck through; the sentence now says replication competence | against |
| Two last retrievals failed and are recorded in the bibliography: Gago 2009 by two routes, and the hot-spring Obelisk paper, which has no reading level and leaves the structural figures of register record P1 unverified here. `TODO.md` ends with one table of what cannot be closed from this machine and what would close each item | neutral |

#### Version 5.8

| Change | Cut |
| --- | --- |
| **Clue 6.6 is regraded from B2 to C2: its source, read to its Table 1, does not support it.** The clue says genome pipelines reject assemblies lacking marker genes and set aside sequences with no database match. The standard cited in version 5.6.1 sets quality tiers by marker genes and rejects nothing; nothing read supports the second half at all. The nine discriminating clues are now seven A2 and two C2 | against |
| **A statement of version 5.4.4 about the FM-006 workbook was wrong.** It said the unequal numbers of unlabelled rows showed the readings follow no common clock. The paper's Methods, read in full, give a 30-minute run at 30-second intervals, 61 readings, which is what seven of nine traces hold. The English execution's "30 min" is supported by the paper, though not by the file. Struck through in the track's README | against |
| **Sources were read where they could be reached.** Seven of the nine discriminating clues now rest on a source read beyond a search extract, three of them on a full text and four on an abstract; clue 3.3's wording, unconfirmed in 5.6.4, is in the preprint's abstract word for word. Two attempts on Diener 2016 failed and clue 10.1 stays unconfirmed; the depth and the worm of clue 9.1 are not in the abstract and the article is closed. Every reading was through a page-fetching tool with a text cut-off, and each annotation says how far it got | neutral |
| **D-0031 states what shows propagation in a closed sample**, replacing the test withdrawn by D-0029: turnover measured, samples of different history compared under common conditions, the transfer interval varied, the criterion written beforehand. Harder than what it replaces, and no dataset known to this project meets it | against |
| The index of objects is rendered into the supplements as Supplement K, from the entries, with the finding it carries. The certainty of clues 6.1 and 6.4 is settled by the definition already in Section 1: certainty grades the observation. Register record P5 gains a source, read in part; R4 and R5 record a second failed attempt each | neutral |

#### Version 5.7.1

| Change | Cut |
| --- | --- |
| **The first review against the rule of one definition per term found one defect.** What level 4 requires is defined by the test of Section 4.3, and two places restated it as it stood before that test gained its fourth part: register record L1 and a comment in the validator. Both now point to the section. The review was bounded and says which terms it did not reach | against |
| One collision is recorded and left: "stage" names the three stages of the measurement track in Section 27 and is also the field for a step of the axis in the index of objects | neutral |
| An attempt to find which times the unlabelled readings of the FM-006 workbook correspond to failed and is recorded with its query in FM-Q20. It needs the paper's Methods or the instrument export | neutral |

#### Version 5.7

| Change | Cut |
| --- | --- |
| **The axis of the hypothesis is set at four steps: formation, maintenance, heredity, lineage** (D-0030), the sequence the atlas states and the integration plan recommended. Taken under the author's general approval, not chosen by him from the plan's options, and recorded as such | neutral |
| **Twenty-three of the 52 indexed objects are placed on a step, each on a quoted statement of its source, and four are marked not applicable**; the result cuts against the hypothesis. Twelve are at lineage, every one a known organism, a known replicator or a fossil of one; eight are at formation; two at maintenance; one at heredity, a heritable state of an existing cell. The only candidates beyond formation are that state and two fossils of extinct organisms, and nothing is documented crossing from one step to the next | against |
| Twenty-five objects stay unassessed: eighteen known only from the register, whose levels are deliberately not mapped onto the axis, and seven whose source calls the matter disputed. Each entry says why | neutral |
| The validator accepts only the six stage values and refuses a stage that has no basis written in the entry. The brief gains a generated table of objects by step. The manuscript's narrative is not rewritten around the axis: that restates the paper's claim, which is Q-029 and the author's | neutral |

#### Version 5.6.4

| Change | Cut |
| --- | --- |
| **Nine sources under the discriminating clues have a recorded reading level, and it is the lowest that is honest: search extract.** Before this, seven of the nine clues that carry the argument rested on sources with no reading level at all. None of the nine sources was read; each annotation quotes what the extract supports | neutral |
| **Three wordings in discriminating clues were not confirmed by the extracts.** Clue 10.1 says Diener found no unequivocal evidence of ancient origin and suggested a recent de novo origin; the extract supports only that he no longer regards viroids as primordial fossils. Clue 3.3 says obelisks have no sequence or structural similarity to any known agent; the extract does not carry those words. Clue 9.1 says the cell came from a worm at 1,240 m; not in the extract. None is regraded: an extract that lacks a sentence does not show the paper lacks it. Recorded in `TODO.md` as needing the full text | against |
| For clue 4.3, graded as undisputed, a later review calls the cited paper's argument contested. Recorded, not regraded | against |

#### Version 5.6.3

| Change | Cut |
| --- | --- |
| **The upgrade test of Section 5 is narrowed, and with it the only operational form the S2 falsifier had there** (D-0029). It asked for a replicator in a closed natural sample that persists through serial transfer. An audit held unintegrated since version 4.4 shows that in a bistable chemical model with no heredity in it, a state reads high through any number of transfers fixed in advance and then collapses, with the critical interval computed and checked by a second method. Persistence through serial transfer is necessary and never sufficient. Step 14 of Section 18 is narrowed the same way | against |
| **What replaces the criterion is not decided.** The audit names what carries more information than a run of readings; adopting any of it is a separate decision, put to the author in `TODO.md`. Until then the programme has no stated sufficient test for propagation in a closed sample | against |
| The audit is marked integrated in `sources/audit/README.md`, twelve versions after it arrived. Two prior works it names enter the bibliography as secondary sources, without titles, because the audit gave none. Its remark that the vesicle workbooks could not be downloaded is recorded as out of date | neutral |

#### Version 5.6.2

| Change | Cut |
| --- | --- |
| **Five of the nine register records that cited nothing now cite a source**: M2 (two papers on HDV-like and CPEB3 ribozymes), M3 (the papers naming twister, pistol and hatchet), P3 and P4 (one 2026 preprint), and X1 (an entry already in the bibliography whose title names the entity). No level, signature or novelty changed | neutral |
| **The new sources are weak and say so.** Every one is a search extract. P3 and P4 rest on a single preprint whose title and authors are not in hand, and the term "betaviroid-like" was found in no other source. None of the sources addresses its record's kill criterion | against |
| **Four records still cite nothing**, and each now records the attempt in its own file, with the query used: P5, R4, R5 and R3. For R4 the search found a different, shorter grapevine RNA and nothing under the record's name | against |

#### Version 5.6.1

| Change | Cut |
| --- | --- |
| **Clues 6.1, 6.4 and 6.6 cite a publication each**, where they had carried certainty A or B with no source. Two of them, 6.1 and 6.6, are among the nine discriminating clues. No grade changed. The sources: a paper on mirror-image PCR for the strict chiral specificity of polymerases, Prusiner 1982 for the prion's discovery through disease, and the MIMAG standard for judging assemblies by marker genes | neutral |
| **All three were reached as search extracts, not read, and one clue is only half sourced.** Nothing cited supports the second half of 6.6, that sequences with no database match are set aside. In 6.1 and 6.4 the source supports the observation and not the inference drawn from it. Recorded in the annotations and in `TODO.md`, because a citation added to keep a grade is exactly where this project has overstated before | against |

#### Version 5.6

| Change | Cut |
| --- | --- |
| **The integration begun in version 5.1 is complete under D-0024: all five of its end-state conditions hold.** The validator covers the merged directories (5.1.1); the two executions of FM-006 are compared and their differences settled against the workbook (5.4.4); one index of objects exists (5.5); and, in this version, the language and the rule on definitions are decided | neutral |
| **D-0026: the repository is in English**, with two stated exceptions kept in Polish on purpose: the originals of the functional-memory track, each with an English version beside it, and `sources/`, kept as received. The decision also records the rule the last two versions paid for: list a directory before declaring that a file has no English version | neutral |
| **D-0027: one definition per term, one meaning per identifier, no glossary.** An `identifiers` check refuses an identifier carried by two records, a file not named after its identifier, and the retired `D-0025`. Before it, a duplicate identifier would have silently replaced its twin in every tool. Two negative cases; 36 in all. The rule on definitions itself is a convention no tool can check, and the decision says so | neutral |
| `CLAUDE.md` and the README describe `entities/` and the two rules | neutral |

#### Version 5.5.1

| Change | Cut |
| --- | --- |
| Version 5.5 recorded that the atlas's original Polish edition was missing and that the index covered the English edition only. The author states the English edition is the same atlas in English. Struck through and dated in `sources/atlas/README.md` and D-0028 | neutral |

#### Version 5.5

| Change | Cut |
| --- | --- |
| **The research atlas is in the repository**, `sources/atlas/ATLAS.pdf`, English edition 0.2, received from the author on 1 December 2026 and kept as received. It names nineteen cases and three controls and says of itself that no case documents a confirmed independent origin. Nothing in it is entered as evidence | neutral |
| **One index of objects** (D-0028): `entities/` has 52 entries with 58 namespaced aliases. Five objects are named in two collections and now have one entry: the atlas's cases 04, 05 and 08 are the register's P1, R2 and G1; its case 02 is the track's K02; its control K1 is the track's C01. A bare `K1`, which meant three different things, no longer names an object in the index | neutral |
| The `entities` check verifies that each alias is claimed once and uses a known namespace, that every register record and every atlas case has an entry, and that every `stage` is `unassessed`, since the axis of the hypothesis is not decided. Four negative cases; 34 in all | neutral |
| The integration plan's fields `register` and `track` are not used, because each would repeat a fact the aliases hold; D-0028 says so. Decision numbers D-0026 and D-0027 are left for the drafts on language and definitions put to the author | neutral |
| Condition 2 of D-0024 is closed. Three of five hold; the remaining two need the author | neutral |

#### Version 5.4.8

| Change | Cut |
| --- | --- |
| **Version 5.4.1 translated three READMEs that already had English versions.** The `experiments/`, `candidates/` and `overlooked-evidence/` directories of the functional-memory track each hold a `README-EN.md`, the English version of the Polish `README.md` beside it, written on the track's own branch. Translating the Polish files in place made a second English copy of each and removed the Polish originals from the tree. The originals are restored as they stood at version 5.4, and the 5.4.1 row is struck through. The same mistake as the one corrected in 5.4.2: a claim that a file had no English version, made without listing its directory | against |

#### Version 5.4.7

| Change | Cut |
| --- | --- |
| Clues 6.1, 6.4 and 6.6 carry certainty A or B with no source and a stated source of "this paper's own reasoning", which is the definition of C. Not regraded here: put to the author in `TODO.md` as a `[decide]` between citing a source, lowering to C, and leaving the inconsistency stated, with the cost of each | neutral |

#### Version 5.4.6

| Change | Cut |
| --- | --- |
| **Q-024's body still claimed the test refuted in version 4.0.** Its "Where it stands" called it the only test influx cannot imitate, and its status line said `proposed`; the field said `answered`, which is right, since the question was settled as posed and a conditioned test remains. Both struck through and dated | against |
| **Q-021 gave L4 a level it lost in version 3.6**, and kept a table row saying the 1997 experiment supplied a rate after version 4.0 found it gives a frequency only. Both struck through and dated | against |
| Clue 11.1 cited Li et al. 2010 in its text and not in its fields. `li2010` was already in the bibliography; it is added to `cites` and `sources`. No grade changes | neutral |

#### Version 5.4.5

| Change | Cut |
| --- | --- |
| Six mechanical defects found while translating are fixed, one edit each: the `entity` field of L3 cut off mid-word; headings of D-0020 to D-0024 shorter than their `title` fields, now identical as in every earlier decision; a second Steps section in Q-029 repeating two steps of the first, so they were counted twice; Q-026 dating its own split to 3.8 when the history shows 3.6; Q-030 pointing at "the first paragraph" of `CLAUDE.md` and giving counts without their date; Q-032 calling Q-028 closed when it is answered. Old wording struck through and dated where it was a claim | neutral |
| The count of question steps falls by two, because Q-029's repeated steps are now counted once | neutral |

#### Version 5.4.4

| Change | Cut |
| --- | --- |
| **The Polish execution of FM-006 said panel 6A ends at 20 minutes, and it does not.** Read cell by cell, sheet `Figure 6 ` of the Machatzke workbook has 41 time-labelled readings to 20 min and then further readings with no time label: 20 in most columns, 8 in N30_1, 22 in N30_3. The sentence is struck through and dated in `FM-006-PL.md` and its English version. A correction of this project's own claim | against |
| **The English execution's "nominal 30 min" is an assumption.** The sheet holds no time after row 42, and the unequal row counts show the further readings do not follow one common clock. Struck through and dated in `FM-006.md`. Which times those rows correspond to stays open (FM-Q20) | against |
| The two "final OD600" values were never a disagreement about data: both are in the sheet, row 42 and row 62, reported under one name. Panel 6B, three values of 30 with an empty error beside groups with replicate values and an error, reads as a code for right-censoring; recorded as a reading of the workbook, not as a finding about the instrument | neutral |
| Condition 4 of D-0024 is closed. Two of five now hold | neutral |

#### Version 5.4.3

| Change | Cut |
| --- | --- |
| The five end-state conditions of D-0024 are tracked in one table in `TODO.md`, with the state of each and what closes it. Only the first had a record of being closed; the other four were tracked nowhere. One is closed, two need the author, one is blocked on the atlas, one is partly done | neutral |
| The header of `TODO.md` said "State at v4.1" at version 5.4.2, and two of its lines described states since overtaken: a language change that was made and reverted, and FM-007 as Polish-only. Struck through and dated | neutral |

#### Version 5.4.2

| Change | Cut |
| --- | --- |
| **Version 5.4.1 said every Polish file of the functional-memory track had an English counterpart, and one did not.** `FM-006-PL.md` is the Polish execution of the FM-006 plan; `FM-006.md` is a separate execution, not its translation, which the track's README states. The claim was made from the file names without reading that paragraph. It is struck through and dated in the 5.4.1 row | against |
| `FM-006-PL-EN.md` is the English version of `FM-006-PL.md`, compared with it for numbers, links, code spans, table rows and headings. It points at the English plan and the English catalogue of variants instead of their Polish originals, and opens with one paragraph saying which execution it is. Every Polish file of the track now has an English version beside it | neutral |

#### Version 5.4.1

| Change | Cut |
| --- | --- |
| The last Polish prose outside `sources/` that had no English version is translated: the commissioned site-selection analysis `analysis/gdzie-szukac-poczatku-2026-11-30.md` (in place; the file name is kept because three records cite it), ~~the Polish opening sections of the functional-memory track's `experiments/`, `candidates/` and `overlooked-evidence/` READMEs (their English appendices are unchanged),~~ **withdrawn in version 5.4.8: each already had an English version, `README-EN.md`, beside it**, and the FM-007 report, which now has an English version `FM-007.md` beside the original, as FM-002 to FM-006 already did. Numbers, links, code spans, table rows and headings were compared with the originals and agree; the only difference is decimal notation | neutral |
| What stays in Polish, deliberately: the `*-PL.md` originals of the track, ~~each with an English counterpart~~, and the dossiers and audits under `sources/`, which are kept as received. **Corrected in version 5.4.2:** `FM-006-PL.md` had no English counterpart, because it and `FM-006.md` are two executions of one plan, not translations; the track's README says so | neutral |

#### Version 5.4

| Change | Cut |
| --- | --- |
| **The translation into Polish is reverted, at the author's request.** Versions 5.1.2 to 5.3.1 translated the tools, the threads, the register, the conjectures, the clues, the decisions and thirteen questions, under decision D-0025. The author withdrew the change on 30 November 2026. The tree is restored to the state tagged `en-final`, and only the bookkeeping that state lacked is added here. D-0025 and the translation remain in the tags `v5.1.2` to `v5.3.1` and in the history; they are not part of the current record | neutral |
| Two parts of the translation work stopped before completion because model safeguards ended the agents doing them: questions Q-001 to Q-020 and the bibliography annotations. Neither is relevant now, and both are recorded so the gap is not mistaken for a choice | neutral |
| Findings made while translating, which concern the records themselves and survive the revert, are listed in `TODO.md` under version 5.4 | neutral |

#### Version 5.1.1

This row was missing from the tagged state and is written in version 5.4. The state it describes is the one tagged `v5.1.1` and `en-final`.

| Change | Cut |
| --- | --- |
| **A `research` check.** In the functional-memory track and the archive's README files it verifies two things and nothing else, since those directories are not evidence and carry no grades: that every local link leads somewhere, and that every reference to a question, decision or thread of the main register names a record that exists. The track's own identifiers, which reuse the letters Q and D behind a prefix, are deliberately not matched | neutral |
| The survey made before writing it found **nothing broken**: 77 files, 349 local links, 49 references to the main record | neutral |
| Both failure paths were watched: a link to a file that does not exist, and a reference to a question the register does not hold. Thirty negative cases | neutral |
| The number of checks had been typed into three documents and was wrong in all three after one check was added. None of them carries the number now | neutral |
| **The tag was placed on an incomplete commit.** The script writing this documentation stopped after three of seven edits, and the commit, the tags and the push ran anyway, because the commands were joined by a semicolon. The tagged state passes every check; its version line says 5.1 and this row was absent. The tags were not moved, which would have needed a forced push | against |

#### Version 5.1

A structural pass: the four research branches are brought into `master`, and nothing in the paper is regraded by it. The author's condition for the decision that governs it was that everything must end consistent, so the decision lists what a merge leaves unreconciled as obligations rather than notes.

| Change | Cut |
| --- | --- |
| **D-0024: the research branches enter `master` as method directories, not as evidence.** No claim, register record, conjecture or question of the main record is created, regraded or closed by a merge; the track's own rule that no precursor observation counts as an origination stays in force; the remote branches stay. The integration is not to be called finished until five things hold: validator coverage of the merged directories, one index of objects, one definition per term, the two executions of FM-006 compared, and one language | neutral |
| `research/source-audits` merged without conflict: `analysis/archive/`, 20.2 MB in 41 files. All 33 entries of its checksum list verify | neutral |
| The functional-memory branch merged with the one conflict the plan expected, in the table of research branches. It was merged at a later commit than the plan was written against, one that already contained the English synthesis and the marine-microgel work, so one merge brought in all three. Twenty-eight negative cases over the validator's checks; sixteen live questions on the track; all seven of its reproduction commands pass | neutral |
| **The paper's standing is identical before and after: 81 clues at 9, 43 and 29; 21 register records; none at evidentiary level 4.** | neutral |
| What the merges found is recorded in `TODO.md` and not repaired in this pass. The one finding of substance: the two executions of FM-006 agree on all eighteen threshold times and **disagree about what the source workbook holds beyond twenty minutes**, and give different values under one name | neutral |
| The plan for this pass was written against one commit of the functional-memory branch and executed against another, after someone merged the English branch into it under an unrecorded rule. Recorded under the `premerge-*` tags, which mark all five starting points | neutral |

#### Version 5.0

The author observed that something recorded as extinct may have been eaten before it could evolve further. Consumption was already here — Darwin's remark of 1871, the *C* term in the rate model, variant V2, Section 8.3 — but only as a term acting **before** a product propagates. The same term acting afterwards is an alternative to Line 11's mechanism that this paper has never separated, and following it produced the sharpest result of the last ten versions out of three numbers the project had held since version 2.6 and used for one curve.

| Change | Cut |
| --- | --- |
| **The published searches do not fail because their volumes are small. For a transient product they could not have worked.** The measured half-lives of a free ribosomal RNA fraction — 5.72 hours in natural water, 18.71 diluted, 30.70 artificial — put a ceiling on the detection probability *q* that no instrument can raise: **0.055 at daily sampling, 1.4 × 10⁻⁹ at weekly.** Against a required *q* of 5.5 to 219 the shortfall at weekly sampling is about **4 × 10⁹**, and this paper had already recorded that where *q* is zero for a class no finite bound exists for it. Q-026's answer understated its own case by nine orders of magnitude | against |
| **And the limitation sits in the worst possible place.** A replicating lineage is maintained against decay and is not bounded this way; the ceiling applies to a product that is **not yet propagating**, which is the window the hypothesis most needs to see into. The design consequence reverses the natural order of a survey proposal: **sampling interval before volume** | against |
| **Line 11 has never separated incapacity from removal** (Q-033). It says most beginnings cannot evolve without limit and offers the error threshold as the mechanism. The same evidence fits beginnings eaten before their capacity is tested — same prediction about what we see, different prediction about what is there. Seven clues hang there and none distinguishes them. If removal dominates, **H0b changes from "only one crossed the threshold" to "only one survived long enough to try"**, and Section 3's ladder with the fifty-estimate error-load compilation explains something that needs no explaining. Removal is also the more testable of the two, because loss rates can be measured and the capacity of a system that no longer exists cannot | against |
| **A second mechanism for the absence of precursors, and the paper had argued the two as one.** Section 14.1 explains missing precursors by divergence erasing the signal, which is a problem of statistics with more sequencing as its remedy in principle. **Removal is not a problem of statistics and no amount of sequencing fixes it** — a precursor that was consumed leaves no sequence to diverge | against |
| Thread T-11 gains the alternative and, for the first time, a falsifier: a loss rate high enough that the expected lifetime of an unmaintained product is shorter than any evolution needs. The thread review of version 4.6 had found that the twelve open threads record nothing about what would end them; this is the first one that does | neutral |
| `analysis/exposure.py` gains the survival and *q*-ceiling functions, so the table is computed rather than quoted. The one setting with no figure at all is **sediment**, where a beginning is most often proposed, and that absence was recorded in version 2.6 and still stands | neutral |

#### Version 4.9

The remaining step of Q-028 was checked against the public archive and **closed negatively**. It was the last route to an observed origin that this project could have executed itself. The check was done by another agent with SHA-256 sums and the formulas to reproduce every lookup, and it integrated most of its own result; this version finishes the integration, states the consequence where a reader meets the paper's standing, records the direction it proposed, and supplies the history row and version it was committed without.

| Change | Cut |
| --- | --- |
| **There is no longer any route to an observed origin that this project can execute itself.** The one candidate was a laboratory product in public data that might have been followed from an identified precursor to a first separate copy and on to that copy's use as a template — the chain part 2 of Section 4.3 requires. Both libraries were identified, with runs, samples and read counts. The archive does not record which DNA molecule produced a strand, nor which strand was then used as a template, **nor even that the two samples came from one vessel**. Every remaining route needs a bench, a season or access this project does not have | against |
| **An identifier this project had been using is not one.** The authors number RNA species *within each sample*, so the entry numbered 4 is a 59-nucleotide reference on day 1 and an 87-nucleotide one on day 5. The number does not track a molecule across samples and must not be used as if it did. No exact match for the later reference appears among the four published day-1 entries for that condition, which leaves open whether a rare species or an intermediate was present and undetected | against |
| The case is **closed rather than paused**: more reads could refine the abundance estimate and any result would be compatible with several histories of which strand acted as a template. It reopens only if a record ties a selected precursor to a first separate product and tests that product's templating in the same traced reaction | neutral |
| **Q-032, the direction out of it, and it is a change of level rather than of subject.** Has any single particle or microgel been watched keeping an activity while its active material was replaced? The precedent is a cobalt catalyst layer that lost its labelled cobalt and, on restoring the voltage, recovered its own atoms. It looks **below** heredity, in a place where biology cannot be the explanation, which makes it the cleanest test case Q-029 could have — and it reaches nothing above, which the question says in its own table | neutral |
| A sentence of mine in Supplement J had been softened to "the bench and field work proposed here is outstanding". Restored to **nothing in this supplement has been done**, with the clause that was dropped: the paper's standing does not depend on any of it being attempted, and a reader should not take the paper to be waiting on these experiments | neutral |

#### Version 4.8

The author's decision: specify what would have to be done physically so it can be handed over, and work here on what can be got out of data. That split had been in the conventions since version 3.0 and in no record, so it could not be computed and every question read as though this project were going to do all of them.

| Change | Cut |
| --- | --- |
| **A `needs` field on every question** — `data`, `access`, `laboratory`, `field`, `author` or `person` — required by the validator and checked against its vocabulary. `data` is the only value that means this project can act unaided. The partition, computed rather than asserted: of 23 live questions, **11 need nothing but public data, published literature or this repository; ten need a bench, a season or access; two wait on a decision** | neutral |
| **Supplement J, the handover**, with its table rendered from that field so a handover list cannot drift from the questions it hands over. It states the bench work in the order its own decisions impose, the field work with the arithmetic that belongs before the travel rather than after, and what is needed from people rather than instruments. It opens by saying that nothing in it has been done and that the paper's standing does not depend on any of it being attempted | neutral |
| **The one number the bench work could produce is not the number in the title, and Supplement J says so before anything is funded.** A rate of competence acquisition supports the variant that predicts acquisition and says nothing about independent origins (D-0021). Likewise for the field: a single season is two orders of magnitude short of bounding anything, and the question concerns boundaries rather than heredity | against |
| **Two fields added to the schema in the last five versions were invisible to the command that writes these rows.** `life diff` worked from a hand-listed set of tracked fields, and neither `novelty` (v4.3) nor `needs` (v4.8) was in it — so a change to a record's meaning of *new*, or to what a question needs, would never have appeared in any version diff, and this row would have been written without them. The list is now derived from what the atoms carry, with the fields that are not statements excluded by name | against |
| `life work` added. A defect of mine in the same pass: the rendered table's own summary said "the 12 above" above a table of ten, because it counted the complement of data-only while rendering only the instrument, season and access rows — a question waiting on a decision is neither. Corrected to count the rows it actually renders. Twenty-four negative cases over twelve checks, two of them new for the `needs` vocabulary | neutral |

#### Version 4.7

A commissioned analysis asked where to direct a first field observation. It names a site, an event already captured geochemically, the observation missing from the public archive, a pilot with its first decision, a fallback site, and the first **prospective** exposure denominator this project has had. It is at `analysis/gdzie-szukac-poczatku-2026-11-30.md`, with the sheet, columns, row numbers and MD5 sums of everything it read.

| Change | Cut |
| --- | --- |
| **This project's own clue 1.5 is about the site the analysis recommends, and did not name it.** It quoted "phosphate reaches 37 mM in a present-day soda lake" with no site, no date and no range, so a search of this repository for Last Chance Lake returned nothing while the clue about it sat in the register. Worse, the figure is a **maximum**: at two sites in September 2022 the same lake measured about 20 mmol/l before heavy rain and 3 to 5 after, one of them within a day. A chemistry designed around that number is designed around an annual peak, and what the site offers is the swing | against |
| **The standard explanation of clue 1.5 gains a measured instance, and it cuts both ways.** Vesicle formation from added compounds was inefficient in concentrated water from this lake — but vesicles formed first in a dilute model solution retained their contents on later contact with it. **The order of the environmental changes mattered, not the concentration alone**, which is why Q-031 watches the swing in both directions instead of the dilute end only | neutral |
| **Q-031: on a soda lake shore watched through one re-flooding, does a boundary form around matter that was already there?** The first decision is not whether a structure is present but whether a boundary formed around dispersed matter or a ready-made object drifted in or was released from the sediment. A four-rung ladder states the furthest justified conclusion at each stage, and the top rung still needs separate evidence of where the capacity to transmit came from. It concerns **boundaries, not heredity**, and says so | neutral |
| **The first prospective exposure in this project, and it is discouraging.** The denominator is independent re-flooding episodes watched from before they began; image fields from one rainfall are nested in one event. At a recognition probability of 0.5, **59 episodes without a hit** are needed to bring the one-sided 95 percent bound on *p* below 0.10, and 30 leave it at 0.19 — reproduced independently. A single season is two orders of magnitude short of bounding anything, which is worth knowing before the season rather than after. Recorded in Q-026, where every previous exposure was retrospective and had failed | against |
| **The moment of change is not in the public archive.** The sensor sheet holds 2,942 readings but from 13 series over nine days across both lakes, and every September reading in it is from Goodenough. So for Last Chance the change between samplings is known and the moment when something could have formed, arrived or re-emerged is not | neutral |
| **A duplicate bibliography key passed every check.** This version appended an entry under a key that already existed, and the only symptom was an entry count one short of what was added: two entries under one name, with whichever the parser reached first deciding what a claim cited. The stub is removed, the `cites` check now refuses a repeated key, and it was watched failing. Twenty-two negative cases over twelve checks | against |
| Section 18.2 gains the one setting in its table chosen for **when it can be watched** rather than for what it contains, with what it is not stated beside it. Six sources added, five at search-extract level and the deposited data at full text with its checksums | neutral |

#### Version 4.6

`CLAUDE.md` rewritten for the repository as it now is, and the question behind the rewrite recorded as Q-030. The author asked what happens if the structure fails to hold what was never done, or what returned incomplete data. The measurement made in answer is worse than the question assumed in one place and better in another.

| Change | Cut |
| --- | --- |
| **The negative record exists in at least five formats and in no kind.** Experiments never performed, experiments whose data are insufficient, data that exist and were never analysed, retrieval that failed: spread across Section 4.2, Q-021, Section 23, `TODO.md`, unchecked question steps and commit messages. None of it can be counted, queried or checked. **The two occasions on which this project lost work were both unrecorded attempts**, and the rule written instead depends on remembering to apply it. Q-030 tabulates three remedies with their costs and says plainly that the remedy may not be worth the surface it adds | against |
| **The 81 clues carry no falsifier.** Their sections are what was observed, how it reads, the standard explanation, and a grade. The 21 register records each carry a kill criterion. The entities whose descent is undemonstrated state what would retire them; the clues that carry the argument state nothing | against |
| **A measurement of mine in this same pass was wrong, and the correction is kept in place.** It reported that the fourteen threads have no bodies at all. They have bodies of 106 to 294 characters — a title, what the line argues, what it carries. The measurement counted `##` sections and reported bodies. What the threads do lack is a falsifier: two are marked argument-only and both say why, and the twelve open ones record nothing about what would end them | neutral |
| `CLAUDE.md` now opens by sending a reader to the generated brief and states that it repeats no number, because a number typed twice drifts. It gains a section on the negative record as the weakest part of the structure, the rule that **the pass which finds a gap does not fill it**, the note that inventing a criterion is my part and not the author's, and the admission that the `annotation` field no tool parses makes the evidence layer the structure claims write-only | neutral |

#### Version 4.5

A brief that compiles the whole state of the project into one pasteable document, because the three briefings written by hand before it were written from memory and one of them told an auditor that three laboratory systems record a watched origin, a version after the register had stopped supporting any. **The compiler's own first run found three defects in the repository it describes**, which is the best argument for it.

| Change | Cut |
| --- | --- |
| **`build/BRIEF.md`, generated by `tools/compile.py` and rebuilt by `build.py`.** Nine sections: what has already been overturned and must not be proposed again, the state in computed numbers, the two claims, the decisions in force, the register with level and meaning of *new*, the open questions in work order, what needs the author, which audits have been acted on, and the conventions an answer has to meet to be enterable. It is in the staleness check, so it cannot be committed out of date | neutral |
| **A marker was being rendered out of prose.** Version 4.4's history row named `<!-- novelty -->` inside backticks, and the assembler replaced that mention with a real table in the middle of Supplement H. Four of the five markers were matched by plain string replacement; only the claims marker had ever been anchored to a line. All five are anchored now, and so is the check for an unrendered marker, so prose may name a marker without the build acting on it. Its failure path was watched | against |
| **Two parsers of one fact.** `life stat` and the compiler both counted the verdict rows of Supplement H and got 111 against 138, for the same rows in the same file. That is the defect this repository's structure exists to prevent, found in the compiler's first run against a command written three versions earlier. One implementation now, both callers, and the count is 108 with a stricter row pattern | against |
| **An audit nobody had acted on was indistinguishable from one that had been.** The brief now reports it, the authority is a new index at `sources/audit/README.md`, and the test got it wrong twice before reading the index: first looking only in the revision history, which does not name the two earliest audits, then looking anywhere in the manuscript, which counted a mention as an integration. Naming a file is not acting on it | against |
| **`audyt-literatury-2026-11-30.md` removed: it was not a second audit.** Byte-for-byte identical to the first 80,067 bytes of `results_1.md`, then stopping mid-sentence 16 KB short, both entering in the same commit. Sources here are append-only, and a truncated copy of a file kept whole is not a source | neutral |
| **One audit is read and not yet integrated, and it carries a stronger result than version 4.0 recorded.** From the functional-memory branch, against working version 4.3, swept into the 4.4 commit unread. It proves that **for any pre-fixed number of transfers there is an interval at which a bistable state looks high through all of them and then collapses** — critical interval about 20.038 model time units, verified by Runge–Kutta at two step sizes. So a criterion based on a run of consecutive positive readings is never sufficient at any length, which is the formal form of the Q-024 refutation. It bears on Q-001, on Q-022 — where "a lineage persisting a defined time" was a candidate definition of one event and is now defective — on Q-025 and on companion Section 3.3. It also derives, from the sampling rules alone, that the lineage tree of a published vesicle experiment thins to a mean of 13.6162 founders of 96 over ten transfers. First item in `TODO.md` | against |

#### Version 4.4

The output is split and the record is not. After D-0021 and D-0022 there were two claims in this repository with one title between them, and the one the title makes has no record supporting it. A branch per hypothesis was considered and rejected; a second document was built instead.

| Change | Cut |
| --- | --- |
| **`build/companion.md`: the third-meaning claim, stated on its own from the same records.** Four pages. What it claims, what supports it, what it does not reach, what would measure it, and what adopting it would cost — including that it risks being **true and empty**, since if the commonest way into replication competence is for a helper to arrive then the claim describes ordinary molecular biology in unfamiliar words. Stated in the document rather than left to a critic | neutral |
| **A branch per hypothesis was rejected, and the reason is on the record** (D-0023). Every substantive finding of the last ten versions came from both claims being forced through one register and one criterion. Two records with two standards of evidence is the failure the first paragraph of `CLAUDE.md` describes, with a faster engine. Git branches remain right for a **method**, as the functional-memory track is — that track's model refuted Q-024 | neutral |
| A fifth marker, `<!-- novelty -->`, renders the register by which meaning of *new* each record reaches, and the assembler verifies its total against the number of records. **The companion's central table cannot drift from the main paper's material**, because both are the same material. Its failure path was broken on purpose and watched | neutral |
| The companion's prose is covered by the twelve checks like any section, and `build/companion.md` by the staleness check, so it cannot be committed stale. Eighteen negative cases now cover twelve checks | neutral |
| The decision between the two claims is **deferred rather than hidden**, and reduced to something answerable: read both, pick one, or keep both and say which is which. Keeping both is the present state. Q-029 and companion Section 5 hold the costs | neutral |
| The negative control set moves up `TODO.md` and changes purpose: with part 4 of the test now existing, a set of entries into competence that are known to be *conferred* **tests** that part rather than illustrating a gap. The composite literature the author raised is that control set, and Margulis, Dyson and Cairns-Smith are still absent from the bibliography | neutral |

#### Version 4.3

The author said they had no idea how to answer the question version 4.2 had put to them. They were right not to: it should never have been put. **The criterion Q-029 asked for was already written in Section 1.4 and had been wired to nothing**, for longer than any other defect this project has found in itself.

| Change | Cut |
| --- | --- |
| **Section 1.4's four meanings of *new* existed in exactly one file: the one defining them.** Not in the three-part test, not in a claim, not in a register record, not in a decision. The section names the four, says the evidence levels do not catch the difference between them, and says conflating them is the commonest way a claim in this field is overstated — and then nothing could compute it, so the conflation it warns about went uncaught in the paper's own material. Its third meaning covers **both** of the cases that prompted Q-029, in one sentence: pre-existing material transmitting its variants a different way, *or several partners forming one reproducing organisation*. Conditional replication and the composite case, both already named | against |
| **Joined up, as D-0022.** Every register record carries a `novelty` field; the validator requires it and refuses the strong sense; the test of Section 4.3 gains a fourth part requiring any origin claim to state which meaning it reaches. Parts 1 to 3 are satisfiable by an event in which nothing began, which version 4.2 established — part 4 is what stops such an event being read as abiogenesis | neutral |
| **The distribution, computed rather than asserted: one record new to science, one a new heritable state, five new units of propagation, fourteen undetermined, and none in the strong sense.** It is the clearest statement of the paper's position it has. The title claims the fourth meaning; the entire evidence base sits at the second and third, which Section 1.4 says are not the beginning of a living system | against |
| **The paper's only properly measured rate is of something its own definitions exclude from being an origin.** Section 4.1 called the yeast prion figure heredity coming into existence, repeatedly, under measurement. Section 1.4 defines that as its second meaning and says it is not the beginning of a living system. Two sections had been saying opposite things about the same number since an early version; corrected in 4.1's text, with what the figure does establish stated instead | against |
| Q-029 reduced from a question the author could not answer to one they can, with a table of costs: **third meaning or fourth.** Nothing else in that question can be settled first. The misfiled item in `TODO.md` is replaced and the misfiling recorded — `[decide]` is for scope and variant, not for inventing criteria, which is analysis and was mine | neutral |

#### Version 4.2

The author asked whether anything sometimes replicates and sometimes does not. It does, in quantity, and **the record contained nothing about it**: no mention of defective interfering genomes, lysogeny, prophages or virophages anywhere in the claims, conjectures, register, questions, threads or manuscript, and one incidental use of the word *helper*. The class is the largest thing this project has overlooked, and it makes the central category harder to state rather than easier.

| Change | Cut |
| --- | --- |
| **D-0016 was not ours, and is now supported rather than asserted.** That replication competence is conditional rather than absolute was an experimental conclusion about plasmid pSC101 in 1995, in a paper titled *Boundaries of the pSC101 minimal replicon are conditional*, which says it compels reassessment of what a core replicon is; it is also routine usage in the adeno-associated virus literature, where competence means competence in the presence of helper functions. Version 3.4 presented it as a reformulation of ours. **Third priority claim lost to earlier work**, after the rate framing and the single tree — and the only one of the three that gains evidence by the loss, since the decision had no case behind it when taken | mixed |
| **The three-part test of Section 4.3 is necessary and not sufficient.** Its part 1 presupposes that the transition is a change in the molecule. In the same 1995 work a **310-base-pair fragment carrying only the origin and its binding sites replicates autonomously once the host's topoisomerase I gene is mutated** — the molecule unchanged, the host changed. That event passes all three parts: an identified non-replicating precursor, linked to the propagated unit within one experiment because it is the same molecule, with continuity demonstrable. **And nothing began.** The paper has no criterion excluding the permitting of an old capacity, and no record may be read as an origin on the test's strength alone | against |
| **V12 risks being true and empty.** It says competence is a state entered and left wherever a polymerase and a template pool coexist. If the commonest way in is for a helper to arrive or a host allele to change, the claim is abundant and about nothing the hypothesis needs. D-0021 had separated V12 from V10 because competence can be reassembled from parts that had it; this is the stronger form of the same objection, since competence can be conferred with **no change to the lineage at all** | against |
| **Q-025 is answered, and against the interest of the question.** It asked whether competence is gained and lost within one lineage, expecting that a yes would show independent origin is not a property of an entity. The yes is overwhelming and trivial. What remains of the question is the one form that would still bear on the hypothesis and for which no case was found: a lineage that loses the capacity entirely and later regains it, with copying as the measured quantity, where the regain is not the return of a helper or a host allele | against |
| **The register records one term of a relation.** D-0016 holds that replication is a relation between a molecule and a setting; the register is the instrument that would have to record it, and all 21 of its records are graded on evidence about their own ancestry, with no field, column or sentence stating what their replication is conditional on. Several of the classes it holds are defined in part by that conditionality — deltaviruses, viroids, retrozymes, ambiviruses and two satellite-like records. Recorded as Supplement D.8; the honest entry for most records, once the field exists, will be that nobody looked | against |
| **Q-001 has a second confound, probably larger than the first.** Defective genomes arise constantly during ordinary replication, cannot replicate without a helper, and are abundant: for one coronavirus, 70 percent or more of those at an examined passage were generated de novo. A longitudinal count of replicon lineages appearing and disappearing would be measuring their production and the availability of helpers, neither of which requires an origin. The question's upper bound is looser than its caveat implied and it needs a stated rule for excluding sequences recognisably derived from a co-present replicon | against |
| Three sources added, all at reading level **search extract**, and one number deliberately left out: a poliovirus deletion rate that appeared in one search summary and could not be confirmed in a second is recorded in the bibliography as unverified and used nowhere | neutral |

#### Version 4.1

No new finding. Versions 3.9 and 4.0 changed what the paper can claim, and most of the paper had not been told. This pass reads every section, record and document against those two versions and removes what they contradict. It was done with a stronger model at the author's request, as one pass rather than piecemeal.

| Change | Cut |
| --- | --- |
| **The abstract rewritten to state the paper's standing.** It had kept three sentences its own body had withdrawn: that the bound for the present is weak, when there is none; that S2 and S3 are one quantity, which is the defect of the rate model and not a result; and that what the paper most needs is appearance rates in sample series, which cannot separate arrival from origination. It now says in its first paragraph that the proposal is not established by anything in the paper, and gathers the findings of the five later audits in one place | against |
| **Q-028's answer was never in Q-028.** The version 3.9 history row and commit message both report the question answered; the script that should have written the answer into the record stopped on an earlier line and the file went on saying *open* for two versions. Found because `life stat` counted three answered questions where four were expected. Written in now, with the remaining steps | neutral |
| **Section 27 restructured.** Four versions of corrections had left it asserting and retracting the same things in alternate paragraphs — including, still, that Stage 1 was a second measurement, and that one verified record remained. The text now states only what stands, and every withdrawn claim is kept, struck and dated, in one table (27.6). Nothing was deleted | neutral |
| **Supplement F no longer presents V12 as V10 made measurable.** D-0021 separated them in version 4.0 and the supplement had not followed: it still named V12 the paper's intended destination and promised to move there if the 2001 archaeology held. The two now stand side by side with what each counts, what would support each, and the fact that a result on one says nothing to the other. Which of them the paper is about is marked for the author | against |
| Section 4 and Section 19 brought into line: the three laboratory systems are described as what their authors concluded rather than what the paper can show; the sentence that the contamination dispute leaves them untouched is struck, since the one read in full has opposite-polarity cores in its input; the 1997 recombination result carries its two limits; and Section 19.2 gains the five things the paper does not show that versions 3.9 and 4.0 established. The closing paragraph of the conclusions, written for version 2.2, is qualified rather than rewritten | against |
| Section 25's sentence that S2 and S3 are one formula is struck, being the defect D-0020 records. Line 14's claim that counting origins may be ill-posed gains the qualification recorded in version 3.6 and left in a bibliography note: relationality makes a count conditional, not impossible | against |
| The register's count at evidentiary level 4 is now a checked expectation, with the sentence that states it — so the paper's evidential standing is bound to the records like any other count, and the abstract cannot drift from the register again without the build refusing | neutral |
| **Two defects that reached tagged versions are now checked for**: an unsubstituted format token in published prose, and a paragraph inserted between a table's header and its rows. Both were found by hand in version 3.9, three versions after they were made. The validator has twelve checks and `tools/test_check.py` breaks a real file for each | neutral |
| `TODO.md` rewritten from the state at version 3.6 to the present, with the author's decisions first because they now block more than any item of work. README and `CLAUDE.md` updated; the latter gains seven rules, each from a specific failure between versions 3.5 and 4.0. Two stray files from a failed download, committed by accident in version 3.5, are removed | neutral |

#### Version 4.0

A synthesis audit of the whole programme. It confirms version 3.9's demotion of L3 and goes further, and **three of its findings are refutations of this paper's own figures — one of them a number I computed in version 3.6 from a figure legend I had quoted myself in the same pass.** The version number changes because the hypothesis no longer has a route to its own conclusion. The audit is at `sources/audit/synteza-hipotezy-2026-11-30.md`.

| Change | Cut |
| --- | --- |
| **The abstract was contradicting the register.** It still said three laboratory systems in which the origin of a replicator was watched, one version after the register stopped supporting any. Corrected, and it is the paper's largest single retraction: **under its own rule, no system reaches the standard, laboratory or natural.** The paper offers no observed acquisition of the capacity to replicate at all | against |
| **The one rate this project had is withdrawn.** Version 3.6 computed 2.0 × 10⁷ events per litre-hour from Chetverin 1997. The forty-five minutes in that calculation are a **preincubation in magnesium-free buffer, before the replicase is present**, and the authors allow that only a non-covalent association of the two fragments forms in them. The legend saying so was quoted in this repository at the time. What may be cited is at most 150 colonies from 2.7 × 10⁹ molecules of each fragment, about 10⁻⁷ per molecule, **with no time denominator at all.** So no measured rate of acquisition exists in this literature from anyone, and Stage 1 is a first measurement after all | against |
| **Q-024 is refuted, and it was the programme's only influx-proof test.** With zero local births, arrivals that *persist longer* where host composition suits them make signature density predict replicon presence exactly as the hypothesis says it should. The same confusion runs the other way: a longer-lasting precursor has more time to make a first transmission, so **persistence imitates frequent births on both sides of the event.** The FM-001 research branch supplies the formal case — two states with sixfold different fluxes surviving the turnover of 99.9 percent of the material, in a model with no offspring in it. Section 27.4's heading is struck | against |
| **V12 cannot support V10, so they stop being variants of one hypothesis** (D-0021). Chetverin's two fragments were each unable to amplify alone, and both came from a known previously replicable RNA. The direct precursors satisfy functional inactivity while a substantial part of the organisation has a documented prior history. So **the count of acquisitions can grow without limit while the count of independent origins stays fixed** — and a confirmed rate of competence acquisition, which is the whole of what Q-022 can deliver, says nothing about V10. This removes the route by which the paper expected to reach its own conclusion | against |
| **The rate model forbids S2 wherever S3 fails** (D-0020). Writing the biosphere-assisted rate as *p₀(1 + S)(1 − C)* makes it a multiple of the biosphere-free rate, so a zero *p₀* forces zero for any *S*. The formula cannot express the possibility the paper exists to examine. Recorded and **deliberately not repaired in the version that found it**, because a repair is a reformulation and writing one in the same pass is how the L4 error happened | against |
| New Section 1.4a: ***still*, *often* and *without interruption* are three different burdens** that fail independently, with a table of what each would need and what the paper has, which is nothing in all three cases. It also records that the common ancestry of known cells is a weak constraint on the number of origins — many starts with one preserved genealogy was quantified by Raup and Valentine in 1983, forty years before this paper treated the single tree as something to explain away | against |

#### Version 3.9

A commissioned audit asked whether any of five laboratory systems shows RNA copied in *trans*. It answered, and in answering it removed **the paper's last record at evidentiary level 4** — by the paper's own part 2, which is the criterion it uses to exclude all sixteen of its natural records. The audit is at `sources/audit/cis-trans-2026-11-30.md`.

| Change | Cut |
| --- | --- |
| **No record in this paper reaches evidentiary level 4. Not one, natural or laboratory.** L3 falls to level 3. Copying in trans is well demonstrated for its Y2 variant — full reverse-complementary 64-nucleotide cores of the opposite polarity, with 5'-triphosphate end chemistry supporting new initiation — **but that reaction had no added template**, so it contains no identified precursor. The identified precursor, added genomic DNA, sits in a *different* reaction, where both polarities are present at the endpoint and nothing establishes which molecule was the template. Section 4.3's part 2: "The earlier precursor and the later propagated unit are linked within one experiment." Two reactions in one paper do not supply it any more than two papers do | against |
| **The auditing agent kept L3 at level 4 and recorded the gap in the same file.** I read their finding as the demotion and they did not. The disagreement is in the record rather than resolved out of sight, because applying part 2 to the natural records and not to the laboratory ones would be the double standard the register exists to prevent | against |
| **The input is not clean, from the audit's own recomputation of the raw libraries.** In the run labelled *G before*, 1,866 reads carry the full C core — the opposite polarity, present before the reaction at about 0.15 percent of reads. No single read carried both cores. Whether the complementary strand was physically in the input tube cannot be settled from this | against |
| **Q-026b answered, and it is the first number of this kind the paper has had.** E cannot be computed for any published search because none reports q, so the audit asked the inverse: what would q have to be for zero events to bound one event per litre-year? Across five settings whose volumes and durations their papers state, required q runs from **5.5 to 219**. q is a probability, so every one is impossible. Reaching q = 1 needs at least 2.996 litre-years. Two of the largest surveys admit no exposure at all, aggregating millions of datasets with no common volume and time. It bounds the *form* of the argument and not the rate, because their endpoint was sequence detection — and it shows the published effort is nowhere near the scale at which a null result would mean anything | neutral |
| **Q-028 answered: the three template-free results are not one mechanism.** 2018 on T7 is mostly cis where the data can decide, 783 of 993 and 478 of 630 exact self-matches. 2025 is cis for its main substrate but **does demonstrate trans extension** between two primers each inert alone, which corrects version 3.6's claim that it shows no trans at all. 2001 is **unassignable**: autocatalytic profiles are attributed to both products and intramolecular elongation reported separately, neither tied to a product or a phase — so L4 stays at level 2 on the absence of a distinction, not on cis being established | mixed |
| Two defects from version 3.6 in the Section 4.4 table, found while editing it: an **unsubstituted format token** stood in the published text, and the paragraph had been inserted **between the table header and its rows**, so that table has rendered broken since 3.6. Both repaired; the consistency sweep of v3.8 looked for duplicated paragraphs and dangling references and would not have caught either | neutral |
| Jain 2020 moves to reading level *full text*, with the supplement, and the retrieval route recorded — BioStudies S-EPMC7445081, after PMC served a verification page and the Europe PMC endpoint an incomplete set. L2 gains the figure the audit found and the reason it is unusable: "up to 100 percent positive reactions" applies to relaxed conditions, carries no denominator and is not attached to the sequenced clone. Jain's S3 and S18 show **one transfer each, not a passage series** | neutral |
| What is now the most valuable thing the paper can do without a laboratory: follow one named product of Fig. S20C from a particular DNA molecule to a first distinct complementary strand, and show that strand templating. That is part 2's chain in one vessel, and the data are public | neutral |

#### Version 3.8

The consistency pass continued until a sweep came back clean. It did not come back clean on the thing it was looking for. **The defect that cost the register three level 4 records in version 3.6 turns out to sit under all nine of the clues that carry the argument**, and this version's main work is recording that rather than any of the small repairs it set out to make.

| Change | Cut |
| --- | --- |
| **Not one of the 81 clues rests on a source this repository can show was read in full.** Three rest on abstracts, one on a secondary account, 73 cite sources with no reading level recorded at all, and 4 cite nothing with the reason given. Of the nine clues that discriminate between this hypothesis and the standard view, **nine have no recorded reading level or no source**. Fifty clues carry certainty A and for forty-five the depth of reading behind the grade is unrecorded, so the grades are presently assertions about the literature rather than about our reading of it. Recorded in Section 19.2a and printed by `life provenance` | against |
| **Every one of the validator's eleven checks has now been watched failing**, which CLAUDE.md has required since v3.0 and nothing had ever done. `tools/test_check.py` breaks one real input per check, asserts that the right check fires and that the message names the file, and restores the file byte-exactly. Writing it found that the `grades` message reports the two distributions without naming the atom that moved — true to the convention, which asks only which of the three disagrees, and worth knowing | neutral |
| **A claim of mine from version 3.7 was too strong and is corrected.** I wrote that the unsourced register records name their papers in prose, so filling the field was transcription. For the natural records the paper is in **no field, no prose and no rendered column**: the register held unsourced records. Seven have been assigned from bibliography entries whose titles name the entity, which is reading rather than inference; nine remain and are research | against |
| A duplicated paragraph in Section 20, the second instance of a defect found in Section 4 during v3.6, and the surviving copy narrowed to match what v3.6 left of the premise it cautions about | neutral |
| Two withdrawn phrasings still asserted outside the history: `influx is zero by construction` in W-25 and the ITP clause in Q-021. Four stale counts in README and TODO, including a claim that every validator check had been seen to fail, which was false when written and is true now | neutral |
| `life unsourced` and `life provenance` added. Two messages in my own new code were inaccurate and are fixed: a source with no recorded reading level was printed as having no source, and a footer repeated the overstatement this version corrects | neutral |

#### Version 3.7

A consistency pass, taken while the next literature question was out with another reader. No position changes. What it found is that **version 3.6 left two of its own decisions contradicted in the records they were about**, and that the defect behind the level 4 collapse was structural and had a mechanical fix.

| Change | Cut |
| --- | --- |
| **Q-022 was still asserting all three claims version 3.6 withdrew** — that a closed vessel dissolves the influx problem, that influx is zero by definition, and that the measurement would be the paper's first value for *p*. D-0018 and D-0019 were written in the same version as the entry that contradicts them. Corrected, with the steps reordered so that Q-028 and the two `[decide]` items precede any rate work | neutral |
| **The register's `level` field had no machine-readable source behind it, and that is why three records carried level 4 on abstracts for four versions.** The papers were named in each record's prose, so nothing was hidden — but nothing was computable, so only an outside audit could notice. `cites` added to the five laboratory and control records, and `life levels` added, which sets each record's level against how far its sources were actually read | neutral |
| **The first thing `life levels` prints is against us: the paper's only level 4 record rests on a source we have read the abstract of.** `jain2020` had no reading level recorded at all, which for the entry carrying the paper's entire level 4 standing is the worst place for that gap to be. Sixteen of twenty-one records still name no source | against |
| A validator check for levels, which refuses a level 4 record naming no source, and validates the level vocabulary itself. Both failure paths were broken on purpose and watched. Writing it corrected a wrong assumption of mine in passing: levels are not integers, since `2-3` is a bounded but unsettled record and `N` means no sequence was ever obtained, documented in Supplement D and now in code | neutral |
| Q-023's title still counted "the five level 4 products", which a generated file quotes. D-0016 quotes the same count and is not rewritten, since decisions are not rewritten; a dated note records that the count is now one and that the decision is strengthened rather than weakened by it, because a level that moves with no new experiment is exactly what it means for replication to be a relation | neutral |
| The version 3.5 history row stated the ITP claim in the paper's own voice; struck through in place with the correction beside it. Section 20's file name still said *decisive* after version 3.4 renamed the section to *designed* | neutral |

#### Version 3.6

A verification audit was asked to check the project's own citations rather than its reasoning, and it is the most expensive pass in this paper's history. **Six claims fall, two of them introduced by me one version earlier.** Nine of the eleven secondary-only bibliography entries are resolved; two of the resolutions correct what this paper said about the source. The audit is kept at `sources/audit/verification-2026-11-30.md`.

| Change | Cut |
| --- | --- |
| **The paper has one verified record at evidentiary level 4, not three.** L1 and L2 fall to level 3. Both rest on abstracts in which the product's provenance is **inferred from its sequence**, which is not an identified non-replicating precursor observed in the same vessel, and neither full text has ever been obtained. L2's own kill criterion had said so for four versions while its frontmatter claimed level 4; only one of the two could be right. Only L3, read in full, still reaches 4 | against |
| **The asymmetry that produced Section 27 may be an artefact of unequal auditing.** Six failures were pursued to conclusion because this paper pursues its own candidates to conclusion; the three successes were taken from abstracts and never checked, because they were convenient. That is Line 13's argument turned on the evidence for Line 13's own conclusion. The track is kept as a programme and no longer presented as a finding | against |
| **L4 falls again, to level 2, for a reason the previous review did not reach and I recorded without reading.** Version 3.5 wrote into L4 that the authors "found evidence of 3'-terminal elongation **on an intramolecular template**" — the sentence that withdraws the word the record was made for. A molecule extending its own folded-back 3' end is not copying another molecule. The 2025 paper, now read in full, gives the same mechanism verbatim for a cellular polymerase, and a 2018 paper gives it for T7. Q-028 asks whether all three are one phenomenon; if they are, the fifty-year dispute of Section 4.4 resolves with both sides partly right and the contested word wrong | against |
| **"A closed vessel sets influx to zero by construction" is withdrawn** (D-0018). Closure removes influx from the moment of closure, leaving templates present at the start, their later activation, and material carried in during preparation — the last empirically, since Chetverin and colleagues traced apparently spontaneous amplification to laboratory air, and their 1997 paper records exactly that background beside its own main result. A closed vessel converts an unidentifiable confound into a **measurable background**, which is a real gain and a smaller one | against |
| **Q-022 does not measure *p* and version 3.6 is the first to admit it** (D-0019). It measures the rate of a defined transition to productive copying in a defined enzymatic setting; the step to a rate at which life arises is an argument this paper has not made. Section 25's table keeps "nothing" under *p*. The *cis* against *trans* distinction is promoted from a control to the primary axis, because nothing else in the design matters until it is settled | against |
| **The 2025 paper does not undercut the 1996 DNA-competition explanation**, which version 3.2 claimed. Different enzymes (T7 against the multisubunit *E. coli* polymerase); different endpoints; and in 1996 RNA initially *lost* the competition and its amplification later prevailed, so that paper never said DNA blocks RNA replication. What survives is that no demonstration exists that DNA prevents a cellular polymerase from extending RNA on RNA — unsettled, not refuted | against |
| **"ITP is not a cellular substrate" was false as written**, and mine, from version 3.5. ITP does arise in cells. The correct form is stronger: cells maintain an enzyme whose function is to destroy it, and its accumulation causes severe and fatal developmental anomalies. A substrate an organism spends an enzyme removing is not one its polymerases work with | against |
| **Recombination moves from the false positives to the candidate mechanisms**, where the audit is right that it belongs — and brings the only number in this project with a numerator and a denominator in one experiment. Chetverin 1997, read in full: 150 colonies from 2.7 × 10⁹ molecules of each fragment in a 10 µl aliquot over 45 minutes. `analysis/exposure.py` computes 7.5 × 10⁻⁶ L·h and 2.0 × 10⁷ events per L·h. So Stage 1 of the track is a **second** measurement, not a first | for |
| **The construction of E in Section 9.1 was wrong.** Volume times time times one sensitivity assumes an event is as likely to be caught whenever it happens; it is not. E now carries q(t), and two consequences follow against the paper: zero events bound a weighted integral of r rather than r at any moment, and where q is zero for a class of systems there is **no finite bound for that class at all**. The priority claim goes too — Chen and Kipping analysed a hypothetical laboratory bound in 2018 | against |
| **The ICTV quotation is verified and its attribution corrected.** It reads "An arbitrary level of less than 90% sequence similarity" and comes from the *Viroids* chapter, page 1225, not from the taxonomy code as this paper had it. The cluster counts gain their source, ViroidDB, and the full sweep is **not monotonic** — 226, 224, 252, 311, 458, 958 — which is a stronger result than arbitrariness: a count that falls as stringency rises cannot be a nested hierarchy | for |
| QuantMeta supplies no LOD95 for short circular RNA and Miller 2013 supplies no universal inflation multiplier; both version 3.2 characterisations narrowed to the qualitative points they support. The bivalve figure of at least ten lineages is an institutional summary, not reconstructed from primary studies | against |
| Q-025 gains two partial precedents, HDV and PSTVd, of competence lost and restored within a known genealogy — weaker than the question asks, since neither lineage left the competent world, but enough to support D-0016. Q-026 splits into E for searches already run and the cheaper half, what q would have to be for any published search to bound a rate worth caring about | for |
| Seventeen bibliography entries added, nine secondary entries resolved; the bibliography reaches 202 entries, 54 with a DOI and 77 with a reading level, from 185/32/59. The 1973 full text is still unreachable, and version 3.6 established indirectly, by querying a full-text index for phrases absent from the abstract, that its body does discuss serial transfers and dilution without stating the magnitude in any term tried | neutral |
| `analysis/exposure.py` added: effective exposure and the Poisson bound, which names the input it lacks rather than assuming it, since q is unreported for every search in this literature | neutral |

#### Version 3.5

The first stage of Q-021: the archaeology the review of 3.4 called an afternoon of reading. Both abstracts obtained, **neither full text reachable from this machine**, and the abstracts alone overturn the claim that prompted the question.

| Change | Cut |
| --- | --- |
| **The project's central measurement was not made in 2001.** The review read five level 4 records as one shape — an ordinary molecule that was doing something else becoming a template on a polymerase already present. Three of the five hold. The 1973 product was *selected from a mixture of random polynucleotides* and needs **Mn²⁺ and ITP**; EcorpI was selected from a random poly(A,U,I,C) library, also with ITP. Neither has a prior function to have been exapted, and neither shows a cell's polymerase under a cell's conditions, since ~~inosine triphosphate is not a cellular substrate~~ — **that clause was false and v3.6 corrects it: ITP does arise in cells, but they maintain an enzyme to destroy it and its accumulation is a disease state** — and manganese for magnesium is a known way of loosening specificity. Both become register control K1 | against the review |
| **One of the two survived, and at a lower level than offered.** EcorpG arose from *template-free incubation of holo RNA polymerase* with the standard four substrates and amplified autocatalytically. Recorded as L4 at **level 3, not 4**: template-free means no identified precursor, so nothing shows the capacity arising from something that lacked it. It extends the forty-year dispute of Section 4.4 to a cellular enzyme, and the authors give the reason it cannot settle it — a few strands sufficed to trigger an avalanche | for, narrowly |
| Section 27 corrected from five records to three, with the reason in place. Stage 0 of the track now reports what it found rather than what it hoped for, and what the full texts can still deliver: a bound on residual template, and the serial-transfer count behind the word *indefinitely* in a 1973 title | against |
| Two bibliography entries move from NOT OBTAINED to abstract level, with the facts quoted and the full texts still marked unread | neutral |
| The register renderer counted rows with a hand-written character class that did not include the new class letter, so one record rendered without being counted and the build refused. The class is now derived from the ordering constant | neutral |

#### Version 3.4

A review observed that the object search has failed from six independent directions while one measurement has succeeded five times, and read that as the signature of the wrong instrument. **Every factual claim it made about the state of this repository was checked and all six held** — the first audit of which that is true. Its proposals are accepted; what it overturns is written up first.

| Change | Cut |
| --- | --- |
| **The word *replicator* is retired from any claim of ours.** Replication is a relation between a molecule and a setting containing a polymerase, and nothing in the five level 4 records replicates on its own. The vocabulary audit of Line 14 had examined fourteen terms and missed the project's own central noun. A register of objects, a taxonomy of objects and the question how many times they arose are all built on treating a relation as a property, so **the question may be ill-posed rather than hard** (D-0016) | against |
| **The register is demoted to an annex of unresolved identification problems.** It is a catalogue; Line 13 holds that a catalogue is an instrument with an unmeasured response function; that argument had never been applied to it, which made it Line 13's own unexamined case. Its closed-case record is zero of seven and its two strongest entries are losing the property it was built to record | against |
| **Architecture saturation is closed as a prediction about origins** (Q-015). Structural conservation under sequence divergence produces the same accumulation curve, so it does not discriminate, and the version 3.2 claim that it was the only test evading the sequence horizon is withdrawn | against |
| **The 90 percent identity threshold, with numbers.** The ninth report of the virus taxonomy committee calls the threshold arbitrary in its own text, and the same sequences give 226 clusters at 70 percent against 958 at 95 — a factor of four from a setting rather than from the world | against |
| **The paper has no upper bound on the rate of origination in any setting.** Section 9.1 gives 2.996/E for zero detections, and E, the effective exposure, has never been reported by anyone including us. Not a weak bound: none (Q-026) | against |
| Section 20 is renamed from the decisive to the designed experiment, which Line 14 had already conceded, and it ceases to be the end of the programme | against |
| Section 27, the track: measure the acquisition of competence as a rate in a closed vessel, where influx is zero by construction. **This dissolves the identifiability problem rather than working around it**, since the merging of origination and arrival is a property of open systems | neutral |
| D-0017: the discriminating quantity becomes rate and repeatability rather than provenance. The cost is stated — variant V12 stops predicting orphans, which moves it towards a description of ordinary evolution of existing elements, the warning recorded as G1 | neutral |
| Variant V12 recorded as the paper's intended destination, with V10 kept as its position. V12's whole advantage over V10 is that it has a number, and it has none yet; adopting it sooner would be adopting it on V10's basis | neutral |
| Seven questions, Q-021 to Q-027, and conjecture W25. The version blocks of this supplement, which had grown a zero each time one was prepended, are collapsed into this one ordered section | neutral |
| **Two papers absent from the repository entirely**, from 1973 and 2001, reporting RNA that propagates on a cell's own polymerase rather than a phage replicase. Verified absent by searching every file. If the archaeology holds, this project's central measurement was published as enzymology in 2001 and went unnoticed, and the paper moves to V12 at once (Q-021) | for |

#### Version 3.3

Tooling only. **No claim, grade, record or count changed**, and `life diff v3.2` reports no change in any tracked field, which is how that was established rather than asserted.

| Change | Cut |
| --- | --- |
| A query tool, `life`, so the repository can be asked about itself: a record with its references resolved both ways, a thread's claims and conjectures, the questions in work order, what cites a source, and what changed in **meaning** since a tag. Eleven throwaway scripts in one session was the reason | neutral |
| `life orphans` surfaced two facts that had been invisible: 28 of 81 claims underpin no conjecture, and 16 of 20 questions unblock nothing. Neither is a defect on its own; both are now visible and recorded in `TODO.md` as a decision for the author | neutral |
| The conventions of `CLAUDE.md` restated as five skills in the repository, so they are followed rather than remembered. The one worth most, `audit-integrate`, fixes the order that had to be recalled three times: what an audit overturns is written up before what it proposes | neutral |
| A gate that refuses a commit when the checks fail, and also when they pass while a regenerated file is unstaged — because the checker repairs a stale build as it compares it, so a refused commit followed by a retry would otherwise record the staleness after all. Eight paths tested, and the test found a wrong expectation of mine before it found anything else | neutral |

#### Version 3.2

An external review proposed a research direction and audited this paper against it. The direction is accepted with its scope cost stated; four of the paper's own statements did not survive the review.

| Change | Cut |
| --- | --- |
| **The DNA-competition mechanism is in doubt.** Section 20 is designed around the 1996 explanation that DNA template outcompetes RNA for the polymerase. In later work the cell's own polymerase extended RNA on an RNA template with no visible inhibition by promoter-bearing DNA. The experiment stands as a design; its motivating mechanism does not stand unexamined | against |
| **Two tests called cheapest are not cheap.** A per-copy error rate for an obelisk requires separating technical from replication error, knowing the number of copying cycles, and accounting for selection — none available for an entity whose cycle is not established. A neutral-site comparison between two entities with no detectable homology presupposes a correspondence of positions and a null expectation, which is the hard part | against |
| **Line 13's strong form is wrong on its own terms.** The virus taxonomy code already covers viroids, satellites and capsidless lineages and states that its boundaries may be imprecise, and reporting standards for uncultivated genomes already require much of what this paper proposes. What survives is narrower: rank is a filing decision, most of the catalogue is unsequenced, and four kinds of claim get argued as one | against |
| **A shared motif implies neither the same function nor a separate replicon.** Self-cleaving ribozymes of the kind Line 12 relies on occur in linear virus genomes, where they can support translation initiation | against |
| Three histories are tracked instead of two: the material, the capacity to replicate, and the establishment of a lineage. The age of the components does not settle the age of their functional combination (D-0013) | neutral |
| A known DNA counterpart becomes an asset on a separate track, since without a precursor there is nothing against which to show a functional change. The cost is stated: that track can establish a new channel of inheritance inside a host, never S3 (D-0014) | neutral |
| Detection calibration precedes any rate estimate, and Q-001 is blocked on it (D-0015). In one published comparison three of four pipelines missed a known viroid in a low-signal library | neutral |
| Five questions added: the mechanistic one about sustained copying, whether an RNA or its host is appearing, which appearance events survive a change in the definition of a lineage, whether a pipeline can discover rather than only recover, and the controlled detection test that now comes first | neutral |
| W24: the barrier is access to functions the host already has, rather than the chemistry of copying. It competes with W3 for priority and, unlike W3, a negative result settles it | neutral |

#### Version 3.0 and 3.1

No claim changed in either. Both concern the form of the record, and are listed because the form is what failed before.

| Ver | Change | Cut |
| --- | --- | --- |
| 3.0 | The single manuscript was split by durability: claims as one record each, the decisions that reformulated the hypothesis as dated records that supersede by reference, the open questions with their dependencies, and the narrative by section with its clue tables rendered from the claim records at build time. The extraction was verified at zero differences across all 81 rows | neutral |
| 3.0 | A validator now fails the build when the grade distribution computed from the records differs from what the prose states. It refused two questions marked closed while they carried unfinished work, and the schema gained an *answered* status in consequence | neutral |
| 3.1 | The restructure was audited against itself and nine places were found where the repository described a structure it did not have: paths to files that no longer existed, eight notes parsed into the bibliography as if they were publications, an evidence layer described and never built, and expectations fixed in code so that an honest regrading would have failed the build. Each is closed, and each new check was seen to fail on a deliberately broken input before it was trusted | neutral |
| 3.1 | The what-if register, the register of entities and the open questions joined the claims as individual records, so the counts the prose quotes about them — twenty-three conjectures, sixteen natural records, seven without a demonstrated host — are computed and not asserted. Extraction was verified against the originals: every row identical except two cells, both corrections. Conjecture W21 had listed Section 14.1 among its clues, and no clue carries that number. Record G1 still showed the orphan signature in its signature cell after version 2.6 had withdrawn it in the text beside it | neutral |

#### Version 2.6

The audit of Supplement I. Every row cut against the hypothesis except the last two.

| Change | Cut |
| --- | --- |
| W21 and Q11 corrected: the two models differ at any finite branch length, so the question is not undecidable; what decays is the power of a fixed test. The **total historical** number of origins is non-identifiable, which is a different and sharper result. Origin is establishable retrospectively, so the prospective-only claim is withdrawn | against |
| The claim that acquisition in the same host has never been recorded is **false**: hop latent viroid, twelve plants, three seasons, two of nine previously negative plants positive. The question narrows to appearance against a measured floor with import excluded | against |
| The strong form of Line 14 withdrawn: fifteen of thirty primary papers separate material from capacity, and the earliest paper in the dispute gave a numerical contamination control | against |
| No register record carries the dated double search Supplement E.2 requires. The orphan signature is withdrawn from the Borg record, where 10 of 40 marker families have strong structural hits; the obelisk record is narrowed to the absence of an ancestor outside its own superfamily; two records have no usable structural evidence either way | against |
| The second column of the horizon table was not a well-defined quantity: approach to chance is asymptotic and the published range used different tolerances at its two ends. Withdrawn and replaced with an explicit tolerance | against |
| The multiplicative form of the rate model cannot represent a route that exists only because the biosphere does — which is S2. Recorded as a defect rather than patched. S and C are also not separable from their product | against |
| The sub-0.22-micrometre fraction is not established as low-loss, which is the assumption Section 20 rests on | against |
| Nine citation corrections, including Duchene et al. reclassified from review to original analysis, the prion strain study from three structures to three conformational types from cross-propagation, mitoviruses from a rule to a tendency at 36 of 40, and the wild-yeast prion frequencies replaced with primary counts | against |
| Substitution rates **are** measured for viroid-like RNA, 6.7 to 9.6 x 10^-4 per site per year over fifteen years, which puts the horizon at the fast end: centuries to a few thousand years | neutral |
| Two outstanding citations closed: the 83 percent recovery figure and the primary reference for the mirror-life proposal | neutral |
| The qualifying longitudinal series are identified with accessions, including 98 of 104 iHMP donors with three or more dates, in the series where obelisk-alpha was first found and which has never been examined for circular RNA | for |
| Across thirty primary papers, **none** claims origination from matter that was never alive | for |

### H.1 Changes of position

| Ver | Change | Cut |
| --- | --- | --- |
| 1.7 | The claim split into three strengths, S1 to S3, by whether a new system draws on existing life, on biosphere debris, or on matter that was never alive. Every clue tagged | neutral |
| 1.7 | Clues graded on two axes, certainty and discriminating power, because one axis had conflated them | against |
| 1.7 | The H0b prediction of an empty size range between error ceiling and cell was wrong: nidoviruses and large DNA viruses occupy it. The claim is now conditional on proofreading or a borrowed ribosome | against |
| 1.7 | Line 10 reframed around the absence of bacterial clock calibration rather than short-term rate inflation, which selection and saturation already explain | against |
| 1.8 | Class I and class II separated: not derived and recent, against not derived and of unknown age. Only the first bears on H0a | neutral |
| 1.9 | The three conditions of H0a stated — hereditary, independent, recent — and the evidence sorted by which pair each observation meets. No observation meets all three | against |
| 1.9 | Common ancestry of cells is not evidence of a single origin. A published Bayesian analysis favours a fast origin on a sterile planet, which supports more than one early origin and is silent about the present | for |
| 2.0 | **The central rule changed:** what must be traced is the ancestry of the capacity to replicate, not the ancestry of the sequence | for |
| 2.2 | The question restated as a bound on a rate *r(t)*, with four readings of the record including an intermittent one | neutral |
| 2.2 | Class I and II, S1 to S3 and the three conditions demoted from gates to axes. Version 1.9's requirement of a dated appearance had emptied the register, which disciplines nothing | for |
| 2.2 | H0b demoted from a claim of the paper to one of six explanations of the single tree | neutral |
| 2.2 | The falsifiers, W3, step 2 and the conclusion were still phrased against the superseded sequence rule, making one finding simultaneously a hit and a refutation. Resolved in favour of the newer rule, at the cost that a precursor search can no longer end the hypothesis by finding precursors | neutral |

### H.2 Corrections against the primary literature

| Ver | Correction | Cut |
| --- | --- | --- |
| 1.7 | The formal test of universal common ancestry (Theobald 2010) withdrawn as support; its critics cited instead | against |
| 1.8 | The negative in-cell test was Biebricher and Luce 1996, not the authors of the 2020 result, and the cause proposed was competition from DNA template, not the cellular environment in general | neutral |
| 1.8 | Obelisk genome size is 730 to 1340 nt; a replicative host is demonstrated for one lineage | neutral |
| 1.8 | Ambivirus diversity is 345 unique sequences and 81 complete circular genomes after clustering, not the pre-clustering figure above 2,500 | against |
| 1.8 | Parakaryon myojinensis is a class II candidate by its discoverers' own reading | against |
| 1.8 | Clue 4.4 strengthens: all three stop codons reassigned in three unrelated lineages, by different molecular means in each | for |
| 1.8 | Viroid de novo emergence is family-specific; rod-like Pospiviroidae structures were difficult to fix in simulation | against |
| 1.8 | The direction of descent between the HDV and CPEB3 ribozymes rests on two sources, and the paper establishing the family's distribution does not address direction | neutral |
| 2.0 | Retrozymes downgraded from level 3 to level 2-3: the locus carries a promoter, so the RNA pool has two possible sources | against |
| 2.0 | The obelisk clue corrected: the 2026 survey concerns hot springs in Japan, a separate 2025 survey the ocean. The reference to seawater beneath the Ross Ice Shelf could not be confirmed and is withdrawn | against |
| 2.1 | **Prions.** Mammalian prions in cell culture mutate, respond to changed conditions by selection among variants, and become diverse again after cloning. The limit is on the number of reachable states, not on whether selection acts. Line 11 renamed accordingly | against |
| 2.1 | Obelisk circularity is an inference from assembly, not a demonstration of a covalently closed molecule; the discoverers' own wording adopted | against |
| 2.3 | Step 8's standing complaint that no method exists for comparing activity with reads is false. Activity labelling with sorting is mature | against |
| 2.3 | Q4's obstacle: seeded-amplification assays are already used on soil and water, and matrix inhibition is quantified | neutral |

### H.3 Results recorded against the hypothesis

| Ver | Finding | |
| --- | --- | --- |
| 1.7 | Klosneuvirus translation genes proved to be piecemeal host acquisitions, weakening W11 | |
| 1.7 | The Black Queen Hypothesis accounts for dependence on a borrowed ribosome without separate origins | |
| 1.8 | Roughly one qualifying RNA-extension read per 100,000 in wild-type bacteria, from which the authors infer possible suppression in cells | |
| 1.8 | Both positive controls for de novo replicator formation carry a contamination caveat stated by their own authors | |
| 1.8 | The closed-case base rate entered as an explicit prior: of seven candidates examined to a conclusion, none resolved in favour of independent origin | |
| 1.9 | The cluster-count test withdrawn. The null model shows sequence data cannot count origins of such replicons beyond a horizon of a thousand to a million years | |
| 2.3 | Structural darkness in the predicted-structure archive is concentrated in small clusters covering some 4 percent of proteins — what divergence predicts, not a separate genealogy at abundance | |
| 2.3 | A re-analysis raised annotation of one metabolomics data set from 9 percent to over 50 percent by assigning dark signals to reactions during measurement. The nanobacteria lesson in a second discipline | |
| 2.3 | A 2009 analysis finds no plausible situation in which the early Earth's habitable zone was fully sterilised, removing the cleanest mechanism for a gap in *r* | |
| 2.3 | Four of twelve questions called unasked were already answered, one duplicated a published proposal, one was borrowed from another field | |

### H.4 Additions of method

| Ver | Addition |
| --- | --- |
| 1.7 | Section 2, the null model: the standard view in its own terms, with one falsifier per claim. Section 3.3, the error ceiling across 50 estimates for 28 entities. Section 4, the three measured rates of birth. Line 12 and W15 |
| 1.8 | Four claims, four standards: an RNA detected, copied, replicating, and a replicon originating. Section 20, the designed experiment with its own falsifier. Orphan claims to be dated to the databases searched. Supplements D and E |
| 1.9 | Section 20.6, water with nothing living in it. Supplement F, ten variants of the hypothesis. E.2, the expected-absence control |
| 2.0 | Section 4.3, three published systems in which a replicator arose from identified non-replicating nucleic acid — the paper's only level 4 records. Section 4.4, the forty-year dispute over template-free synthesis, previously cited in one direction only. Section 20 split into two arms, DNA retained and depleted |
| 2.1 | A three-part test for any claimed origin: a trace of origin, the order of events within one experiment or series, and continuity of the new unit. Joining two independent publications does not satisfy part 2 |
| 2.2 | Line 13 and Line 14. Section 21.4, a seven-entry description to use in place of a rank. Section 22.3, Q1 as a procedure. Section 23, the authors' own two analyses. Section 24, twenty-five deficiencies. Section 25, the model of the rate. Supplement B restored as a specification |
| 2.3 | Supplement G, the search pass against the twelve questions, with its own verdict table and its two incomplete searches recorded |

### H.5a Figures and code, added in version 2.5

| Ver | Change |
| --- | --- |
| 2.4 | The satellite comparison rebuilt from specification and reproduced exactly; code, inputs and checksums deposited |
| 2.5 | The retrozyme count reclassified from *unaudited* to *not reproducible*: the fragments were assembled contigs and assembly is not deterministic, so the denominator cannot be recovered by anyone. The matching rules are implemented so that a fresh measurement applies the same ones |
| 2.5 | Figures 1 and 8 drawn. Figure 8 is computed from the clue tables, which makes the discrepancy it carried for four passes structurally impossible. Figure 1 was redesigned as small multiples after a layout check found five label collisions in the first draft |
| 2.5 | A harness for the 50 missing error-load rows, which checks a filled table against every aggregate Section 3.3 asserts |
| 2.5 | A top-level README, so the repository states what the documents are and which numbers are reproducible |

### H.5 The paper's own analyses

| Ver | Analysis | Outcome |
| --- | --- | --- |
| 2.2 | GenBank DQ975201 against four deposited satellite records | 11 substitutions and one indel from the satellite WL, 96.23 percent identity across the internal region. The case closes as descent; the substitution count in all earlier versions was ten, following the source's text against its own figure |
| 2.2 | 212 retrozyme fragments against the complete host genome | 202 matched within three operations. Record R2 tightened further towards transcription |
| 2.3 | Twelve literature searches against Section 22 | Three of twelve novelty claims survived |

### H.6 Outstanding, carried forward

| Item | First recorded |
| --- | --- |
| ~~Figure 8 not redrawn.~~ **Closed in version 2.5.** Generated from the clue tables by `analysis/make_figures.py`, so it follows a regrading automatically. The correction it carried for four passes — nine fully discriminating clues shown as nine A rather than seven A, one B, one C — is now structurally impossible | raised 1.9, closed 2.5 |
| ~~Figure 1 draws the ladder and its crossing.~~ **Closed in version 2.5.** Redrawn as four independent axes in small multiples, with nothing joining a row across columns and every mark on the openness axis hollow, since no bound on reachable states has been measured for anything | raised 2.2, closed 2.5 |
| Supplement B's 50 rows not regenerated from the cited rate tables | 2.2 |
| Moody et al. 1994 full text unread. **Searched and not obtained in version 2.6**, with the queries recorded; the abstract names neither the isoacceptor nor the clone length, and the 135-nucleotide figure sometimes attached to this record belongs to a different paper | 1.9 |
| The ten unmatched retrozyme fragments not examined against raw reads | 2.2 |
| ~~Q11 not checked.~~ **Closed in version 2.6 and it overturned the claim.** The number of roots represented by sampled RNA is recoverable in principle but with no uniformly powerful test; the total historical number is non-identifiable; and origin is establishable retrospectively, so the earlier wording was wrong in both halves | raised 2.3, closed 2.6 |
| ~~The 2026 mirror-life proposal cited through secondary reports.~~ **Closed in version 2.6.** The primary publication is identified; it proposes a screen and reports no detection and no validated field threshold | raised 2.3, closed 2.6 |
| ~~The 83 percent cell-free RNA recovery figure has no reference.~~ **Closed in version 2.6.** It is 83.1 plus or minus 6.5 percent, n = 3, calibrated on ribosomal RNA, with a named primary source | raised 2.0, closed 2.6 |
| ~~The package behind the satellite comparison of Section 23.1 is not in hand.~~ **Closed in version 2.4.** The comparison was rebuilt from the five public accessions and the stated alignment rule, reproduced every figure to the second decimal place, and its code, inputs and output are deposited in `analysis/` | raised and closed 2.4 |
| **The retrozyme count of Section 23.2 is not reproducible.** The package exists only as a link to a conversation library, and the 212 fragments were assembled contigs: re-assembly from the same reads does not return the same set, so the denominator cannot be recovered by anyone. Reclassified in version 2.5 from *missing package* to *not reproducible*, which is a stronger statement against the paper. The matching rules are implemented in `analysis/retrozyme_matching.py`; what is outstanding is a fresh measurement, which needs the read accessions and an assembler | 2.4, reclassified 2.5 |
| **The 50 rows of the error-load table.** A harness exists at `analysis/error_load.py` that checks a filled table against every aggregate Section 3.3 asserts, so the remaining work is transcription from the cited rate tables, with the `unit` column taken from the source row by row | 2.2, harness added 2.5 |
| No independent second grading of the register, recommended since 1.7. Unchanged: the audit of version 2.6 checked searches and citations, not the two grading axes, which still need a second person | 1.7 |
| ~~The structural clustering not applied to the register's records.~~ **Done in version 2.6, against the paper.** No record of the sixteen carries a documented dated double search; three records changed, and the orphan signature is withdrawn from the Borg record | raised 2.3, closed 2.6 |

| **No calibrated detection limit exists for any circular RNA in a matched matrix.** Until one does, a prior negative in any series means "not detected by this method" and bounds nothing | 2.6 |
| **No measurement of free environmental polymerase activity after natural lysis**, in activity per litre with cells, particles and vesicles distinguished. This is the supply term Section 20 depends on | 2.6 |
| **No half-life for a free RNA fraction in natural sediment.** Figures exist for sediment DNA and for ribosomal markers in water, and neither fills this field | 2.6 |
| **The sub-0.22-micrometre fraction is not established as a low-loss setting**, which is the assumption Section 20 rests on. The matched comparison of whole water against filtrate, scored for loss of a replicator before propagation, has not been done | 2.6 |
| **The product of supply and loss has never been measured against biological density**, and the two factors are not separable from it. The loss side alone has a measured gradient | 2.6 |

**One rule adopted in version 2.2 and restated here because this table is where it bites.** No new record enters the register while a comparison already named in the programme stands undone. Both analyses in H.5 had been outstanding for three versions while new records were being added.
