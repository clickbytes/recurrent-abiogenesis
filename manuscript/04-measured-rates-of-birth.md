## 4. Measured rates of birth


If heredity keeps arising, it arises at some rate. Three rates have been measured. All three are S1: the new system was built from the parts of an existing one.

| System | Measured rate or event | How | Tag | Source |
| --- | --- | --- | --- | --- |
| Yeast prion \[PSI+\] | 5.8 x 10^-7 per cell per generation, which is 0.579 appearances per million generations with a 95% interval of 0.459 to 0.746, from 18 replicates | Fluctuation test; the authors also found that genetic mimics account for up to 80% of phenotypes involving nonsense suppression, and those mimics appear at 2.34 per million generations, interval 2.04 to 2.77 — four times the rate of the prion state itself | S1 | Lancaster et al. 2010 |
| Satellite RNA of cucumber mosaic virus | One appearance after at least eight serial passages of a cloned virus; none after eleven passages of a second strain | Serial passage from molecularly cloned transcripts; the abstract calls the sequence unique among known satellites; the full text reports ten substitutions and one change in length relative to the known satellite WL1 (sequence deposited as GenBank DQ975201) | S1 | Hajimorad et al. 2009 |
| RNA replicated by T7 polymerase | Species generated from substrate with no template added, differing between runs | Prolonged incubation of the enzyme with nucleotides; none of the species was found in cells expressing the same polymerase | S1 | Biebricher and Luce 1996 |

### 4.1 What the rates do and do not establish

The prion figure is the only one that is a rate in the proper sense. It gives the order of magnitude at which a new hereditary state appears in a population that is not selected for it: roughly one cell in two million per generation. A population of 10^9 yeast cells therefore contains hundreds of new prion lineages at any time. This is heredity coming into existence, repeatedly, under measurement.

One arithmetic step makes the figure concrete. A dense culture holds about 10^9 cells per millilitre, so a litre holds about 10^12 cells. At 5.8 x 10^-7 per cell per generation, that litre produces on the order of 600,000 independent appearances of this one prion state in a single generation. The number is for one protein in one species under laboratory conditions and should not be extrapolated to the biosphere without measurements that do not exist. It is given to show the scale at which a measured origination rate operates, against the laboratory total of 1,000 litre-years in Section 8.1.

The satellite RNA is the most interesting case for S2 and the most contested. Its sequence is identical to no known satellite, which is what the abstract means by unique, and it is close to one: the full text reports ten substitutions and one change in length relative to the satellite WL1, an appearance in two passage series, and that contamination was not fully excluded (Hajimorad et al., 2009). A satellite that close to a known one is most simply a member of an existing satellite lineage, present below the limit of detection or introduced, and a new variant arising from an earlier satellite population has been described in this same virus (Perez Alvarez et al., 2003). Later work on a different satellite found small RNAs and genomic fragments in tobacco that resemble it, with no complete precursor and with the direction of transfer left open (Zahid et al., 2015). The two studies concern different satellites, and setting them side by side does not amount to an observed origin.

That open direction is not a formality, because transfer in the opposite sense has been demonstrated in this virus: a sequence of cucumber mosaic virus RNA1 occurs as DNA integrated in the soybean genome, confirmed by DNA sequencing, and produces small RNAs (da Fonseca et al., 2016). It concerns the viral genome rather than a satellite, so it does not settle the satellite's history. It does establish that plant-virus sequence similarity can arise by transfer *into* the host, which is the explanation a precursor search must exclude before a host locus can be read as the origin of a replicator. The case therefore illustrates both the phenomenon we are looking for and the discipline required to interpret it: a sequence new to its observers is not thereby a new beginning of replication.

The T7 result is the cleanest demonstration that replicating sequences need no ancestor of their own kind, and the clearest illustration of its limits. That is its authors' reading: whether such products arise with no template at all has been disputed for fifty years (Section 4.4), and this paper does not settle it. Those limits belong to two separate experiments and are easily run together.

The polymerase is a product of evolution. Separately, and thirty years ago, the question was put to living cells: Biebricher and Luce examined intracellular RNA from *Escherichia coli* overproducing T7 polymerase against uninduced controls and detected neither distinctive RNA species nor RNA recoverable by T7-dependent amplification. The authors of the 2020 emergence result did not test cells at all, and state no reason why the process could not occur in one. The negative result is the 1996 one, and the cause its authors proposed was specific: competition from DNA template, which their in vitro work showed the polymerase prefers, together with inhibition by the general nucleic-acid load of the cytoplasm. That proposed cause was not established mechanistically, and one negative experiment under one set of conditions is not proof of universal absence.

A second line now points the same way. Galls and colleagues demonstrated general RNA-templated extension by the cell's own multisubunit polymerase in vitro, then searched existing wild-type sequencing for the signature and found roughly one qualifying read in 100,000, from which they infer possible suppression in cells. That endpoint is extension rather than sustained replication, and the enzyme is not T7, so it is a convergent hint and not a measurement.

**And version 3.2 read it as undercutting the mechanism this paper built on. Version 3.6 withdraws most of that reading.** The 1996 negative was explained by competition from DNA template, and Section 20 is designed around that explanation: look where polymerase is free and no chromosome competes for it. The 2025 work reports that RNA-templated extension by the cell's own polymerase **did not appear to be suppressed by the presence of a promoter-containing DNA template** — the authors' words, read in full text, at 10 nM DNA and 85 nM polymerase with 1 mM nucleoside triphosphates for 15 minutes.

Three things stop that from undercutting the 1996 explanation, and a verification audit found all three:

| What 3.2 did | Why it fails |
| --- | --- |
| Set the two results against each other | **Different enzymes.** 1996 is T7, a single-subunit phage polymerase; 2025 is the multisubunit polymerase of *E. coli*. Neither result is evidence about the other's enzyme |
| Read 1996 as *DNA blocks RNA replication* | **It does not say that.** RNA initially lost the competition with DNA and its amplification later prevailed. What DNA inhibited was a different endpoint: the appearance of an amplifiable product in a reaction with no RNA template added |
| Treat *not suppressed* as a measurement | It is an **observation at one concentration pair**, not a fitted inhibition curve against rising DNA at fixed input RNA |

What survives is narrow and still worth having: there is no demonstration that a cellular polymerase is prevented by DNA from extending RNA on an RNA template. Section 20's motivating mechanism is therefore **unsettled rather than refuted**, which is a weaker claim than version 3.2 made and a different one from version 3.0's.

The barrier may lie instead in whether the product of a first copying can become a productive template for a second, which is a different question in a different place, and Q-016 is the question for it. Version 3.6 can name a candidate for the limiting step, from the 1996 paper's own kinetics: at 1 µM enzyme the authors fit about **80 seconds for binding and synthesis against about 600 seconds for release of the complex.** Release, not synthesis, is the slow step — and self-priming on a folded-back 3' end, which Section 4.4 records for two of these enzymes, produces exactly the hairpin that does not release. ~~Version 3.6 called it the mechanism common to three of these papers~~; Q-028 found in version 3.9 that it is not common to all three.

This changes where S2 stands, and in a direction that helps the programme rather than the claim. The step that fails is not debris in the environment; it is the inside of a living cell, for a stated and testable reason. If that reason is right, the cell-free extracellular fraction is the one setting where the purified-system result could hold in nature, because it is the one place with polymerase released by lysis and no chromosome competing for it. Section 20 turns that into an experiment, and records the obstacle that the same debris pool supplies: extracellular DNA, which on this reading is what wins the competition. **That reading is now in doubt for the reason given above**, so Section 20 should be read as a well-specified experiment whose motivating mechanism is contested, rather than as the experiment the mechanism requires.

### 4.2 The rates that have never been measured

| System | Rate needed | Why it has not been measured |
| --- | --- | --- |
| Obelisks | Appearance of a new clade per host population per year | Discovered in 2024; no clade dated, no mutation rate published |
| Viroids | Appearance per host population per year | Only within-population mutation measured, never origination |
| Protein-state heredity outside cells | Appearance per litre of environmental sample | No assay exists that would detect it |
| Any replicon in nature with no precursor | Appearance per litre-year | Never searched for; step 10 of the programme |
| Any replicon lineage in nature, of any ancestry | Appearance and loss per host per year, from repeat sampling | The data exist and the measurement has never been made; question Q1 of Section 22 |

The last row is the number the hypothesis actually needs. Nobody has an upper bound on it, because no experiment has been run that could have produced one.

**Two limits on that row, established in versions 3.2 and 4.0 and stated here in 4.1.** An appearance in a sample series is an origination or an arrival, and no depth of sequencing separates the two, so the row can yield an upper bound on origination and never a measurement of it. And an origination in this sense — a lineage acquiring the capacity to be copied — is not thereby an independent beginning, because competence can be reassembled from parts that had it before (D-0021).

### 4.3 What the rule in Section 2.1 was measuring, and what it should measure

The rule above disqualifies a candidate whose sequence can be traced to a host. Section 1.4 says the opposite about materials: use of ready-made molecules does not disqualify. Version 1.9 left those two statements side by side without noticing that they pull against each other, and the literature reviewed for version 2.0 shows exactly where they part.

The property that defines a replicator is not its sequence. It is the capacity to be copied. That capacity has a history of its own, and the two histories can separate. A sequence can descend from a host molecule while the capacity to replicate does not, because the host molecule did not replicate. Three published systems were read by this paper as recording precisely that; the table gives what their authors concluded, and the test below gives what the paper can now show.

| System | Starting material, identified | What the authors concluded |
| --- | --- | --- |
| RQ135 RNA, 135 nucleotides, isolated from a reaction with no RNA added | Segments homologous to ribosomal 23S RNA and to the replication origin of phage lambda, unrelated to the genome of the virus whose enzyme copied it | The features that let the enzyme recognise a template are not confined to viral RNA and can appear by recombination among RNAs that ordinarily occur in cells (Munishkin et al., 1991) |
| A replicable RNA cloned from untemplated reactions | A transfer RNA of *Escherichia coli* | The RNA arose by the evolution of that transfer RNA into a replicatable template, and not by synthesis from the nucleoside triphosphates present (Moody et al., 1994) |
| Hundreds of novel replicons generated by a transcription polymerase | DNA seeds | Novel replicons originate from DNA seeds through transcription, generation of repeats, and selection (Jain et al., 2020) |

~~The three are thirty years apart, use two different enzymes, and agree. In every case the starting material was a known molecule of the existing biosphere that was not itself a replicator, and in every case the product was.~~ **That is what the three sets of authors concluded, taken by this paper from two abstracts and one full text. It is not something the paper can show**, for the reasons given after the rule.

**The rule this paper now adopts.** A candidate must be shown to have no ancestor *that replicated*. Shared sequence with a host molecule disqualifies a candidate only where that host molecule is itself a replicator. Where it is not, a shared sequence is evidence about the material and not about the lineage, and the case belongs in S1 or S2 rather than outside the register. This is a weaker rule than the one in Section 2.1 and a more exacting one to apply, because it requires a statement about the precursor's behaviour and not only about its sequence.

Under the old rule all three systems above were derived and none was a candidate. Under the new rule all three were read as observed origins of a replicator, at evidentiary level 4, in vitro, and Section 1.2's second strength rested on them.

~~All three.~~ ~~One.~~ **None. Corrected in version 3.6 and again in version 3.9.** A verification audit asked what each level 4 claim rests on. For the 1991 and 1994 systems the answer is an abstract reporting that the product's provenance was *inferred from its sequence*, which is not an identified non-replicating precursor observed in the vessel, and neither full text has ever been obtained. Both are now level 3. The 2020 system was read in full — with its supplementary tables, obtained in version 3.9 — and it does not reach level 4 either, because the reaction that demonstrates copying in trans contains no added template and the reaction containing the identified precursor does not establish what served as template. Part 2 below requires one experiment, not two. The two laboratory records added in version 3.5 did not reach it, and one has since been lowered again to level 2 (L4; Section 4.4 and Q-028).

**A test in three parts.** Any claim of an observed origin must pass it, this paper's own records included. It was drawn up after the satellite case of Section 4.1 turned out to rest on two studies of two different satellites.

1. **A trace of origin.** Material from before the replicator appeared contains a recognisable precursor. The similarity exceeds what chance would give, and other possible sources of the sequence have been considered.
2. **The order of events.** The earlier precursor and the later propagated unit are linked within one experiment or one series of samples. Two independent publications set side by side do not supply that link.
3. **Continuity of the new unit.** Copying and transmission of its own variants are distinguished from continued production of similar molecules by the host. Repeated production is not a line of descent.

**A fourth part is missing, and version 4.2 found it by being asked whether anything sometimes replicates and sometimes does not.** The three parts above presuppose that the transition is a change in the molecule: part 1 asks for a precursor in material from before the replicator appeared. A large class of nucleic acids replicates in one setting and is inert in another with **no change to the molecule at all** — satellites and deltaviruses needing a helper, virophages needing a co-infecting giant virus, prophages before and after induction, endogenous elements according to the host's silencing, plasmids outside their host range. The sharpest case is a plasmid's minimal replicon whose boundaries are **conditional**: a 310-base-pair fragment carrying only the origin and its binding sites replicates autonomously once the *host's* topoisomerase I gene is mutated (Miller, Ingmer and Cohen, 1995; read as a search extract).

Such an event satisfies all three parts. The precursor is identified and did not replicate; it is linked to the propagated unit within one experiment, being the same molecule; and continuity of the new unit can be shown. **And nothing began.** An existing capacity was permitted. So the three parts are necessary and not sufficient, the paper has no criterion that excludes permitted capacity, and no record may be read as an origin on the strength of the test alone. Q-029 carries this, and what the missing part should say is a reformulation and therefore a decision not taken in the version that found the gap.

**No system in this paper meets all three parts, and version 3.9 is the first to say so.** Two of the three laboratory records rest on abstracts and are unverified. The third has been read in full and **fails part 2**: its copying in trans and its identified precursor are in different reactions. No natural record meets part 2 either, and that, rather than any argument about sequence, is why none of them reaches level 4. The criterion is the same in both places, which is the only reason the register is worth anything.

### 4.4 The dispute this paper had not cited

Versions up to 1.9 cited the template-free reactions of Section 4 in one direction only. The claim has been contested for forty years and the paper should say so.

**Version 3.6 read these rows as one mechanism. Version 3.9 has the answer, and it is narrower.** Two defects introduced with that reading are also repaired here: an unsubstituted format token stood in the text, and the paragraph had been inserted between this table's header and its rows, so the table has rendered broken since version 3.6.

Q-028 was commissioned to ask whether three of the entries below describe the same thing — elongation of a molecule's own folded-back 3' end — in three different enzymes. They do not quite.

| System | What the audit found |
| --- | --- |
| 2018, T7 | **Mostly cis** where the data can decide: 783 of 993 and 478 of 630 extensions match the molecule's own sequence exactly. The remaining 21 to 24 percent fail the filter and may be cis as well. A separate 97 percent figure concerns a four-base complementarity window in products of 31 nucleotides or more, which is a weaker claim |
| 2025, *E. coli* RNAP | **Cis for the main substrate, and trans extension demonstrated** between two primers each inert alone. No replication of the product |
| 2001, *E. coli* holoenzyme | **Unassignable from the abstract**, which attributes autocatalytic profiles to *both* products and reports intramolecular elongation separately, tying neither to a product nor to a phase. L4 stays at level 2 on the absence of a distinction, not on cis being established |

So the fifty-year dispute does not resolve into one mechanism. What version 3.9 can say is that **the strongest form of the claim — RNA appearing and then propagating by copying other molecules — is nowhere demonstrated in this table**, while intermolecular synthesis is real and is narrower than propagation.

| Year | Finding |
| --- | --- |
| 1975 | Highly purified replicase incubated without added template produces self-replicating RNA; the authors argue the templates are generated during the lag phase (Sumper and Luce) |
| 1983 | An enzyme preparation stripped of one subunit produces no detectable RNA without added template; the authors conclude the earlier reaction was replication of undetected contaminating RNA (Hill and Blumenthal) |
| 1986 | Enzyme prepared by the 1983 method is also capable of synthesis without added template, and condenses nucleoside triphosphates into roughly random oligonucleotides (Biebricher, Eigen and Luce) |
| 1991 | Spontaneous synthesis is template directed, and the immediate source of template RNA can be laboratory air (Chetverin, Chetverina and Munishkin) |
| 1993 | Products are 30 to 45 nucleotides with no detectable homology to the virus or to the host; contamination is judged very unlikely (Biebricher, Eigen and McCaskill) |
| 2001 | The same claim with **a cellular enzyme**: EcorpG from template-free incubation of *E. coli* holo RNA polymerase with the four standard substrates, amplifying autocatalytically. The authors also report that a few RNA strands sufficed to trigger an amplification avalanche, which is the contamination objection in their own words (Wettich and Biebricher; abstract only) |
| 2018 | The 3' additions long treated as non-templated by T7 are shown to match the sequence of the existing RNA: **self-templated extension**, not untemplated synthesis (Gholamalipour and colleagues) |
| 2025 | The mechanism in a cellular polymerase, read in full text: for the main substrate the 3' end **folds back and pairs with upstream bases in the same molecule**, giving an intramolecular duplex of 1 to 2 base pairs which the enzyme extends. **Version 3.9 corrects what version 3.6 made of this.** The same paper does show intermolecular extension: two labelled primers, each inert alone, extend on one another when mixed, and the authors write that *"RNA-templated RNA extension can occur in trans"*. What it does not show is the product serving as a template in turn, so there is extension in trans and no replication, and the word *attempt* refers to separating the two modes within one reaction (Galls and colleagues) |

The dispute is not settled, and this paper does not settle it. Two consequences follow for the argument. First, the weakest form of the claim, that RNA appears from free nucleotides alone, is the form under attack, and it is not the form the hypothesis needs. ~~Second, the three systems of Section 4.3 are unaffected by it: an RNA assembled from identified cellular sequences is not explained by trace contamination with a replicator, because the identified precursors do not replicate. The contamination objection makes the stronger claim harder and leaves the useful one standing.~~ **Second, corrected in version 4.1:** that sentence assumed the three systems of Section 4.3 showed identified non-replicating precursors becoming replicators, and under the test of that section none of them does. The one read in full carries opposite-polarity cores in its input libraries at about 0.15 percent of reads, so trace template is a live question there as well. What stands is narrower: an RNA whose sequence is assembled from identified cellular segments is not simply a contaminating copy of a known replicator.

One further result belongs here. Fragments of a replicable RNA, themselves unable to replicate, are converted into replicable molecules by non-homologous recombination in a cell-free system containing only the enzyme and nucleotides, and the joining step has been observed in the absence of any protein (Chetverin et al., 1997). The acquisition of the capacity to replicate is therefore a chemical event that can be studied directly, which is what Section 4.3 requires of a candidate.

**Two limits on that result, from version 4.0.** It reports a frequency — at most 150 colonies from 2.7 × 10⁹ molecules of each fragment, about 10⁻⁷ per molecule — and no rate, because the forty-five minutes in its protocol are a preincubation in magnesium-free buffer before the enzyme is present. And both fragments came from an RNA that had replicated before, so what was acquired may be organisation that already existed: an acquisition of competence, and not thereby an independent beginning (D-0021).
