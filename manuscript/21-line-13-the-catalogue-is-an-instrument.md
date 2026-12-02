## 21. Line 13: the catalogue is an instrument


This line is new in version 2.2 and originates as an objection to the paper rather than a clue for it. Earlier versions used taxonomic novelty as a signal: ten viral realms, obelisks with no rank, a genus that proved polyphyletic. Supplement E.6 then established the opposite rule, that a rank records a filing decision and is not evidence about ancestry. Line 13 takes that rule seriously enough to turn it on the whole catalogue, including the parts this paper leans on.

The claim is not that the classification of organisms is wrong. It is that the classification is an instrument with a response function, that nobody has measured the response function, and that this paper's register is a sample drawn through it. Four properties of the instrument matter, and each has a measurement attached.

### 21.1 Four ways the catalogue constrains the answer

**It files before it asks.** A new entity receives a rank when it is described, and the question of its ancestry is settled by where it was filed rather than by evidence gathered for the purpose. The Asgard archaea moved from superphylum to phylum to kingdom while the organisms stayed the same; ambiviruses received a phylum in 2024; obelisks have no rank and are filed as an enigmatic taxon. *Measurement:* for a defined set of recently erected higher taxa, record whether a formal test of placement was published before, with, or after the rank. The prediction of this line is that the rank usually comes first.

**It is negative where it should be positive.** Whole categories are defined by absence: non-coding, subviral, satellite, defective, non-cellular, unculturable. A negative definition cannot be a hypothesis about what something is, and it collects unlike things. Three of this paper's classes are of that kind, and so is the convention of Section 7.1 by which anything without a ribosome falls outside life. *Measurement:* count the entity classes in current use whose diagnosis is a lack, and ask of each whether any positive property is shared across its members.

**Most of its content has never been tested by sequence.** Clue 9.2 states this for extinct species. It is also true of a large part of the living catalogue: taxa named from morphology, from culture characters or from a single specimen, with no record in the sequence archives. These are the only places in the catalogue where an unplaced lineage could still be sitting, because everything sequenced has already answered the question. *Measurement:* join the public taxonomy to the public sequence archives and report the unsequenced fraction by kingdom and by date of description. This is question Q2 and it needs a few days of work on files anyone can download.

**Filing is practically irreversible.** Once an entity is inside a family, nobody re-asks. The reopened cases in this paper's own record were reopened by outsiders or by new technology, never by routine revision. *Measurement:* count placements reopened per year against placements made per year. A ratio near zero means the catalogue cannot correct the error this paper cares about.

**Measured in version 5.38, question Q-043.** The set of species with no taxon at a rank was counted in the twelve master species lists of 2015 to 2025 (`analysis/ictv_revisions.py --unplaced`). The reading that unplaced means *not yet placed* is not supported: the number of species with no realm rose from 438 in 2019 to 636 in 2023 while the list grew, and fell, to 485, only in the revision of 2024 that gave taxa to 173 of them; in every pair of releases after 2019 but that one, 97 to 100 percent of the followed species with no realm still had none. ~~Nor is placement a ratchet, which the phrase above, *practically irreversible*, does not allow for: species that had a taxon at a rank and had none in the next release number 33 at the realm in 2019, 106 at the order and 57 at the family in 2021, and 56 at the family in 2024, and at the family the unplaced set went from 19 species to 2,078 between the lists of 2020 and 2021.~~ **Corrected in version 5.140, when the proposals the lists name were read (question Q-043).** The counts stand and the reading of them does not. The 33 that left a realm in 2019, the viroids and the one deltavirus, had stood in it for one release by a clerical error: the committee's correction says their inclusion was at no time "proposed or intended by the authors, or discussed by the EC or its subcommittees". No species has left a realm that anyone meant it to be in, so at the highest rank placement has so far been a ratchet. The 106 and 57 of 2021 and 55 of the 56 of 2024 are tailed phages left without an order or a family when the committee abolished or promoted their groups: an order of 2,814 species and two families of 1,166 and 625 are in the list of 2020 and not in that of 2021, and the counts here are of the species that can be followed by name across that year. The families made by the shape of the particle, the committee writes, "have been repeatedly shown not to be monophyletic". Groups made by form were taken apart, which is this section's point made by the catalogue itself, and the species wait for families made from genomes. The viroids are 45 of the 520 species with no realm in 2025, 8.65 percent of them against 0.26 percent of the list, about thirty-four times over-represented; two families whose names mark them as satellites hold 226 of the 520. **This says where the unplaced are and how the set moves. It does not say why any object is unplaced,** which is in proposals that were not read, and a species with no realm is one nobody has placed, not one shown to be unrelated to anything. Four predictions written in advance for this measurement (Q-043) did not hold as worded. **Version 5.140:** why the viroids have no realm is now read from the committee's document. The realm of RNA viruses is for those that "use cognate RNA-dependent RNA polymerases (RdRps) for replication", which "precludes the inclusion of viroids and HDV, which both use host cell enzymes to replicate their genomes". They are left out by a criterion, and nothing in it is a finding about their descent.

### 21.2 What follows, and what does not

What follows is modest and useful. The empty cells of the register in Supplement D.2 are not observations of absence until the response function is known, which is why that supplement declines to choose between the two readings it offers. The same applies to the pattern that occupancy falls as complexity rises: it may be what nature contains, or what homology-free search can currently reach.

What does not follow is any licence to treat an unusual organism as a candidate. This line removes a kind of evidence from both sides. If rank is not evidence about ancestry, then novelty of rank is not evidence for this paper either, and version 2.2 withdraws the residual use of it in clue 4.1, which is now read as a statement about how virologists file replication genes and not as a count of beginnings.

### 21.2a What the existing standards already do, added in version 3.2

Two qualifications belong here, both found by a review that was looking for the opposite.

The virus taxonomy code already covers viroids, satellite nucleic acids, viriforms and named capsidless lineages, and **states explicitly that the boundaries of its conceptual space may be imprecise.** So the absence of a new kingdom is not evidence that the subject has been overlooked, and the presence of an entity in the taxonomy is not a claim that its origin is settled. The strong form of this line — that the catalogue cannot accommodate what this paper points at — is wrong on its own terms.

Reporting standards for uncultivated viral genomes already require the data source, the genome quality, the identification tools, the analysis parameters and any host prediction. The record fields this paper proposes should be read as an extension of that practice, not as a replacement for it. Where this line still has force is narrower and survives both: a rank records a filing decision, most of the catalogue has never been tested by sequence, and **the levels of description get mixed** — a new taxon, a new channel of inheritance, a new unit of selection and an independent origin of a lineage are four claims needing four kinds of evidence, and they are routinely argued as one.

### 21.3 Where doubt of this kind is unproductive

A paper built on doubt should say where doubt stops paying, or it licenses anything. Four cases, stated as plainly as the rest:

1. **Common ancestry of sequenced cells.** The universal genes are related by descent, and no catalogue artefact touches that. Section 10.3 already withdrew a citation that argued it too strongly in this paper's favour.
2. **Sequence identity as a record of descent.** Where long sequences match, descent is the only explanation (Section 11.1). Doubting this would make every claim in the paper unformulable, including its own.
3. **Pasteur at the scale he worked at.** Sterile broth does not generate microbes. The scale argument of Section 8 is about a planet and does not license doubting the flask.
4. **Morphological and immunological criteria.** The nanobacteria case settled this: appearance, serial passage, growth curves and budding shapes are all reproducible by mineral chemistry. Doubt directed at the catalogue must not become confidence in what a microscope shows.

The distinction the paper draws is between doubting a record and doubting an inference. Records of what was observed are usually reliable; inferences about ancestry, age and placement attached to them are often assumptions, and those are the ones worth reopening.

### 21.4 What to use instead of a rank

An objection to a classification is worth little without a replacement, and the replacement should not be another classification. What the question in this paper needs is not a better place to file an entity but a description of the entity that can be compared across kinds, so that a protein state, an RNA molecule and a consortium of cells can be set side by side without first deciding which of them is alive.

Seven entries do that work, and they are deliberately a description rather than a score. No weight is attached and no total is computed, because a single number would recreate the problem the section is about.

| Entry | What it records |
| --- | --- |
| Reliability | Whether the entity's existence has been reproduced, and by whom |
| Carrier and demonstrated range of heredity | What holds the inherited difference, and how many distinct heritable states have actually been observed rather than assumed possible |
| Unit of propagation | What is reproduced: a sequence, a fold, a composition, a cell, a network, an assembly |
| Division of labour | Which of energy, building blocks, replication, translation and compartment the entity supplies, and which a partner supplies |
| Demonstrated variation and innovation | The range of variation observed, and under which conditions |
| History: settled and unsettled | What is established about the ancestry of the sequence, and separately about the ancestry of the capacity to replicate |
| The study that would change the assessment | One specified observation, in either direction |

Three consequences follow for this paper. The ribosome convention of Section 7.1 becomes one entry in the fourth row rather than the boundary of the subject. The register in Supplement D can hold a prion, an obelisk and a multicellular bacterial consortium without ranking them against each other, which it currently does only by leaving the comparison unmade. And a record with little information is visibly a record with little information, instead of becoming a candidate by elimination, which is the failure mode the closed cases of Supplement D.5 all share.

The card is not a contribution to taxonomy and makes no claim about relationships. It is a form for recording what has been shown, and its purpose is to stop the absence of data from counting as evidence of independence.

**Added in version 5.127, from question Q-039: this line is one link of four.** The route by which a recent beginning could pass unseen asks four things of one object: molecules shared with everything else, a familiar form, a filing by that form, and an age taken over from the group it is filed in. This section argues the third. A filing is documented for four of the 21 records of the register, and for the viroids what it documents is an absence: two families of their own and, since 2019, no realm above them, so that there is no group whose age they could take over. Of the ten objects of the index placed at formation or maintenance, nine are filed nowhere. No object of either list has the four together.
