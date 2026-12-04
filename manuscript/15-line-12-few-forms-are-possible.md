## 15. Line 12: few forms are possible


This line asks a question the rest of the paper leaves implicit: if life arises more than once, does it have more than one way to look?

The answer appears to depend entirely on length. At the scale of a functional motif, the same solutions are found again and again, including from random sequence in a test tube. At the scale of a gene, they cannot be.

### 15.1 Clues

<!-- claims: thread=T-12 -->

**Upgrade test.** The question has a measurable answer. Run independent in vitro selections from separate random pools and record the longest functional structure recovered more than once. The hammerhead core, a few tens of nucleotides, is recoverable. A ribosomal RNA, about 1,500 nucleotides, is not: there are 4^1500 sequences of that length, which no pool can sample. Somewhere between lies a threshold, and a viroid of 399 nucleotides sits in the unmeasured interval. **Added in version 5.128, the basis of that figure** (`analysis/pool_arithmetic.py`, question Q-042; counted on stated assumptions, not measured): a laboratory pool of a million million to ten thousand million million random molecules is expected to hold any one given run of 21 to 30 fixed positions and no longer one, and a mole of molecules 43. What the count turns on is how many positions must be right together, and not how long the molecule is. A ribosomal RNA is out of reach on that count if more than two in a hundred of its positions must be right together, and a viroid of 399 nucleotides if more than eight in a hundred; how many must be, for either, is not a figure this paper holds, and that is what the interval is unmeasured in.

**A correction to how a shared motif may be read, from version 3.2.** Self-cleaving ribozymes of the kind this line relies on have since been reported in **linear** RNA virus genomes, where they can support the initiation of translation. The same motif therefore implies neither the same function nor a separate replicon. For a candidate this means its full context has to be established — whether it is part of a longer molecule, a product of that molecule's processing, or a unit with a cycle of its own — before a shared motif is read as evidence about the history of anything but the module. A shared ribozyme may record the history of one module; the history of the system around it needs separate data.

### 15.2 Where convergence stops

| Scale | Can an independent origin arrive at the same thing? | Evidence |
| --- | --- | --- |
| Building blocks: amino acids, nucleobases, one handedness in a biosphere already full of it | Yes | Clue 12.4; abiotic synthesis generally |
| Functional motifs of tens of nucleotides | Yes, demonstrated in a test tube | Clues 12.1, 12.2, 12.3 |
| Parts of the genetic code | Possibly | Clue 12.5, disputed |
| Cell form ~~and genome size~~ under identical selection | Yes, within known life | Clue 8.6 ~~and 12.6~~ **(corrected in version 5.149: clue 12.6 was corrected in version 5.77 and no longer says that two lineages reached a small genome independently; this row had gone on citing it)** |
| A gene of several hundred nucleotides | Unknown. This is the open question | None |
| A ribosomal RNA of about 1,500 nucleotides | No | The size of sequence space |

**The sources of this table, row by row (version 5.149, question Q-040).** The table is this paper's own and carried no source for a row. Each row rests on clues, and a clue is read no further than its source was.

| Row | What it rests on, and how far read | What is the authors' judgement |
| --- | --- | --- |
| Building blocks | clue 12.4, `glavin2025`, abstract | that one handedness is taken over from a biosphere already full of it: no source. The same abstract says the chiral amino acids of the sample were "racemic or nearly so" |
| Functional motifs of tens of nucleotides | clue 12.1, `salehiashtiani2001`, abstract; clue 12.2, `zheludev2024`, full text; clue 12.3, `schuster1994`, abstract | *demonstrated in a test tube* is clue 12.1 alone. That a laboratory pool holds a given run of 21 to 30 fixed positions is a computation of this paper (version 5.128) and not a measurement. **Added in version 5.176 (question Q-042):** one more demonstration, at a larger size, which no clue cites: a ligase whose minimal catalytic domain is 93 nucleotides, among those isolated from random sequence (`ekland1995`, abstract). Its pool size and whether two selections recovered it are not in the abstract |
| Parts of the genetic code | clue 12.5, `yarus2009` and `koonin2009`, abstracts; certainty C | *Possibly* |
| Cell form under identical selection | clue 8.6, `dvorak2014`, abstract | none. The genome size has no clue behind it since version 5.77 |
| A gene of several hundred nucleotides | none | the whole row. The one count made here near that size, of two ribozymes of 70 to 90 nucleotides, found at most about 16 shared positions beyond chance (version 5.139) |
| A ribosomal RNA of about 1,500 nucleotides | none | the reasoning from the size of sequence space, computed in version 5.128: a mole of molecules is expected to hold a given run of 43 positions |

Every clue this table cites but 12.2 is graded as not discriminating since versions 5.143 and 5.146. The table says what is possible, which is what such a clue establishes.

### 15.3 What this line gives the hypothesis, and what it takes away

**The length is kept as a ceiling on what is certain (added in version 5.63, on the author's decision).** The threshold in length that Sections 15.2, 15.3 and 16.5 use may be the wrong variable: the abstracts of published selections hold two motifs of similar size that were reached with very different ease, which a length does not separate (Q-042). The paper keeps the length as the ceiling on what independent origins are certain to reach, and does not replace it by an abundance per motif.

It gives two things. First, an independent origin inside today's biosphere would not look alien: it would use the same bases, the same handedness and the same small repertoire of folds, which answers the objection that no second form of life has ever been spotted. Second, ~~it removes the need to explain why obelisks and viroids share a motif without sharing ancestry; repeated invention of a short motif is the expected outcome, not an anomaly.~~ **Corrected in version 5.163, on a result of version 5.96 that this section had not taken in (question Q-038):** it offers one reading of why obelisks and viroids share a motif and no detectable likeness of sequence, which is that a short motif is invented again and again. It does not show that they do not share ancestry. A test made here on four RNAs that every cell inherits could not tell two of them from independent arrivals once their close relatives were set aside. A likeness of form without a likeness of sequence is therefore also what known descent looks like at a distance, and it cannot be read as a sign of separate invention.

It takes away the hope of an easy diagnosis. If forms converge at small scale, then a newly arisen replicator and a degenerate fragment of an existing genome will look alike, and the only thing that separates them is the question in Section 2.1: is there a precursor, or not? Convergence makes the hypothesis more plausible and harder to prove at the same time.

That trade is the honest shape of this line, and it is why the programme in Section 18 is built around precursors and dates rather than around looking for something strange.

One consequence runs against the reading a reviewer of this line first proposed. If short motifs are found again easily, it might seem that the absence of relatives for an obelisk means less than we claimed in clue 3.3. The opposite follows. Convergence is demonstrated at the scale of tens of nucleotides and is impossible at the scale of a ribosomal RNA. An obelisk is about a thousand nucleotides, which is above the demonstrated range by ~~a factor of thirty~~ **(corrected in version 5.176: a factor of about eleven if the ligase of 93 nucleotides that an abstract gives, recovered from random sequence, is counted, `ekland1995`; the thirty rested on a hammerhead core of a few tens of nucleotides, which is this paper's own round figure and not a measured length)**, so convergence does not explain its lack of relatives and the standard explanation must still rest on divergence beyond recognition. Line 12 does not weaken clue 3.3; it tells us which explanations are left.

**Added in version 5.127, from question Q-039: this line is one link of four.** The route by which a recent beginning could pass unseen asks four things of one object: molecules shared with everything else, a familiar form, a filing by that form, and an age taken over from the group it is filed in. This section argues the second. In the tables of that question a form shared with a group is documented for four of the 21 records of the register, and for three of the four only because the object is the structural family itself. No object of the register or of the index has the four together.

**Added in version 5.165, from question Q-038: the likeness inside a family of self-cleaving ribozymes is, for most families, nested and not flat.** The first test of this (version 5.96) failed its own check and gave no verdict. A second method, chosen on constructed alignments and committed before it read any family, called all twelve RNAs that cells inherit nested, and of ten self-cleaving ribozyme families that could be read, eight nested, two not told and none flat. Among members no more than 80 percent alike, a neighbour by one half of the molecule is a neighbour by the other, which descent leaves and independent arrival does not. This runs against the reading of this line, that a shared form without shared sequence is a sign of separate arrival: for these families the likeness is nested. It does not say that a family has one origin, since a family can hold several arrivals each followed by descent, and since a family in a database is gathered by likeness. It thins with distance, to 2 of 6 groups at 70 percent against 8 of 11 controls, and the hammerhead family of clue 12.7 is not told at the level read.

**[Added under task T-0362.]** *Sense note (task T-0362): "inherit" here is ambiguous between `heredity:sequence` and `heredity:composition`; see [VOCABULARY.md](../docs/VOCABULARY.md).*
