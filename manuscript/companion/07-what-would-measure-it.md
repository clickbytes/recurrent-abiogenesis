## 7. What would measure it

### 7.1 The measurements that would enter a candidate

The classification has no natural candidate because two measurements have not been made on any natural object. Each is specific.

**A genealogy.** Resemblance against generations back needs a record of which object came from which, and no natural object of the table has one. For particles that form, grow and break in a vessel it could be made: follow the parts of one object, and ask whether what distinguishes one family from another is still there after the second division. A resemblance that does not fall with depth enters a candidate.

**A turnover with a property kept.** One object followed through the replacement of its own material, with the replacement measured by a label and a property measured before and after, under the four conditions of Section 3.4. A marine gel is the natural object to ask. A number well above one enters a candidate.

**The experiment that would join the two halves.** After five passes the table holds one strong form and one weak one, and they are in two different systems: droplets that outlast their material and do not divide, and populations that pass a difference on and lose it. A candidate for a beginning needs both in one object. The experiment is therefore specific: droplets maintained through the replacement of their material, as the fuel-fed ones are, that also divide, with single droplets followed, and with what a daughter keeps of its parent's difference measured for more than two divisions.

**What would count against.** The statement in steps can be held to something small, and it can fail. A single natural object followed through the replacement of its material with a property kept, or a genealogy in which resemblance does not fall with depth, would enter a candidate. Their continued absence where they are looked for is a result against.

### 7.2 The rate of entry into replication competence

The claim of Section 5 has a quantity of its own. It has not been measured, and this subsection says what measuring it requires, in the order the project's own decisions impose.

**The rate at which an ordinary nucleic acid in a defined enzymatic setting becomes a productive template for a separate molecule, against a measured process background.**

Four constraints, each from a decision taken when the project got something wrong.

**The primary axis is *cis* against *trans*.** Whether the product templates the synthesis of a separate molecule, or only elongates its own folded-back 3′ end. Nothing else in the design matters until a read-out that tells them apart has been validated. This is first because a record was once written on the strength of a sentence that describes the wrong one.

**A closed vessel does not remove arrival; it makes it measurable.** Closure sets influx to zero from the moment of closure. Templates present at the start, their later activation, and material carried in during preparation all survive it — the last empirically, since apparently spontaneous amplification has been traced to RNA in laboratory air. The background must be calibrated for the whole preparation and read-out, not the enzyme alone (D-0018).

**It is not *p*.** The quantity is a transition rate in one enzymatic setting. The step from it to a rate at which life arises is an argument this project has not made (D-0019).

**It does not bear on independent origins** (D-0021, Section 6.1).

### 7.3 What the scale buys, so that a null result means something

A hundred reactions of ten microlitres run for a day give an effective exposure of 0.024 litre-hours. A clean zero from them bounds the rate at about 1.1 × 10⁶ events per litre-year at a perfect detection probability, and weaker in proportion as that probability falls. `analysis/exposure.py` computes it.

Whether that bound is worth having depends entirely on the rate one hoped to exclude, and **that number has never been stated.** Stating it is the one input the measurement cannot be designed without, and it is a judgement rather than a calculation.

### 7.4 The cheaper things, in order

**Distinguish a beginning from a conferral.** Section 6.2 is the objection that could make this claim empty, and answering it is literature work. The method: assemble a set of entries into competence that are known to be conferred — helper arriving, host allele changing, silencing lifting — and check whether the main paper's test, with the fourth part added in version 4.3, classifies them correctly. That is a calibration of the instrument against known negatives, which is what the main paper's Line 13 demands of everyone else's catalogues and has never applied to its own.

**Read the class in full.** Every figure in Section 5.6 is at reading level *search extract*. The pSC101 paper, the indel-rate paper and the defective-genome literature have not been read by anyone here.

**Record what each register record's replication is conditional on.** The register states one term of the relation for all 21 records and the other for none. For most the honest entry will be that nobody looked.

~~**Trace one laboratory product end to end.** Public data exist in which one product might be followed from a particular DNA molecule to a first distinct complementary strand, and that strand shown templating.~~

**Closed in version 4.9, and negatively. The public data cannot carry it.** Both sequencing libraries for the chosen condition were identified, with their runs, samples and read counts. What the archive does not record is which DNA molecule produced a strand, or which strand was then used as a template. The deposited metadata do not even establish that the two samples came from one vessel, and if they did, finding both polarities at the end still would not say which came first.

One detail is worth carrying because it invalidates an identifier this project had been using: **the authors number RNA species within each sample, so the entry numbered 4 is a 59-nucleotide reference on day 1 and an 87-nucleotide one on day 5.** The number does not track a molecule across samples, and no exact match for the later reference appears among the four published day-1 entries for that condition — which leaves open whether a rare species or an intermediate was present and undetected.

More reads could refine the abundance estimate and would be compatible with several histories of which strand acted as a template, so the case is closed rather than paused. It reopens if a record ties a selected precursor to a first separate product and tests that product's templating in the same traced reaction. The audit is at `analysis/jain-s20c-provenance.md` with SHA-256 sums for every file it read.
