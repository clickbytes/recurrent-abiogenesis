# Recurrent Abiogenesis on Earth — Supplements

Companion to the manuscript assembled at `build/paper.md`. Section numbers cited here refer to it.

## Supplement A. Clues by kingdom


The hypothesis draws on every part of biology. This index shows which clues come from where, and which well-known oddities are not clues because sequencing has placed them in the tree.

| Domain or kingdom | Cases used as clues | Clue numbers | Looks like a clue, but is placed in the tree |
| --- | --- | --- | --- |
| Animals | Aldabra rail; canine transmissible tumour; contagious cancers of shellfish; marbled crayfish; Big Bird finch lineage; prion diseases of mammals; the Underground mosquito as a counter-example | 3.1, 8.1, 8.5, 8.8, Section 13.4 | Dendrogramma (a siphonophore); Henneguya (a cnidarian without a mitochondrial genome); Micrognathozoa; Xenoturbella; Salinella and the maker of Paleodictyon, both demoted in Section 12.1 |
| Plants | 62 origins of C4 photosynthesis; Mimulus peregrinus; viroids and their error ceiling; satellite RNA of cucumber mosaic virus | 3.6, 8.2, 8.8, 10.1, 11.2, Section 4 | Sapria (a parasite that lost 44% of conserved genes) |
| Fungi | Snowflake yeast; prions of wild yeast and their three structures; the measured appearance rate of a yeast prion; narnaviruses and mitoviruses; ambiviruses | 3.2, 3.4, 3.5, 8.4, 11.3, Section 4 | Fungal classes known only from sequence |
| Protists and algae | Paulinella; the nitroplast alga; Chlamydomonas under predation; Blastocrithidia nonstop; hosts of klosneuviruses | 4.4, 8.3, 8.4, Section 19.2 | Hemimastigophora; Provora; Solarion; Monocercomonoides |
| Bacteria | Prion of Clostridium botulinum; hosts of obelisks; vesicles and L-forms; bacteria with both lipid pathways; RNA cages; Inocles; variant codes; polyphyletic Synechococcus; convergent streamlining of Prochlorococcus and SAR11; cicada symbiont; tuberculosis; Desulforudis; buried sediment microbes; shape-matched cyanobacterial fossils; the long-term evolution experiment | 3.2, 3.3, 4.4, 4.5, 4.6, 4.8, 5.4, 8.6, 8.7, 8.9, 10.3, 10.6, 10.7, 11.6, 12.6 | Candidate phyla radiation; symbionts with genomes near 50 kb; Thiomargarita; the arsenic bacterium |
| Archaea | Unrelated replication enzymes; split tRNA genes of Nanoarchaeum; Borgs; Sukunaarchaeum as the limit of reduction | 4.3, 4.5, 4.7 | DPANN; Asgard archaea; every sequenced archaeon |
| Viruses and replicators | Ten realms; giant viruses; recoded phages; obelisks in gut, mouth, hot springs and ocean water; viroid-like RNAs; hammerhead ribozymes in obelisks; nidoviruses and their proofreading enzyme; the hidden RNA virosphere; fast clocks and assumed co-divergence | 3.3 to 3.6, 4.1, 4.2, 4.4, 4.9, 4.10, 6.2, 6.3, 10.4, 10.5, 11.5, 11.7, 12.1, 12.2, 12.7 | None: these are outside the tree by definition |
| Unplaced | Parakaryon; the unsequenced majority of extinct species | 9.1, 9.2 | Prototaxites, demoted in Section 12.1 |
| No organism | Laboratory replicators; template-free RNA; mineral and protein complexes; composition-inheriting networks; the RNA sequence-to-shape map; abiotic chemistry in rock, lakes, lightning and spray; asteroid samples; scale; sterile niches | Lines 1, 2 and 5; 3.7, 11.4, 12.3, 12.4, 12.5 |  |

### A.1 Why sequenced oddities are not clues

Version 1.3 lists 70 unusual cellular organisms, from an archaeon with a genome of 238 kilobases to a bacterium a centimetre long. Each shares the genetic code, the ribosome and universal proteins with all other cells, and each stands on rung 4. They show what reduction, merger, deep branching and fast speciation look like, so that a real candidate can be told apart from them.

### A.2 The proposal that some organisms are younger than 100,000 years

It is correct for species and for lineages derived from cells: seven of the nine young lineages charted in version 1.3 lie below that age. It is unmeasured for replicators, which is where the hypothesis needs it. It is not supported for any cell as a separate origin.

### A.3 Which kingdom the hypothesis actually needs

On the evidence assembled here, none of the cellular kingdoms can supply a candidate, because every cell examined is sequenced and placed. The clues that discriminate come from the replicators, from the methods we use to look, and from the chemistry of short RNA. A reader who wants to test the hypothesis should ignore the organisms entirely and work on obelisks, viroid-like RNAs and prions.

## Supplement B. The error-load calculation


Section 3.3 and the Declarations both cite this supplement, and it was absent from the working file through versions 1.9 to 2.1. Version 2.2 restores it as a specification rather than as a table, because the row-by-row values were not carried forward and inventing them would be worse than recording the gap.

**What the calculation is.** For each entity, errors per genome per copy is the product of the published per-site mutation rate and the genome length in nucleotides. Nothing else is computed. The quantity is Drake's per-genome rate, applied across replication chemistries rather than within one.

**Inputs.** Per-site rates and genome lengths from the virus compilation of Sanjuan et al. (2010) as maintained by that author online; the viroid rate of Gago et al. (2009); the bacterial and phage figures of Drake (1991). The genome size of *Escherichia coli* used in the calculation rests on general knowledge rather than on a cited record, which is stated in the verification record and should be replaced with a citation.

**What the restored supplement must contain, and does not yet.** One row per estimate, 50 in all, each carrying: entity; class; accession or strain where the compilation gives one; per-site rate with its units; genome length; the product; the unit of measurement, which is the critical column, because a rate measured per cell infection covers several rounds of copying and overstates the per-copy load; and the source row in the compilation. Until that table exists, the four aggregates below are the whole of the calculation available for checking.

A harness for the table is deposited at `analysis/error_load.py`. Run without a table it prints the schema, the sources to fill each block of rows from, and every aggregate the filled table must reproduce; run against a table it recomputes the quantity and reports each of this section's claims as satisfied or contradicted. So the outstanding work is transcription rather than reconstruction, and whoever does it will know immediately whether the result still supports what Section 3.3 says. The one row available as a worked example, the viroid at 2.5 x 10^-3 per site over 399 nucleotides, gives 0.9975 — the 1.00 this section reports.

| Class | Estimates | Median errors per genome per copy | Range |
| --- | --- | --- | --- |
| Viroid | 1 | 1.00 | 1.00 |
| RNA viruses and retroviruses | 39 | 0.20 | 0.007 to 4.6 |
| DNA viruses | 9 | 0.005 | 0.001 to 0.026 |
| Bacterium (*Escherichia coli*) | 1 | 0.0025 | 0.0025 |

Three further figures from Section 3.3 belong to the same calculation and need the same table to be checkable: six of the 50 estimates exceed one error per genome and all six are per-infection rates; of the eleven estimates measured per strand copying, the highest is the viroid at 1.00 and the next 0.70; the entities span 399 nucleotides to 4.6 megabases.

**Two cautions on the calculation itself, from the review of version 2.2.** The units are not fully commensurable: per-copy, per-infection and per-generation rates are different quantities, and the table mixes them with only the per-infection cases flagged. And repeated estimates for one entity are not independent tests, so 50 estimates do not carry the evidential weight of 50 measurements; the entity count of 28 is the better denominator. Neither caution changes the pattern the section reports, and both reduce how firmly it can be stated. *U* = 1 is not a universal threshold derived from first principles: it is where the published estimates stop, and selection, mutation effects and the organisation of replication all bear on where a given system's limit actually lies.

## Supplement C. Catalogue of cases


Not in this file. The catalogue of 71 cases — 9 bacteria, 9 archaea, 10 protists and algae, 9 fungi and related lineages, 9 plants, 10 animals, 4 unresolved or fossil cases and 11 cell-free systems — is held in the compiling author's working dossier, which is not part of this document set. It is kept beside this document set as `sources/study_1.txt`, with its original per-case notes and verification marks. Those marks predate the two grading axes of version 1.7 and the rule of Section 4.3, so they are not a current ranking and carry no weight as evidence. Supplement A.1 states why the sequenced organisms in that catalogue are controls rather than clues. The pointer is recorded here so that the gap between Supplements B and D is a known absence and not an oversight.

## Supplement D. Register of entities of undemonstrated descent


This supplement lists the entities whose descent from known life has not been demonstrated. It is compiled separately from the argument above and its criteria are neutral: a sceptic applying them would compile the same list. A place on it is a statement about the state of knowledge, never a finding.

A fuller working version of this register, with the sources attached record by record and the full verification ledger, is maintained separately. What follows is what a reader needs in order to check the claims in this paper.

### D.1 The entry gate

A record enters the candidate classes only if all three hold.

1. It exists at molecular or microscopic scale.
2. Its descent is undemonstrated. Status **T** means sequence was examined and the question stayed open. Status **N** means no sequence was ever obtained; N records are listed but never ranked.
3. It carries at least two independent signatures from the list below. One signature is oddity; two are a pattern.

| Code | Signature | What counts |
| --- | --- | --- |
| OR | Orphan content | Coding capacity with no detectable homolog, with both a sequence search and a structural search named and run, each dated to the databases used |
| NC | No universal core | No ribosomal RNA, and no ribosome required for its own replication |
| NH | No hallmark gene | No recognisable polymerase or capsid lineage |
| NP | Not placeable | No shared marker at all, as distinct from a long branch |
| MI | Minimal information | Function specified by under about 2,000 nucleotides |
| RC | Recurrence | The same solution in unrelated lineages, with no shared sequence beyond the functional core |
| HU | Host unknown | No replicative host demonstrated |
| HF | Homology-free discovery | Found by a search that did not presuppose similarity to known life |

Every record also carries the evidentiary level of Section 1.4, from 1 for detected to 4 for an established origin.

### D.2 The grid

Rows are degree of complexity; columns are the source of the machinery the entity uses, corresponding to the three strengths of Section 1.2.

|  | H: machinery of a living cell | D: biosphere debris | F: never-living chemistry |
| --- | --- | --- | --- |
| M: catalytic motif, under 100 nt | M1 hammerhead, M2 HDV-like and CPEB3, M3 twister, pistol, hatchet | empty | empty |
| R: non-coding replicon | R1 viroids, R2 retrozymes, R3 the unassigned circular RNA set, R4 DmlaVdlRNA1, R5 CCAV (contested) | empty | empty |
| P: replicon with orphan protein | P1 obelisks, P2 ambiviruses, P3 zeta viruses, P4 betaviroid-like RNAs, P5 deltaviruses | empty | empty |
| C: cell-like body | C1 Parakaryon myojinensis (N) | empty | empty |
| X: heredity not in nucleic acid | X1 yeast \[PSI+\] | empty | empty |
| G: giant extrachromosomal element, up to about 1 Mb | G1 Borgs | empty | empty |

Two features of this table are the register's principal result.

**Every occupied cell is in column H.** Each candidate was found inside, or beside, a living cell whose machinery it uses. Not one was found replicating on environmental debris alone. Column D, where S2 would have to live, is empty of observations, and Section 20 is the experiment that would fill or close it.

**Occupancy falls as complexity rises.** The class a reader expects to be full, cell-like bodies, holds one unrankable record. Two readings stay open and the register does not choose: either short replicators are what can actually arise repeatedly, which is what Section 3.3 would predict, or they are what homology-free search can currently find, and the pattern is an artefact of method.

### D.3 The records

| ID | Entity | Size | Signatures | Level | Kill criterion |
| --- | --- | --- | --- | --- | --- |
| M1 | Hammerhead ribozyme | 50-60 nt | RC, MI, NC | 3 · *found in part* | Shared neutral-site history across the lineages carrying it |
| M2 | HDV-like and CPEB3 ribozymes | 70-90 nt | RC, MI, NP | 3 · *found in part* | Sequence evidence that members across domains share neutral-site ancestry |
| M3 | Twister, pistol, hatchet | 40-70 nt | RC, MI, HF | 3 · *found in part* | A single origin plus transfer, reconstructed from flanking sequence |
| R1 | Viroids | about 250-400 nt | NC, NH, MI | 3 · *not found in the source* | Derivation of a family from a named retrozyme lineage |
| R2 | Retrozymes, described in plants by Cervera et al. 2016, with *Jatropha curcas* among the host genomes carrying them | 150-700 bp | NC, MI | ~~3~~ **2-3. The field and this cell said 3 until version 5.21, while this record's own kill criterion, Section 23.2 and the revision history had said 2-3 since version 2.0.** · *found in part* | Proof the circles are transcription products, not autonomous. Downgraded to level 2-3 in version 2.0: the retrozyme long terminal repeat carries a promoter that directs transcription of the locus (Lezzhov et al., 2022; Lezzhov et al., 2025), so the observed RNA pool has two possible sources and RNA-to-RNA replication is inferred rather than separated from transcription |
| R3 | Unassigned circular RNA set | median monomer 165 nt | NC, NH, MI, HF, HU | **1** · *not compared with the source* | Per cluster, assignment to a known lineage or proof of cellular origin |
| R4 | DmlaVdlRNA1, grapevine | 767 nt | NC, NH, MI | 2 · *not compared with the source* | A DNA counterpart, or homology to a known lineage |
| R5 | CCAV (contested) | small | HF, HU | **1** · *not compared with the source* | Proof it is a host circular RNA, already the leading explanation |
| P1 | Obelisks | 730-1340 nt | OR, NC, NH, NP, HF | 2-3 · *found in part* | Any detectable Oblin-1 homolog **outside the obelisk superfamily**, at sequence or fold level. Narrowed in version 2.6: a structural relative *within* the group now exists, since the globular domain of a hot-spring Oblin-1 superposes on the obelisk-alpha model at 3.817 A against 12.670 A for the best database hit, while the best external search score was E = 0.31. So the record stands on the absence of an ancestor outside the family, not on the absence of any relative |
| P2 | Ambiviruses | about 1.5-5 kb | NC, MI, HU | 2-3 · *differs from the source* | Full placement of the polymerase in established lineages |
| P3 | Zeta viruses | 324-999 nt | NC, MI, HU | 2-3 · *found in part* | Assignment of the reading frames to a known protein lineage. **Qualified in version 2.6:** the only structure work on these reading frames is prediction with pTM of 0.16 to 0.24, described as low-confidence by its own authors, and no external database search is reported. No orphan claim can rest on it in either direction |
| P4 | Betaviroid-like RNAs | 286-685 nt | NC, MI, HU | 2-3 · *found in part* | As P3. **Qualified in version 2.6:** the only structure work on these reading frames is prediction with pTM of 0.16 to 0.24, described as low-confidence by its own authors, and no external database search is reported. No orphan claim can rest on it in either direction |
| P5 | Deltaviruses | about 1,700 nt | NC, NH, MI | 3 · *found in part* | Identification of the cellular RNA the delta antigen derives from |
| C1 | Parakaryon myojinensis | about 10 x 3 um | NP, HU | **N** · *found in part* | A second specimen yielding placeable sequence |
| X1 | Yeast prion \[PSI+\] | no genome of its own | NC, NH | 3 · *found in part* | None available; what is contested is whether it bears on origins |
| G1 | Borgs, linear elements of Methanoperedens archaea | up to about 1 Mb | NH, HU | 2 · *found in part* | Placement of the shared backbone genes in an established lineage of archaeal plasmids or viruses. **Partly met in version 2.6, against this record.** Joining the 40 single-copy marker families to the published structure-search sheets shows that **10 of the 40 have a hit above 200 bits with median pLDDT above 70 in at least one of seven genomes** — markers 1, 3, 6, 12, 15, 19, 21, 24, 25 and 32, with marker 1 reaching 1,108 bits against PDB 2P6R_A. The backbone cannot be described as lacking relatives, and the orphan signature OR is withdrawn from this record. Added in version 2.1. Mostly hypothetical proteins and a distinct evolutionary origin were reported in 2022; nanopore sequencing then gave 13 complete linear genomes sharing 40 backbone genes in two clades, with Borg cytochrome and surface-protein genes expressed above the host's own (Al-Shayeb et al., 2022; Schoelmerich et al., 2024). The host is inferred from sequence similarity, co-occurrence and CRISPR targeting, not demonstrated, which is why the record is at level 2 |
| L1 | RQ135 RNA, from an untemplated reaction | 135 nt | Origin observed; precursors identified and non-replicating | ~~4~~ **3. Lowered in version 3.6.** The level 4 claim was ours and it was never verified. Level 4 in this paper requires an identified precursor, shown to be non-replicating, in the same vessel as the product (the requirement as it stood in version 3.6; the definition is the test of Section 4.3, which has had a fourth part since version 4.3; note added in version 5.7.1). The abstract of Munishkin and colleagues documents **inference of the product's provenance from its sequence** — segments homologous to 23S ribosomal RNA and to the replication origin region of phage lambda — which is a different thing and a weaker one. Sequence homology identifies what the material resembles, not that it was present and incompetent in that reaction. *Continued below the table.* | Evidence that a replicating precursor was present in the reaction |
| L2 | Template derived from a transfer RNA of E. coli | not established | Origin observed; precursor identified and non-replicating | ~~4~~ **3. Lowered in version 3.6, and this record had been contradicting itself.** Its own kill criterion already said the full text could not be obtained and that "both the identification of the tRNA and the completeness of the controls remain open" — while the frontmatter claimed the paper's highest evidentiary level. Only one of those can be right. The abstract attributes one sequenced clone to evolution from an *E. coli* transfer RNA, which is again provenance inferred from sequence rather than a non-replicating precursor observed in the vessel. *Continued below the table.* | As L1. **The full text could not be obtained** after a search recorded in Supplement I, so the record still rests on the abstract, which attributes one sequenced clone to evolution from an *E. coli* tRNA. The abstract names neither the isoacceptor nor the clone's length, and the figure of 135 nucleotides sometimes attached to this record belongs to RQ135 from a different paper. Both the identification of the tRNA and the completeness of the controls remain open |
| L3 | Replicons generated from DNA seeds by a transcription polymerase | various | Added genomic DNA was present in the reaction and supplied part of the sequence of a subset of RNA products. The reaction did not include a system for copying the DNA. | ~~4~~ **3. Lowered in version 3.9, and with it the paper's last record at evidentiary level 4.** *Continued below the table.* | Two, and neither is contamination in the ordinary sense. *Continued below the table.* |
| L4 | EcorpG, an RNA obtained by **template-free incubation of holo RNA polymerase from *Escherichia coli*** with ATP, CTP, GTP and UTP — the four standard substrates, with no inosine and no manganese substitution. It showed an autocatalytic amplification profile at a rate in the range of other RNA replicons, was single-stranded with extensive internal base pairing and a low melting point, and its sequence was built from permutations of motifs in both polarities separated by short oligo(A) and oligo(U) clusters. The authors found evidence of 3'-terminal elongation on an intramolecular template and no double-stranded product (Wettich and Biebricher, 2001; abstract only). | Heterogeneous; the authors read the different lengths as replication intermediates. | None assigned. The record is here for what it demonstrates, not as a candidate for undemonstrated descent. | ~~3~~ **2. Lowered in version 3.6, and the reason was in this record's own text.** *Continued below the table.* | Two now, and the second was added in version 3.6. *Continued below the table.* |
| K1 | Two products of the same line of work, grouped because they share the feature that matters: **the template pool was deliberately supplied and the conditions were not those of a cell.** *Continued below the table.* | About 125 ± 25 nucleotides for the 1973 product; heterogeneous for EcorpI. | None. These are controls on what selection can produce, in the sense of Supplement D.6, rather than candidates. | 3. Replication demonstrated, origin not. The material was made for the experiment, so there is no prior function to have been exapted and nothing about ancestry to establish. | Not applicable: no claim of origin is made here. What would change the record is a demonstration that either product replicates under cellular ionic conditions with the standard four substrates, which would move it towards L4. |

**L1, level, continued.**

The deposited sequence has been verified directly and is consistent: **X54509.1, 135 nucleotides, 62.2222 percent GC, five runs of three or more A and none of three or more U** in the deposited polarity. That confirms the object, not its origin.

The full text has never been obtained; four retrieval routes are recorded in Q-021. Restoring level 4 requires reading the controls, and nothing here asserts they are absent.

**L2, level, continued.**

The audit of version 3.9 adds one figure and the reason it cannot be used: the abstract reports **up to 100 percent positive reactions**, but that applies to relaxed conditions, carries no denominator, and is not attached to the sequenced clone. A proportion without a denominator is not a measurement.

The product's sequence is not public either: no accession for it was found, and X02682.1, sometimes reachable by searching for it, is the 76-nucleotide tRNA-Val-1(CAC) of *E. coli* — the starting material's family, not the product.

**L3, level, continued.**

The cis/trans audit of version 3.9 was commissioned to ask whether any system shows copying in trans. For this one it found that it does, and the evidence is good: for the Y2 variant, products carry **full reverse-complementary 64-nucleotide cores of the opposite polarity**, with end chemistry — a 5'-triphosphate on a substantial fraction of monomers — that supports new initiation rather than elongation of something already there. The authors' own sentence is *"defined G and C strand sequences with 3' nucleotide extensions serve as templates for RNA replication"*.

**That establishes replication. It does not establish an origin, and the two are not the same record.** The audit's own finding is that they belong to different reactions:

| What was shown | In which reaction |
| --- | --- |
| Copying in trans, with the chemistry to support it | the Y2 assay — and **Y2 came from a separate reaction with no added template**, so that vessel contains no identified precursor |
| An identified, non-replicating precursor — added genomic DNA — supplying part of a product's sequence | the DNA-seeded case, Fig. S20C and Table S5 row 457, where reads of **both polarities** are present at the endpoint but **nothing establishes which molecule was the template** |

Section 4.3 states the test in three parts, and part 2 is decisive here: *"The order of events. The earlier precursor and the later propagated unit are linked within one experiment or one series of samples. **Two independent publications set side by side do not supply it.**"* Two reactions in one publication do not supply it either. The precursor is in one vessel and the demonstrated copying is in another.

So L3 fails part 2 — **which is the same part on which this paper excludes all sixteen of its natural records.** Applying it to the laboratory records and not to the natural ones would be the double standard the register exists to prevent.

**The auditing agent kept this record at level 4** and recorded the gap in the same file, writing that the whole chain from a particular DNA molecule to trans copying on its particular descendant was not shown. I read that as the demotion and they did not; the disagreement is recorded here rather than resolved out of sight, and the facts either of us would need are the same ones listed under the kill criterion.

A second caveat, from the audit's own recomputation of the raw libraries and not from the paper: the input is not clean. In the run labelled *G before*, 1,866 reads carry the full C core — the opposite polarity, present before the reaction at about 0.15 percent of reads. No single read contained both full cores. Whether the complementary strand was physically present in the input tube cannot be settled from this, which is the audit's wording and is the right one.

**L3, kill criterion, continued.**

**For the origin claim.** What would restore level 4 is one reaction in which an identified non-replicating precursor is present *and* the product of that same reaction is shown to template synthesis of a separate molecule. The audit names the specific case: follow one named product of Fig. S20C from a particular DNA molecule to a first distinct complementary strand, and show that strand used as a template.

The follow-up traced the two bulk samples to their deposited libraries. The candidate numbered 4 on day 1 has a 59-nt reference. Entry 4 on day 5 has an 87-nt reference. The published records establish the sampling condition and day but leave individual strand ancestry unresolved. L3 remains at level 3. [Sample provenance for Fig. S20C](../analysis/jain-s20c-provenance.md)

**For the replication claim, which stands.** Demonstration that the opposite-polarity cores recovered in the Y2 assay were present in the input rather than synthesised. The 1,866 background reads make this a real question and not a formality.

**L4, level, continued.**

Version 3.5 recorded, from the abstract, that the authors "found evidence of **3'-terminal elongation on an intramolecular template**" — and did not notice that this describes a mechanism which withdraws the word the record was written for. A molecule extending its own folded-back 3' end is not copying another molecule. It is one molecule, lengthened.

Three papers on three different enzymes describe the same mechanism:

| Paper | Enzyme | Mechanism as the authors state it |
| --- | --- | --- |
| Wettich and Biebricher, 2001 | *E. coli* holo RNAP | 3'-terminal elongation **on an intramolecular template** |
| Gholamalipour and colleagues, 2018 | T7 | 3' additions match the sequence of **the existing RNA**; self-templated |
| Galls and colleagues, 2025 | *E. coli* RNAP | the 3' end **folds back and pairs with upstream bases in the template**, giving an intramolecular primer:template duplex of 1 to 2 base pairs, which the polymerase extends |

The third was read in full text and the quotation is verbatim; its figure legend calls the attempt to separate *cis* from *trans* an attempt.

So level 2, template-directed synthesis demonstrated, replication not. **Version 3.9 states this more carefully than version 3.6 did.** Version 3.6 called the abstract self-contradictory: autocatalytic amplification on one hand, intramolecular elongation on the other. The cis/trans audit read it again and the right word is **unassignable**. The abstract attributes autocatalytic profiles to *both* products, EcorpI and EcorpG, and separately reports evidence of intramolecular elongation, tying neither to a particular product nor to a particular phase of the reaction. Nothing in reach distinguishes them, so level 2 stands on the absence of a distinction rather than on cis being established for this product.

Strand-count growth, passages, dilutions, controls and the number of reactions that succeeded all remain unverified, and the full text is still unreachable after further attempts recorded in Q-021.

**L4, kill criterion, continued.**

**Contamination.** Demonstration that the product was amplified from trace RNA already present. The authors supply the reason this is hard to exclude, in their own words: the reaction was highly sensitive, and a few RNA strands sufficed to trigger an amplification avalanche.

**Mechanism.** Demonstration that the product is only self-elongated and never serves as a template for a separate molecule would remove this record from the replication literature altogether. Conversely, a product shown to template synthesis **in trans** would restore it. Either way the measurement is the same one Q-022 was designed around, which is why the *cis* against *trans* distinction became that question's primary axis in D-0019 rather than one of its controls.

**K1, entity, continued.**

The 1973 product was selected from a mixture of random polynucleotides and replicates with the DNA-dependent RNA polymerase of *E. coli* **provided the medium contains Mn²⁺ and ITP** in addition to ATP, CTP and UTP; about 125 ± 25 nucleotides, apparently of defined non-repetitive sequence (Biebricher and Orgel, 1973; abstract only). EcorpI was selected from a random poly(A,U,I,C) library and replicates with core polymerase on ATP, CTP, **ITP** and UTP (Wettich and Biebricher, 2001; abstract only).

Two records carry five signatures, R3 and P1, and they sit at opposite ends of the size range. Nothing between them carries more than three. The register's weight rests on two entries, one a population and one a group, and R3 is at evidentiary level 1.

**The result of auditing this table against the searches actually published, in version 2.6.** Supplement E.2 has required since version 1.8 that an orphan claim name both a sequence and a structural search, each dated to the database used. Applied to these records the count is blunt: **none of the sixteen natural records carries a documented, dated, double search that would justify the general statement "no relatives".** That counter includes records where a protein criterion cannot apply at all — the three catalytic motifs, classical viroids, retrozymes, *Parakaryon* and the yeast prion have no protein product of their own to compare, and for them the requirement is not unmet but inapplicable. Removing those leaves a smaller set where the requirement bites, and within it the audit changed three records: the Borg backbone has relatives for a quarter of its marker families, the obelisk record now rests on the absence of an ancestor *outside* its own superfamily, and the zeta and betaviroid-like reading frames have no usable structural evidence in either direction.

What this does to the register is specific. It does not add candidates and it does not remove the entries; it removes the entitlement to the phrase the register was built to support. A reader should take the table as a list of entities whose descent is undemonstrated **and whose searches are mostly undocumented**, which is a weaker thing than it was before this audit.

The boundary between classes R and P is coding capacity, not size: protein-coding replicons exist at 286 nucleotides. Seven of the sixteen natural records carry the host-unknown flag HU, and every host demonstrated so far has narrowed a record rather than widened it.

**A correction to this count, made when the register was checked against its own flags.** An earlier pass stated ten of sixteen. Seven rows carry HU: R3, R5, P2, P3, P4, C1 and G1. The higher figure counted records whose host is unknown in a looser sense without flagging them — the three catalytic motifs, which have no replicative host of their own because they are elements of other replicons, and the obelisks, for which a host is demonstrated for one lineage only. Both readings are defensible and only one can be in the table, so the flags govern and the prose has been brought to them. Where a record's host status is partial, as it is for P1, the row says so and the flag does not. Version 2.0 adds three laboratory records, L1 to L3, described then as the only entries at evidentiary level 4 and the only ones whose precursors are known. **Version 3.6 lowers L1 and L2 to level 3**, because both rest on abstracts in which provenance is inferred from sequence rather than on an observed non-replicating precursor. **Version 3.9 lowers L3 as well**, so no record in this register — natural or laboratory — now stands at evidentiary level 4. L3 shows copying in trans in one reaction and an identified non-replicating precursor in another, and part 2 of the test in Section 4.3 requires them in the same one. That is the part on which all sixteen natural records already fail. Version 3.5 adds two more from the first stage of Q-021: L4, a template-free product of a cellular holoenzyme, which is not an origin because template-free means no identified precursor; and K1, two products selected from supplied random libraries under non-cellular conditions, filed as controls on what selection can produce. **Version 3.6 lowers L4 again, to level 2**, because the mechanism its own authors report — elongation of a folded-back 3' end on an intramolecular template — is not the copying of one molecule by another (Q-028).

### D.4 Twins: the same solution reached more than once

A twin record is a relation between records, not an entity. For microbes the null hypothesis is dispersal, so geographic separation alone is worthless. The discriminating test is that independent origin cannot reproduce neutral-site history: two systems may match in function and architecture while sharing no synonymous-site pattern, codon bias, gene order or intron position.

That test has a limit, established in Section 4. If the sequence of a de novo replicator is set by the conditions of its origin, two independent origins under similar conditions could share apparently neutral sites. The test discriminates only where the conditions differed.

| ID | Relation | Status |
| --- | --- | --- |
| T1 | Obelisk-alpha and hepatitis delta virus: both circular in assembly (covalent closure is established for the delta virus and inferred for the obelisk), both highly structured, both coding one reading frame of about 200 amino acids, with no detectable sequence or structural homology between them | Architecture shared, ancestry undetectable. The neutral-site test has never been run on this pair although both sequences exist, which version 3.2 no longer calls the cheapest outstanding task, since putting positions in correspondence between two entities with no detectable homology is itself the difficulty |
| T2 | Hammerhead instances in unrelated lineages | The strongest record. Identical function, no conservation beyond the catalytic core, and transfer explicitly rejected in one plant case |
| T3 | Zeta viruses carrying delta, type II and III hammerhead, twister and hairpin ribozymes | Either the motifs move freely between replicons or they are repeatedly reachable; T2 supports the second at least sometimes |
| T4 | Reassignment of all three stop codons in Blastocrithidia, Condylostoma and Parduczia | Outcome converged, mechanism diverged: different amino acids, different termination logic, different tRNA solutions. Convergence with divergent means is what independent solution-finding predicts and what shared ancestry does not |
| T5 | Independent organellogenesis in Paulinella and in the nitrogen-fixing alga | Graded low and kept separate. Both partners are already derived life; what recurs is an assembly, not an origin |
| rejected | Culex pipiens form molestus | The forms are morphologically indistinguishable, so no morphological claim can be made, and where neutral sites have been compared the populations share ancestry |

Two cautions belong with this class. Flightlessness evolved twice in the Aldabra rail from pre-existing stock, and Synechococcus is a genus delimited by cell shape that does not correspond to shared recent ancestry. Form recurs without ancestry recurring, which is why clue 10.7 cannot carry weight.

### D.5 Closed cases, and the base rate

The register's credibility rests on this section rather than on its candidates.

| Case | Claim | How it closed | Closed | Source read, as an abstract (version 5.60) |
| --- | --- | --- | --- | --- |
| GFAJ-1 | A bacterium substituting arsenic for phosphorus in DNA | It tolerated arsenic but did not incorporate it and still required phosphorus; retracted | 2025 | `erb2012`, `reaves2012`: the substance, that it is arsenate-resistant and phosphate-dependent and that no covalently bound arsenate was found in its DNA. The retraction and the year 2025 are not in them |
| Nanobacteria | Self-replicating organisms below the accepted size limit | Amorphous calcium-carbonate-phosphate complexes converting to hydroxyapatite. Serial passage, apparent growth and budding shapes are all reproduced by autocatalytic mineral chemistry | 2008-2009 | `martel2008`, `raoult2008` (clue 3.7, found) |
| Giant viruses as a fourth domain | A domain ancestral to or parallel with the three known | The topology was artefactual; universal genes were independently acquired from eukaryotic hosts | ~~2015~~ 2014 (**corrected in version 5.60** to the year of the paper) | `yutin2014`: that the universal genes were independently acquired from the eukaryotic hosts, and that the analysis refutes the fourth-domain hypothesis; it does not say that the topology was artefactual |
| Fourth domain in metagenomes | Novel deep branches in two marker genes | ~~Resolved as likely uncharacterised viruses or ancient paralogs~~ **Reopened in version 5.60:** the only source found lists three possibilities, likely uncharacterised viruses, ancient paralogs and novel cellular lineages, and resolves none | ~~2011~~ open | `wu2011`: **lists three possibilities and resolves none**, which is why this row is reopened |
| HDV originated in humans | A replicator that arose within its host | Dismantled by deltaviruses across vertebrates and invertebrates, and by envelope borrowing from unrelated viruses | 2018-2021 | `wille2018`, `bergner2021`, `barreat2025`, `mckellar2026`: deltaviruses in birds, mammals and termites, and helpers beyond hepatitis B. None says the human origin was refuted, and the last two are of 2025 and 2026 |
| HDV ribozyme as sui generis | A catalytic element without cellular counterpart | ~~Descent in the opposite direction, from a mammalian host ribozyme~~ **Corrected in version 5.60:** a cellular relative of the HDV ribozyme was found in the human genome (the CPEB3 ribozyme), which closes the claim of no cellular counterpart; the direction of descent is a postulate of its authors. **Version 5.139:** by a count made here the two share the fold and at most about 16 positions beyond chance, fewer than a pool of random sequences is expected to hold, so the letters do not say whether the counterpart is a relative by descent or a second finding of the fold (question Q-045) | 2006-2022 | `salehiashtiani2006`: the CPEB3 ribozyme "is structurally and biochemically related to the human hepatitis delta virus (HDV) ribozymes"; "We postulate that HDV arose from the human transcriptome." |
| CMV satellite RNA | A new hereditary system appearing de novo in serial passage | The appearance was real. The deposited sequence lies 11 substitutions and one single-nucleotide indel from the known satellite WL, with 96.23 percent identity across the internal region once primer-derived ends are excluded (Section 23.1). On this paper's own criterion in Section 18.1 that closes it as descent. The appearance itself is still unexplained, and contamination was neither shown nor excluded | 2026, by the comparison in Section 23.1 | Section 23.1, on the deposited records; `hajimorad2009` |

~~**Seven cases examined to a conclusion.**~~ **Corrected in version 5.60: six cases examined to a conclusion, and one reopened.** **None resolved in favour of independent origin.** Two closed as artefact, one as experimental error, ~~four~~ three as descent, and the fourth domain in metagenomes, which was the fourth of them, is reopened (its row, above). The satellite RNA of cucumber mosaic virus joined this set in version 2.2. Version 2.0 had reopened it on the strength of the abstract's word *unique*; version 2.1 corrected that to unresolved and leaning towards descent on the full text; version 2.2 closes it, because the comparison of the deposited records in Section 23.1 gives 96.23 percent identity to the satellite WL across the internal region, and Section 18.1 had set exactly that as the closing condition. The appearance in serial passage remains unexplained, and the work once cited as closing the case concerns a different satellite and reports no stretch longer than 20 base pairs, leaving the direction of transfer open (Zahid et al., 2015). The base rate is therefore ~~**zero of seven.**~~ **zero of six closed, with one case open (corrected in version 5.60).** This paper states that as an explicit prior against which every open record should be read, and notes that the one case it closed itself was closed against its own interest.

~~Three of the six~~ Three of the seven (**corrected in version 5.21**: the seventh case joined in version 2.2 and this sentence did not follow) closed not because anyone disproved the novelty claim directly, but because wider sampling found the missing relatives. That is the most likely fate of R3 and P1, which look exceptional partly because sampling around them is thin. **Version 5.60:** which three cases this sentence counted was not recorded; if the fourth domain in metagenomes was one of them, it is two of the six.

One counterweight belongs here. The Asgard archaea were attacked as an artefact of metagenomic assembly, with contamination estimates above 45 percent and a single chimeric protein sufficient to break the key affiliation, and better genomes then confirmed the original finding. Wider sampling does not only dissolve surprising results.

Three further cases are suspended rather than closed: Salinella, Paleodictyon and Prototaxites, demoted in Section 12.1 for want of recoverable material. **Version 5.60:** a fourth, the fourth domain in metagenomes, is suspended on the abstract of `wu2011`, which lists three possibilities and resolves none.

### D.6 Controls

**K+, replicators known to have arisen de novo.** Template-free synthesis by a phage replicase, and novel replicons from DNA seeds under T7 polymerase. These are the only direct evidence of what a newly originated replicator looks like: short, no protein needed at the outset, structure-defined rather than sequence-defined, dependent on a polymerase it did not bring with it, and with its sequence set by the environment of origin. Both carry a contamination caveat stated by their own authors.

**K-, extreme derivation.** Sukunaarchaeum mirabile at 238,034 bp with 189 genes, retaining both ribosomal RNA subunits: reduction, not origin. Giant viruses, whose fourth-domain placement was artefactual. Reduced endosymbiont genomes. Pandoravirus, which controls specifically for the orphan signature, because orphan genes arise by divergence and de novo formation inside existing genomes. Lokiarchaeum, where homology was recovered at a median identity of 2.5 percent or less by structural methods after sequence methods failed. JCVI-syn3.0 at 531 kb and 473 genes, the measured floor for something grown in pure culture.

**Detection-blindness exemplars.** Inocles, circular elements averaging about 350 kb present in roughly three quarters of people and unseen before long-read assembly. A laboratory strain on a swapped genetic code that resisted every virus tested and exchanged no genes. The mammalian prion protein, where the only known heredity without nucleic acid was found because it kills. Multicellular magnetotactic bacteria, a control and not a candidate: their descent is demonstrated, since they form a monophyletic family within the Desulfobacterota, and yet 22 sequenced consortia representing eight new species proved to be genetically heterogeneous with metabolically differentiated cells (Schaible et al., 2024). The named case is *Candidatus* Magnetoglobus multicellularis, described from a Brazilian lagoon, whose life cycle includes growth and division of the whole ordered assembly (Abreu et al., 2007); the two studies concern different consortia, and the heterogeneity found in the later one should not be attributed to the species described in the earlier. An organisation can be reproduced from one generation to the next without being a new beginning, and an organism without a single-celled stage is still an ordinary lineage.

### D.7 What the register establishes

It establishes that the components of heredity recur independently at the scale of tens of nucleotides, and that the same reorganisation of the genetic code has been reached three times by different means. It establishes no candidate for recurrent abiogenesis. **No record in it reaches evidentiary level 4 at all, natural or laboratory, from version 3.9.** Its closed-case record runs seven to nothing against such candidates surviving scrutiny.

That is a research programme with one designed experiment at its centre, and it is not a finding.

**Version 3.4 demotes this supplement, and says why in its own terms.** The register is a catalogue of objects, and Line 13 holds that a catalogue is an instrument with an unmeasured response function. That argument was never applied here, which makes **this register Line 13's own unexamined case inside the project.** Two independent lines now say the same thing: the closed-case record stands at zero of seven, and the two strongest entries are losing the property the register was built to record — the obelisks have a structural relative within their superfamily, and a quarter of the Borg marker families have strong structural hits.

Worse for its purpose, the entries are sorted by a noun the vocabulary audit has just retired. If replication is a relation rather than a property (Section 26.1), then "entities of undemonstrated descent" is a list of things grouped by something none of them has on its own.

This supplement is therefore reclassified as **an annex of unresolved identification problems**: a useful record of what has not been placed and what searches remain undocumented, and not the centre of gravity of the argument. What replaces it as the centre is a rate, in Section 27.

### D.8 The term of the relation this register never recorded

Added in version 4.2. D-0016 holds that replication is a relation between a molecule and a setting containing a polymerase. This register is the instrument that would have to record such a relation, and it records one term of it. Every one of its 21 records is graded on evidence about **its own ancestry**; none has a field, a column or a sentence stating what its replication is conditional on.

That is not a formal omission. Several of the classes held here are defined in part by conditional replication: deltaviruses (P5), which need a helper for transmission; viroids (R1) and retrozymes (R2), which need host polymerases; ambiviruses (P2); and two satellite-like records (R4, R5). The register was built to ask how many times these things arose, and the property by which several of them are recognised is one they do not have on their own.

Q-029 records what follows. The honest entry for most records, once the field exists, will be that nobody has looked.

### D.9 Whether each record's level and signatures are in its source, which this register could not say until version 5.33

D-0032, on the author's instruction of 1 December 2026, says that every statement not confirmed in the source as read is marked, and version 5.24 applied it to the 81 clues. This register states what its sources do not always state: a size, a level, a signature. A reading level says how far a source was read; it never said whether the record's own words are in what was read. Every one of the 21 records now carries a `statement`, one of the same five words, and says under `## Against the source` what it was compared with and what was missing. Where it is anything but *found*, the mark follows the Level cell in the table of D.3.

| Of 21 records, the statement is | Count | Of the 10 that are at level 3 |
| --- | --- | --- |
| found in what was read of its source | 5 | 4 |
| found in part | 11 | 5 |
| different from what the source says | 1 | 0 |
| not found in what was read | 1 | 1 |
| not compared with any text | 3 | 0 |

| Record | Statement | What it was compared with, and what was not found |
| --- | --- | --- |
| record M1 | found in part | Compared in version 5.33 with the abstract of `salehiashtiani2001`. Found: RC, that "the hammerhead ribozyme may have evolved independently many times"; and MI, that it is "the most common (and thus the simplest) RNA structure capable of self-cleavage at biologically observed rates". Not in the abstract: the size of 50 to 60 nucleotides, level 3, and NC. |
| record M2 | found in part | Compared in version 5.33 with the abstract of `webb2009`, retrieved for this pass; the abstract of `salehiashtiani2006` was not found at Europe PMC under its title. Found: RC, a family "characterized by a conserved nested double-pseudoknot and minimal sequence conservation", with "Active sequences were uncovered in several marine organisms, two nematodes, an arthropod, a bacterium, and an insect virus". Not in the abstract: the size of 70 to 90 nucleotides, level 3, MI as a size, and NP, which is not a statement about conservation but about the absence of any shared marker. **Version 5.57:** the abstract of `salehiashtiani2006` is now held (its DOI was found; Europe PMC returned it under the DOI and not under the title). It says: "The CPEB3 ribozyme is structurally and biochemically related to the human hepatitis delta virus (HDV) ribozymes." and "We postulate that HDV arose from the human transcriptome." It adds that "The occurrence of this ribozyme exclusively in mammals suggests that it may have evolved as recently as 200 million years ago." The statement above stands as it was marked; what the abstract adds is the relatedness of the two ribozymes, which the record states, and a postulate of direction, which it does not. |
| record M3 | found in part | Compared in version 5.33 with the abstracts of `roth2014` and `weinberg2015`, retrieved for this pass. Found: "Nearly 2,700 twister ribozymes were identified", present "in many species of bacteria and eukarya", which is RC in a weaker form than the record's; and three further classes, "twister sister, pistol and hatchet". Not in the abstracts: the size of 40 to 70 nucleotides, level 3, and whether the discovery was homology-free, HF. `weinberg2015` says the search exploited "this association" of self-cleaving ribozymes with certain types of genes, which is not a similarity search, and does not say it of twister. |
| record R1 | not found | Compared in version 5.33 with the abstract of `diener2016`, held since version 5.10. It is a review of the origin of viroids, and it holds none of what this record states: not the size of 250 to 400 nucleotides, not that they replicate, which is level 3, and not NC, NH or MI. What it supports is the record's novelty, undetermined: "My analysis reveals no unequivocal evidence for an ancient origin of viroids". The record's own Note says the source is its primary reference and not the source of every statement in it; the statements of size and level need a source that gives them. |
| record R2 | found in part | Compared in version 5.33 with the abstracts of `cervera2016`, `lezzhov2022` and `lezzhov2025`, retrieved for this pass. Found, and it is why the level is 2-3: "retrozyme RNA is capable of replication and systemic transport in plants", beside "The LTR contains a promoter directing retrozyme transcription", so the pool of RNA has two possible sources; and "we detected the presence of RNAs of both retrozyme polarities, which suggests events of independent RNA-RNA rolling-circle replication". **The size is not reproduced:** the abstract of `cervera2016` gives "two long terminal repeats of approximately 350 bp" around "a variable region of 600-1000 bp", about 1.3 to 1.7 kilobases for the element, where the record says 150 to 700 bp. The record does not say whether that is the element or the circular RNA, and no abstract gives a size for the circle. |
| record R3 | not compared | Not compared: the record cites no source and says why, no name by which to search and the origin of the 165-nucleotide figure never recorded. |
| record R4 | not compared | Not compared: the record cites no source. The attempt of version 5.6.2 found nothing that mentions DmlaVdlRNA1 or a 767-nucleotide RNA, and a paper found in version 5.11 has not been read. |
| record R5 | not compared | Not compared: the record cites no source. The acronym CCAV was found in none of the results of version 5.6.2, and the one candidate paper is a lead and not a source. |
| record P1 | found in part | Compared in version 5.33 with the abstract of `zheludev2024`. Found: that they are "a class of heritable RNA elements", that they "form their own phylogenetic group without detectable similarity to known biological agents", and that "We establish Streptococcus sanguinis as a cellular host of a specific obelisk", which is why the record carries no HU. Not in the abstract: the size range of 730 to 1340 nucleotides, which gives about one kilobase, and that both a sequence search and a structural search were named and run, which OR requires. |
| record P2 | differs | Compared in version 5.33 with the abstract of `forgia2023`. **The record's HU, no replicative host demonstrated, is not what the source reports.** The title of the paper is "Hybrids of RNA viruses and viroid-like elements replicate in fungi", and the abstract says "fungal ambiviruses are viroid-like elements that undergo rolling circle replication and encode their own viral RdRp". Replication in fungi is reported as shown. Whether it is shown for the whole group the record covers is in the full text, which is closed to this machine. Not in the abstract: the size of 1.5 to 5 kb, whose upper end exceeds the 2,000 nucleotides that MI allows, and level 2-3. |
| record P3 | found in part | Compared in version 5.33 with the abstract of `zetabetaviroid2026`, a preprint, retrieved for this pass. Found, and it is why the level is 2-3 and not 3: "Existence of both circular RNA polarity strands, absence of DNA forms, and self-cleavage activity of ribozymes were experimentally confirmed for both zeta viruses and betaviroid-like RNAs, providing data consistent with symmetric rolling-circle replication"; and "three new zeta viruses were identified and one of them was molecularly characterized from soil", with no host named, which fits HU. Not in the abstract: the size of 324 to 999 nucleotides, and the pTM values the kill criterion quotes. |
| record P4 | found in part | Compared in version 5.33 with the abstract of `zetabetaviroid2026`, a preprint, retrieved for this pass. Found: the same confirmation of both strands and of self-cleavage as for P3, which is why the level is 2-3, and that "betaviroid-like ORFs are not endless but longer than the unit-length genome". Not in the abstract: the size of 286 to 685 nucleotides, and a host, which fits HU. |
| record P5 | found in part | Compared in version 5.33 with the abstract of `bergner2021`, retrieved for this pass. Found: that deltaviruses are an agent that "replicates using host machinery but exploits hepatitis B virus (HBV) to mobilize its spread", which is level 3; and the kill criterion's question, "How this seemingly improbable hyperparasitic lifestyle emerged is unknown". Not in the abstract: the size of about 1,700 nucleotides, and NC, NH and MI. |
| record C1 | found in part | Compared in version 5.33 with the abstract of `yamaguchi2012`. Found: the size, 10 micrometres long and 3 across, with "having >100 times the volume of Escherichia coli"; and the form, "a life form distinct from both prokaryotes and eukaryotes but similar to eukaryotes". The abstract names electron microscopy and structome analysis as its methods and mentions no sequence, which is consistent with level N and does not state it. Not in the abstract: either signature. NP is this record's reading of "distinct from both", and HU concerns a host of a cell-like body that the abstract does not discuss. |
| record X1 | found in part | Compared in version 5.33 with the abstract of `lancaster2010`, retrieved for this pass, whose entry had carried no reading level. Found: that it is a heritable state with no genome of its own, "Epigenetically inherited aggregates of the yeast prion [PSI+]"; and that its appearance rate was measured, "measure this epimutation rate accurately and precisely as 5.8 x 10(-7) per generation", which is why it reaches level 3 as a state. Not in the abstract: NC and NH, which are the project's signatures and not statements of the paper. |
| record G1 | found in part | Compared in version 5.33 with the abstract of `alshayeb2022`. Found: the size, "up to approximately 1 Mb in length"; that they are "highly divergent archaeal extrachromosomal elements with a distinct evolutionary origin"; that they "primarily encode hypothetical proteins", which fits NH without stating it; and that 19 types were found "coexisting with Methanoperedens spp.", which fits HU without demonstrating a host. Not in the abstract: level 2, that is, what has been shown about copying. |

Of the 21 records, the statement is found for 5, found in part for 11, differs for 1, not found for 1 and not compared for 3. Four things this does and does not mean. First, a record says its signatures, and a signature (NC, NH, HU and the others) is this register's own reading of a source and not often a sentence of it, so *found in part* is the usual state of a record whose size and level the abstract confirms and whose signatures it does not mention. Second, the abstracts of twelve sources were obtained for this pass from the Europe PMC open API and is kept as received in `sources/abstracts/register-2026-12-01.json`; where a source is closed to this machine the comparison stops at the abstract and says so. Third, *differs* is a correction owed, and **the pass that marks does not correct**: record P2 says that no replicative host is demonstrated, and the abstract of its own source reports replication in fungi, which is a gap between the record and what it cites that this pass records and does not repair. Fourth, *not found* for R1 means that its source is a review of the origin of viroids that does not hold the record's size or level; it does not say the record is wrong, only that its source is not the source of those statements.

Three records, R3, R4 and R5, cite no source and so can only be *not compared*. That is the same gap Section 4.2 records for the rates, and it is the part of this register with nothing to check a statement against.

## Supplement E. Criteria of assessment


This supplement states the rules by which the claims above are graded. It is separable from the hypothesis: the rules apply to anyone assessing a claim that something is not derived from known life, whatever they expect the answer to be. Several of them were produced by the verification pass for version 1.8, and two of them weakened this paper's own instruments.

### E.1 Four claims, four standards

As Section 1.4 sets out: an RNA detected, an RNA copied, an RNA replicating, and a replicon originating are four claims with four evidentiary requirements, and evidence at one level never establishes the next.

The discipline this imposes is unforgiving in one direction. Detection is cheap and now industrial: metatranscriptome mining returns candidate elements by the thousand. Demonstrating replication requires work on one entity at a time. Establishing an origin has never been done for any natural system. So the volume of available material grows fastest at the level where it means least, and a register that counts records rather than grading them will appear to strengthen while standing still.

### E.2 Orphan status is a property of a search, not of an organism

A claim of no detectable homology must state what was searched. Two independent controls establish why.

Pandoravirus shows that orphan genes arise by divergence and by de novo gene formation inside existing genomes, so a gene without relatives need not come from outside the tree. The Asgard archaea show that homology survives below the sequence-detection floor: their proteins reach a median identity to eukaryotic counterparts of 2.5 percent or less, the stem separating the lineages is among the longest in the tree of life, and hundreds of further homologies were recovered only by structural modelling after sequence methods had failed.

Two rules follow, and this paper adopts both.

**Both searches, named.** A sequence search alone does not establish orphan status. A structural search must be run and named. Obelisk Oblin-1 survives this test; records resting on sequence comparison alone do not qualify for the orphan signature.

**Dated to the reference.** Every orphan claim must record the databases searched, their versions, the date, and the thresholds used. This is not pedantry. As references fill, an orphan either resolves or stops looking exceptional, so an undated orphan claim describes a search frontier at an unspecified moment and cannot be checked or reproduced. No current practice in this literature does this, and adopting it costs nothing.

**The reference figures, updated in version 2.6.** The clustering of the predicted-structure archive has been re-run for a later release, and the numbers this paper quoted are from the earlier one. In the newer release the unannotated clusters number **1,080,862 of 2,597,930, or 41.60 percent**, against 711,705 and 30.90 percent before — so the dark *share of clusters* rose by a third as the archive grew, which is the opposite of the direction a filling reference is usually assumed to move. The structure of that fraction did not change: median membership 2, interquartile range 2 to 4, median representative length 144 amino acids against 181 for the rest. Counted over every entry rather than every cluster, dark representatives account for **9,662,857 of 241,070,489, or 4.01 percent**. The two denominators give very different impressions and the paper should always say which it means. Neither distinguishes divergence from separate origin; both say that structural darkness lives in small, short, sparsely populated clusters.

A third control was added in version 1.9, and it applies to this paper's own signature OR. Weisman, Murray and Eddy (2020) modelled how similarity scores decay with evolutionary distance. They found that 55 percent of the lineage-specific genes of budding yeasts and 46 percent of those of fruit flies are fully explained by relatives that exist and fall below the detection threshold, and that 10 to 20 percent are not explained that way. For a register of entities the lesson is that the absence of a detectable relative has to be compared with the absence expected from divergence alone before it counts as a signature. For short, fast-evolving sequences the expected absence is high. An OR flag in Supplement D should therefore carry, where the inputs exist, the probability that a relative of the stated age would have been detected. No current record carries one. Section 14.1 gives the calculation for RNA replicons, where the answer is that a relative older than a thousand to a million years would not be detected at all.

### E.3 The neutral-site test, and the limit on it

The test that separates independent origin from common descent is that independent origin cannot reproduce neutral-site history. Two systems may match in function and in architecture, but they cannot share synonymous-site patterns, codon bias, gene order, intron positions or pseudogenes unless they share ancestry.

Version 1.8 records a limit on this test which the paper discovered by checking its own source rather than by reasoning. In the de novo replicator experiments, the sequence that emerges is set by the conditions of the reaction: identical conditions gave similar fingerprint patterns, altered conditions gave different ones, and inhibitory conditions produced RNAs adapted to the inhibitor. If a newly arisen replicator's sequence is a function of its environment of origin, then two independent origins under similar conditions could share sites that look neutral.

So the test discriminates only where the two candidates arose under conditions different enough to have driven different sequences. For obelisks and hepatitis delta virus in different hosts that is plausible. For two populations of similar organisms in similar habitats, which is what most claims of this kind rest on, it is not safe.

The partial rehabilitation is also worth stating. In those same experiments, parallel reactions from identical stocks gave mostly unrelated dominant sequences within a shared architecture, with occasional relatedness between runs. Shared architecture with mostly unrelated sequence is therefore the expected signature of independent origination, and it is the signature the obelisk and delta-virus pair presents.

### E.4 Detection depends on assuming the answer

Almost every method used to find new organisms presupposes homology: ribosomal primers, polymerase profiles, marker-gene trees. An entity with no shared marker is invisible to all of them by construction, which means the emptiness of a category may be a property of the instruments.

Three observations make this concrete rather than rhetorical. Obelisks were missed until a search was run on circularity and strand co-occurrence instead of similarity. A further family was found by sequencing double-stranded RNA rather than by querying databases. And Inocles, circular elements averaging about 350 kb present in roughly three quarters of people, went unseen until long-read assembly.

This paper therefore records, for every entity-level clue, whether its discovery method was homology-dependent, and treats the unassigned fraction of metatranscriptomes as a reservoir rather than as an absence.

### E.5 What the control sets predict

Assessment requires two reference patterns, and most registers of unusual organisms carry only one.

**The negative pattern** is what descent can achieve unaided. A derived entity retains the universal core even when almost everything else is gone, and its oddity lies in what is missing rather than in what is unrecognisable. Sukunaarchaeum keeps both ribosomal RNA subunits at 238 kb. Reduced endosymbionts reach sizes no prior expectation allowed, by loss alone.

**The positive pattern** is what a newly originated replicator looks like, and it is available only from the in vitro systems — **which, since version 3.9, this paper no longer holds to be observed origins**, so the pattern describes RNAs that emerge and propagate in polymerase reactions and not RNAs whose origin was watched: short, no protein needed at the outset, structure-defined rather than sequence-defined, replication dependent on a polymerase it did not bring with it, and sequence set by the environment of origin rather than inherited.

The fifth property is the one worth having, because it is testable and has never been tested on any natural candidate. It predicts that genuine candidates from similar environments should resemble each other more than candidates from different environments, independently of any phylogeny.

**And the hardest control of all is negative in a different way.** Nanobacteria could be serially passaged, appeared to grow, and showed round, dividing and budding forms, and all of it was autocatalytic mineral chemistry. The authors' conclusion is the one that should govern any register of this kind: morphological and immunological criteria alone cannot establish that something is alive.

### E.6 Rank is not placement

Classification is not a neutral container for the evidence. It is part of what a hypothesis of this kind is tested against, and the evidence that it is incomplete is in this paper's own material.

The Asgard archaea went from superphylum to phylum to kingdom between 2015 and 2024, and the lineage that gave the group its name was demoted to a family, while the organisms did not change. Ambiviruses were given a phylum in 2024. Obelisks have no rank at all and are filed as an enigmatic taxon. The position of Parakaryon myojinensis is described by its own discoverers as pure conjecture. Synechococcus is a genus delimited by cell shape that does not correspond to shared recent ancestry. Two genetic codes had to be added to the standard tables. This paper's own boundary between non-coding and protein-coding replicons failed on contact with data, because protein-coding replicons turned out to exist at 286 nucleotides.

The consequence is a rule. **A taxonomic rank records a decision about where to file something; it is not evidence about ancestry.** If obelisks are given a phylum tomorrow, nothing about their descent will have been established. A classification system absorbs a novel entity by granting it a new rank rather than by leaving it outside the system, which is what happened to the Asgard archaea and to the ambiviruses, and what will happen to the obelisks.

This paper therefore declines to use rank as a signal anywhere. The relevant question is never where an entity has been filed, but whether any shared marker places it.

### E.7 What a candidate must supply

A claim that something is not derived from known life should come with all of the following, and this paper holds its own clues to the same standard.

1. The evidentiary level reached, from 1 to 4.
2. The searches run, sequence and structural, with database versions, dates and thresholds.
3. The discovery method, and whether it presupposed homology.
4. Host status: demonstrated, predicted, or unknown.
5. The minimal information content, in nucleotides, that specifies the function.
6. Clade depth, distinguishing no shared marker from a long branch.
7. Class I or class II: not derived and recent, against not derived and of unknown age.
8. One kill criterion: the single observation that would remove the record.

The eighth is the one that separates a register from a collection of anomalies. A claim with no stated way to fail is not a claim about the world. Where the claim is that a replicator originated, a ninth item is required: the three-part test of Section 4.3.

## Supplement F. Variants of the hypothesis, and the one this paper keeps


Version 1.9 was preceded by an attempt to relax or replace the conditions of the hypothesis and to see which versions the present evidence supports. The result is recorded here so that a reader can see what was considered and set aside.

### F.1 The variants

| Variant | Claim | Standing against the evidence in this paper |
| --- | --- | --- |
| V1 | A second kind of life, of separate origin, lives beside us now | No record. All ~~seven~~ six closed cases resolved the other way (D.5; one case reopened in version 5.60). |
| V2 | The process still runs and its products are consumed | Cannot be tested where life is present. Testable in water without life (Section 20.6). |
| V3 | Life began many times early, and the beginnings merged | W8 and W9. Hard to tell apart from one origin that diversified. |
| V4 | Life began many times early, and one lineage survived | Supported as a probability (Section 2.5), and quantified long before this paper: one surviving genealogy is a weak constraint on the number of starts (Section 1.4a). Silent about the present. |
| V5 | Viruses are a separate genealogy of life | Weaker than version 1.8 stated. Multiple origins are accepted; independence from cells is not (W4, clue 4.10). |
| V6 | New replicator lineages keep forming out of existing life | Demonstrated (clues 2.5, 3.6, 4.10, 8.5). This is S1. |
| V7 | Heritable information keeps appearing without a template | Demonstrated for prion states, at a measured rate. ~~Demonstrated for replicons in polymerase reactions~~ — for those it is claimed and has been disputed for fifty years (Section 4.4); narrowed in version 4.1. Claimed for genes, with the caution of E.2. |
| V8 | Heredity on carriers other than nucleic acid keeps appearing | Demonstrated for prions (Line 3). Untested elsewhere (W5). |
| V9 | The origin of life is a continuous process and not an event | A framing. It makes no prediction that the others do not. |
| V10 | Beginnings are frequent, and almost all stall below the threshold of unlimited evolution | The hypothesis of this paper: H0a with H0b, and Line 11. **Unsupported by any observation in it**: no beginning has been observed, no rate measured, no bound set (Sections 1.4a and 19.2). |
| V11 | Origination happens deep in the crust and slow transport explains the geography | Q-014, proposed. Supplies a clock, and continental fracture water cannot be the venue. |
| V12 | Replication competence is a state entered and left repeatedly, wherever a polymerase and a template pool coexist; the single tree records how rarely it is held, not how rarely it is reached | **A separate hypothesis, not a stronger form of V10** (D-0021). W25, Section 27, D-0016 and D-0017. It has a mechanism and a measurable quantity, and no number yet. A number would support V12 and say nothing about V10. |

### F.2 Why the paper keeps V10, and what V12 is to it

**V10 and V12 are two hypotheses, and no result is credited to both.** Version 3.4 recorded V12 as the variant the paper would move to once it had a number, as if it were V10 made measurable. Version 4.0 found that it is not. V12 counts acquisitions of the capacity to be copied; V10 counts independent beginnings. Competence can be reassembled from parts that had it before — the paper's own clearest laboratory case joins two fragments of an RNA that had replicated — so acquisitions can multiply while beginnings stay fixed. Each variant therefore carries its own burden:

| | V10 | V12 |
| --- | --- | --- |
| What it counts | independent beginnings of heredity | entries into, and exits from, replication competence |
| What would support it | one dated history linking a recognised non-replicating precursor, a first distinct copy and a further copy descended from it, in one setting, with prior presence or arrival of a competent lineage estimated; then a denominator for *often* | a rate of transition to productive copying against a measured background (Q-022), and one lineage seen to gain and lose competence (Q-025) |
| What a result on the other tells it | nothing | nothing |
| What the paper has | nothing | nothing measured; copying in trans shown for one laboratory variant |

The paper keeps V10 as its hypothesis because V10 is the claim in its title, and it keeps V12 as a programme because V12 is the one with a measurement in reach. Which of them the paper should be *about* is a question of scope and belongs to the author; it is marked for decision in `TODO.md` and is not settled here.

~~**Why V10 is kept for now, and what would change it.** V12 is the better hypothesis if Q-021 or Q-022 yields a rate. Adopting it before then would mean adopting it on the same basis as V10 — an expectation rather than a measurement — and the one thing V12 claims over V10 is that it has a number. The paper therefore records V12 as its intended destination, keeps V10 as its position, and treats Stage 0 of Section 27 as the step that decides between them. If the archaeology holds, the central measurement of this project was published in 2001 as enzymology and the paper moves to V12 immediately.~~ **Withdrawn in versions 3.5 and 4.0.** The archaeology did not hold, and a rate would not make V12 a better version of V10, because they are answers to different questions.

V1 fails on the record. V3, V4 and V5 concern the distant past and cannot support the word *now*. V9 cannot be tested. V6, V7 and V8 are demonstrated in the forms the table gives, and all three are V10 seen from the side of existing life: each describes a hereditary system that appeared recently and has a closed or narrowly bounded set of states. V2 is V10 seen from the side of chemistry, and it is the only variant that could supply the missing condition of Section 1.6.

The cost of this choice should be stated. Everything demonstrated under V6, V7 and V8 arises from existing life. A reader may fairly say that this is the evolution of new replicators and not the origin of life. Our answer is the definition in Section 1.4 and the rule in Section 2.1: we count a beginning by the ancestry of the capacity to replicate (Section 4.3), not by the ancestry of the sequence and not by the source of the materials, and we mark every such case S1 so that it cannot be mistaken for more. Version 3.9 adds the price of that rule honestly applied: by it, no case in this paper yet counts.

### F.3 What would move the paper to a stronger variant

One positive result from Section 20 would move it to V2 with evidence. One dated origin of a replicator clade younger than its host group, with no precursor under the rule of Section 2.1, would do the same for S2. Nothing in the present register does either.

### F.3a The difficulty V12 acquired in version 4.2

V12 says competence is a state entered and left repeatedly wherever a polymerase and a template pool coexist. A class of cases the project had never recorded shows that this is true and abundant, and that the commonest way into the state is for a **helper to arrive or a host allele to change** — with no change to the lineage at all. One plasmid fragment becomes an autonomously replicating unit when the host's topoisomerase I is mutated.

V12 therefore risks being true and empty. D-0021 had already separated it from V10 on the ground that competence can be reassembled from parts that had it; this is the stronger form of the same objection. What V12 needs, to be a claim about anything, is a statement of which entries into competence are beginnings and which are the permitting of an old capacity — which the paper does not have, and which Q-029 asks for. Until then a measured rate of acquisition would be a rate of something that happens for several reasons, most of them uninteresting.

### F.4 Three words that are not one claim

The strong form of V10 says that beginnings occur *still*, *often*, and *without interruption*. Those are three assertions with three kinds of evidence, set out in Section 1.4a: a single dated contemporary episode would establish the first and leave the other two untouched; the second needs a denominator and a threshold; the third concerns many epochs and cannot be had from any present-day observation. A reader weighing this paper should ask of each result which of the three it bears on. At present the answer is none.

## Supplement G. The search pass of version 2.3


Version 2.2 claimed that twelve questions had never been put and that six bodies of data had never been searched for them. This supplement is the record of testing that claim. It is placed in the supplements rather than the main text because its subject is the paper's own standing and not the world.

**What this pass was and was not.** Twelve literature searches were run, one per question, in November 2026. Results were read as titles, abstracts and search extracts. **No primary paper was read in full in this pass**, several figures below are quoted from secondary sources that say so, and two searches did not complete. Every verdict here is therefore provisional in the direction of being too generous to the paper: a fuller reading is more likely to find further precedent than less. Where a verdict says a question is answered, the citation needs checking against the primary text before any later version relies on it.

### G.1 The verdicts

| Question | Verdict | What it does to the paper |
| --- | --- | --- |
| Q1 Appearance and loss rates of replicon lineages | Narrowed, and strengthened | The design is standard and the adjacent rates are published for viromes. Persistence of obelisk subspecies in donors over about a year is reported; acquisition is not. The sharpest form of the question survives intact and now has a template |
| Q2 Unsequenced fraction of the catalogue | Not new | A subfield exists. Cite it; the residual task is narrow |
| Q3 Structure-level orphans | Substantially answered | Withdrawn as a proposal. The published figures become a control, and their shape favours divergence over separate genealogy |
| Q4 Protein-state heredity outside cells | Narrowed, with a quantified obstacle | Environmental application established for one known agent; matrix inhibition means a floor must be set per matrix |
| Q5 Active particles against reads | Method exists; the paper's complaint was wrong | Step 8's "no method" is withdrawn. One unreported quantity survives, obtainable by re-analysis |
| Q6 Detectability of the other handedness | Duplicates a published proposal | Cite and drop the implication of novelty. Still untested |
| Q7 Unknown features in untargeted archives | Answered, and a warning | The unassigned fraction is a reservoir of artefacts first. Recorded against the paper |
| Q8 Has the rate been zero | Live debate elsewhere for the deep past | The intermittent reading is borrowed, not new. The present-day form is untouched |
| Q9 Does the biosphere raise or lower the rate | Open | One adjacent frame exists, running in the opposite time direction |
| Q10 Precursor and product in one series | Open; identical to Q1 in practice | Unchanged |
| Q11 Is the number of origins recoverable from sequence | **Not checked** | Two attempts did not complete. Recorded as unchecked, not as open |
| Q12 Precision of the primary literature | Open | No meta-research review was found, and the structure of the dispute in Section 4.4 supports the diagnosis |

Four claims of novelty failed, one duplicated a published proposal, one was borrowed from another field, four were narrowed, two stand, and one was not checked. **The score on the paper's own claim is three of twelve.**

### G.2 What was found, question by question

**Q1.** A 2.5-year series from one adult reports that about 80 percent of viral forms persisted and that loss and acquisition were uncommon, and separately that one phage family showed substitution rates high enough for the authors to extrapolate that new viral species could arise within a person's lifetime — which is this paper's own argument arriving from an unrelated direction. A 12-month series in ten adults reports a persistent personal virome with slow drift. A large early-life cohort reports higher turnover in the virome than in the bacteriome. The obelisk survey's own cohort was chosen for being longitudinal, about a hundred donors over roughly a year, and the authors report persistence of subspecies within donors. None of these fits appearance and loss rates for viroid-like or circular elements against a stated floor. The question therefore survives in the form given in Section 22.3, and the virome studies supply the method.

**Q2.** The dark-taxa literature. A frequently quoted estimate holds that about 15 percent of described animal species are represented in public databases, quoted in the source consulted from a secondary reference whose origin was not identified; a 2015 analysis reports that fewer than half of newly sequenced invertebrate taxa entering the archive are identified to species; a 2021 definition of dark taxa uses a threshold of under 10 percent of species described within a clade. The question is theirs, not this paper's.

**Q3.** The clustering of the predicted-structure archive reports 711,705 clusters, about 31 percent of the total, with no structural or domain-family annotation, and notes that unannotated clusters are small, accounting for about 4 percent of all proteins in the archive. A companion literature reports about 19 percent of the space as functionally dark by sequence alone, and that annotation difficulty rises as the number of homologs falls. The figures are given for specific archive versions, which is exactly the dating Supplement E.2 requires and which this paper's own records lack.

**Q4.** Seeded amplification is used on soil and water in wildlife disease surveillance. Published work finds higher sensitivity in soils with low clay and moderate to high silt, reduced sensitivity and specificity in high-clay soils, and the need to adjust the assay threshold with texture; environmental matrices interfere more than biological samples. One 2025 application to soil at a carcass disposal site used a protocol optimised to reduce false positives. The discovery-screen use remains unreported.

**Q5.** Activity labelling with sorting and sequencing reports 25 to 70 percent of soil cells translationally active against earlier estimates of 0.1 to 2 percent, finds the active fraction to be a taxonomic subset, and states plainly that DNA-based community analysis cannot distinguish active from dormant or dead cells. A 2025 preprint, published in 2026, extends the approach to viruses, reporting a 15-fold enrichment of one order in the active fraction and that viral contigs made up about 77 percent of assembled contigs above 5 kb in it. The method is mature; the specific comparison Line 6 needs is not reported.

**Q6.** A 2026 proposal uses circularly polarised luminescence on wild samples including soil and water to detect mirror-image biology, and is described by its authors as a proposal not yet demonstrated. The older shadow-biosphere literature had proposed introducing candidate material into settings ordinary life cannot use, and named mirror steranes as a signature. This paper's Section 20.6 is a variant of the second idea and its Q6 is a variant of the first.

**Q7.** Reported annotation rates in untargeted work run from about 1.8 to 16 percent of features, with the remainder termed the dark metabolome and its size acknowledged to depend on definitions. A 2025 study re-analysed a 1,969-ion data set and raised annotation from 9 percent to over 50 percent by assigning dark ions to reactions occurring during the measurement, arguing that such artefacts are routinely misassigned as genuine metabolites; estimates of the share of features arising as in-instrument fragments range from about 2 to 36 percent in optimised work, with a much higher figure reported from a pure-compound library. The lesson for this paper is stated in Section 22.1 and belongs in Supplement E.5 beside the nanobacteria case.

**Q8.** Modelling of large early impacts gives the impactor sizes required to vaporise the ocean or melt the surface and concludes that sterilising impacts, while larger than previously estimated, could have occurred more than once during late accretion; a 2009 analysis found no plausible situation in which the habitable zone was fully sterilised, and subsurface habitability is modelled as growing continuously through the period; the intensity and even the existence of a late heavy bombardment are disputed. A 2026 paper frames the Hadean as a transition from impact-dominated sterilisation to persistent near-surface niches. The frame of repeated origination with extinction between is therefore established in that field and unresolved within it.

**Q9.** No source was found that treats a present-day biosphere as a factor in a new origination. The closest frame runs the other way in time: a perspective proposing that early life adapted from consuming dwindling environmental supplies of monomers to synthesising its own. Adjacent work argues that a sporadically supplied nucleotide pool can still yield a replicating polymer, with a large delay, and a review argues that abiotic nucleotide supply is unlikely to reach concentrations sufficient for polymerisation. The coupling in Section 25.2 appears not to have been modelled.

**Q11.** Two searches on the recoverability of origin counts from saturated short sequences did not complete, for reasons unrelated to the subject. The question is recorded as unchecked. Given that it is the most consequential of the twelve — if it holds, a large part of this paper's method is addressed to a question its evidence cannot reach — leaving it unchecked is the largest outstanding item in this version.

**Q12.** No meta-research review of reporting standards in this literature was found. What the search returned instead was the structure of the dispute itself: the original de novo claim rested on failure to find contaminating RNA, on product size differences and on kinetic differences; the 1983 critique restored de novo-like behaviour by adding back a heat-stable component and concluded the enzyme was copying undetected contaminant; the defence rested on further purification, on lag phases lengthening at lower substrate, and on sequence changes with enzyme concentration. A later review describes the case as convincing while noting that contamination is intrinsically hard to exclude in any laboratory doing such work. That is a forty-year argument conducted almost entirely through controls, with no stated numerical floor on either side, which is the pattern Q12 predicts and which one reading of about thirty papers would confirm or refute.

### G.3 What the pass changed, and what it did not

It changed four claims of novelty, one verdict on the paper's own instruments, one grading, and one warning. It did not change the hypothesis, any falsifier, or the standing of a single record in Supplement D.

Two results are worth more than the corrections. The first is that Q1 came out of the pass better than it went in: the design exists, the adjacent quantities are published, and the specific thing the hypothesis needs — an appearance where there was absence, scored against a floor — is the one thing nobody has reported, in the very cohort where the paper's best candidate class was found. The second is that the pass found an argument for this paper in a place the paper had not looked: a substitution rate high enough for the authors of a virome study to extrapolate that new viral species arise within a human lifetime, which is recurrence of a kind, measured, in a setting nobody treats as exotic.

And one result runs the other way and is the honest conclusion of the exercise. In three of the four cases where the paper thought a question was unasked, the answer already existed and pointed away from the hypothesis: structural darkness concentrated in small, low-abundance clusters; unassigned chemical signals turning out to be artefacts of measurement; and no complete sterilisation of the early Earth, which removes the cleanest mechanism for a gap. A paper that looks for unasked questions will find that the asked ones have answers, and that those answers are usually ordinary.

### G.4 Sources consulted in this pass

Listed in the form in which they were read. None was read in full, and the notes say where a figure is second-hand.

- Minot, S. et al. (2013). Rapid evolution of the human gut virome. *PNAS* 110, 12450. (Extract only; the 80 percent persistence figure and the phage substitution rate are from the abstract and extract.)
- Shkoporov, A. N. et al. (2019). The human gut virome is highly diverse, stable and individual-specific. *Cell Host & Microbe*. (Abstract only.)
- Longitudinal early-life virome analyses, including a TEDDY-cohort report and a 2024 *Nature Microbiology* phage-bacteria study. (Titles and extracts only; authors not individually verified.)
- Zheludev, I. N. et al. (2024). Viroid-like colonists of human microbiomes. *Cell* 187, 6521. (Already in the reference list; the longitudinal cohort description and the persistence statement were read in this pass.)
- Dark-taxa literature, including a 2016 *Phil. Trans. R. Soc. B* paper on dark taxa and dark texts, a 2019 Canadian invertebrate reference library paper carrying the 15 percent figure as a secondary citation, and a 2021 preprint defining dark-taxa thresholds. (Extracts only.)
- Barrio-Hernandez, I. et al. (2023). Clustering predicted structures at the scale of the known protein universe. *Nature* 622. (Abstract and extract only; the 711,705 and 31 percent figures are from them.)
- A 2023 preprint on deep-learning-assisted protein family curation and a companion 2023 *Nature* paper on uncovering new families and folds. (Extracts only; author attributions not verified.)
- Environmental seeded-amplification literature, including a USGS-linked study of soil texture effects and a 2025 field application. (Extracts only; no primary text read.)
- Activity-labelling literature, including a 2019 *Nature Communications* soil paper, a 2023 biocrust paper, and a 2025-2026 extension to viruses in *ISME Communications*. (Extracts only; author attributions inferred from titles and not verified.)
- Davies, P. C. W. et al. (2009). Signatures of a shadow biosphere. (Already cited in Section 1.3; read again here for the enrichment proposal.)
- A 2026 proposal for circularly polarised luminescence detection of mirror-image biology in environmental samples, read through two secondary reports rather than the primary paper. **This citation is the weakest in the list and must be replaced with the primary reference.**
- Dark-metabolome literature, including a 2025 review of annotation rates, a 2025 study reassigning dark ions to in-measurement reactions, and a perspective on in-source fragmentation. (Extracts only; a 14 percent annotation figure from a trade publication was discarded and is not used.)
- Hadean impact literature, including Abramov, O. and Mojzsis, S. J. (2009), *Nature* 459, on microbial habitability during late bombardment; a 2022 arXiv analysis of sterilising impact sizes; and a 2026 *Nature Communications* paper on a Hadean timeline. (Abstracts and extracts only.)
- Provisioning and nucleotide-supply literature, including a 2019 perspective in *Emerging Topics in Life Sciences* and a 2013 analysis of sporadically fed nucleotide pools. (Extracts only.)
- The Qβ replicase exchange: Sumper and Luce (1975), Hill and Blumenthal (1983), Biebricher, Eigen and Luce (1986), and a later review. (Already in the reference list; re-read here as abstracts for Q12.)

## Supplement H. Revision history


~~Eight passes, 1.6 to 2.3.~~ **Corrected in version 5.21:** every pass since version 1.6, newest first. Each row is one substantive change, with the version that made it and the direction it cut: **for** the hypothesis, **against** it, or **neutral** where it altered method without favouring either side. This table replaces seven separate changelogs, which together ran to 140 lines and restated the same corrections in several places.

The distribution is the point of keeping the record. ~~Of 47 rows, 12 cut against the hypothesis and 6 cut for it.~~ **Corrected in version 5.21:** that count was typed here at version 2.3 and stood unchanged through every version after it, while the abstract sent readers to it. The count is computed from the rows below and printed in `build/BRIEF.md` and by `python life.py stat`. It is not typed here again. A reader deciding how much weight to give the paper's own judgement should use that ratio rather than any single section.
### H.0 Changes by version, newest first

One subsection per pass. The thematic sections below, H.1 onwards, hold the same changes grouped by kind for the versions up to 2.6.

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

## Supplement I. The audit of version 2.6


Six questions were put to an external literature audit: the identifiability of origin counts, the structural searches behind the register, acquisition in longitudinal series, the precision of the primary literature, the biosphere's two effects, and ten citations that could not stand as they were. The audit was returned on 30 November 2026 with its own method section, query strings for every absence, and checksums for the files it recomputed. It is kept in full at `sources/audit/results_1.md`, alongside the review integrated in version 3.4 at `sources/audit/review-2026-11-30-pattern.md`, so every verdict below can be traced to the entry that produced it. This supplement records what it changed. **It changed more of this paper than any previous pass, and almost all of it against the paper.**

Reading levels are the audit's own and are reproduced here: full text, abstract, search extract, secondary source. Where the audit reports an absence it records the queries used, which makes the absence checkable rather than asserted.

### I.1 What it overturned

| Claim as it stood | What the audit established | Where |
| --- | --- | --- |
| The number of origins is not recoverable from sequence, and the question is decidable only prospectively | **Both halves wrong.** The two models differ at every finite branch length; what decays is the power of a fixed test. And origin is establishable retrospectively, which is how this paper's own level 4 records were made | 14.1, W21, Q11 |
| Nobody has reported acquisition in the same host | **False as written.** Hop latent viroid in the same twelve plants across 2000 to 2002, with two of nine previously negative plants positive in 2002 and the plants individually identifiable. Also new infections in citrus orchards and 50 of 498 seroconversions for hepatitis delta | 22.1 Q1 |
| Imprecision in the literature explains the forty-year dispute | **Not supported.** Fifteen of thirty papers separate material from capacity; the earliest paper in the dispute gave a numerical contamination control | 26.4, Q12 |
| The register's records lack relatives | **Not documented for any of the sixteen**, and three records change: a quarter of the Borg marker families have strong structural hits, the obelisk record now rests on the absence of an ancestor outside its own superfamily, and two records have no usable structural evidence either way | D.2, D.3 |
| The free sites reach chance after a stated number of years | **Not a well-defined quantity.** The approach to chance is asymptotic and the time depends on a tolerance the paper never stated; the published range used different tolerances at its two ends | 14.1 |
| No rate *k* has been measured for any viroid-like RNA | **Measured.** A fifteen-year hop series gives 6.7 to 9.6 x 10^-4 per site per year, and three regions of hepatitis delta give 1.11 to 4.55 x 10^-3 | 14.1 |
| The biosphere's two effects can be separated by measuring the product | **They cannot**, and the multiplicative form cannot represent a route that exists only because the biosphere does — which is S2 | 25.2 |

### I.2 What it confirmed, and what it closed

The audit confirmed the error-load arithmetic, the shape of the structural-darkness distribution, the status of S3 as unobserved, and seven of the ten citations under review. Two outstanding items are closed by it. The cell-free RNA recovery figure, which stood without a reference from version 2.0, is 83.1 plus or minus 6.5 percent with a named primary source. The proposal for detecting mirror-image biology, cited through secondary reports in version 2.3, has its primary publication: a circularly polarised luminescence contingency assay, by authors at Strathclyde and Durham, in *Royal Society Open Science*. It proposes a screen and reports no detection and no validated field threshold, which is how this paper now cites it.

One confirmation is worth more than the others because it comes from the literature rather than from us. Across thirty primary papers coding the meaning of *new*, **none claims origination from matter that was never alive.** Seventeen claim a propagation unit formed from pre-existing material. That is the clearest available statement of where strength S3 stands, and it is not this paper's assertion.

### I.3 Numbers this paper should now quote

| Quantity | Value | Note |
| --- | --- | --- |
| Unannotated clusters in the predicted-structure archive | 1,080,862 of 2,597,930, or 41.60 percent | Up from 30.90 percent in the release first cited; median membership 2, median representative 144 aa |
| The same, counted over entries | 9,662,857 of 241,070,489, or 4.01 percent | A different denominator of the same fact; always say which |
| Borg marker families with a strong structural hit | 10 of 40 | Above 200 bits with median pLDDT above 70 in the same observation |
| Wild yeast strains carrying a prion | 10 and 43 of 690 | 1.45 and 6.23 percent, from the primary paper |
| iHMP donors with at least three sampling dates | 98 of 104 | 762 metatranscriptomic runs; the series in which obelisk-alpha was first identified |
| Measured viroid substitution rate | 6.7 to 9.6 x 10^-4 per site per year | Fifteen-year hop series; a within-host population measurement |
| Ribosomal RNA half-life against microbial density | 5.72, 18.71 and 30.70 hours | Natural, diluted and artificial water: the loss side of the curve in Section 25.2 |
| *E. coli* genome length | 4,639,221 bp | K-12 MG1655, the reference behind the 4.6 Mb used in Section 3.3 |
| Coverage of described animal species by barcode | 15.13 percent | For one marker at one historical database state; not a figure for all data types or for 2026 |

### I.4 What the audit could not settle

It found no calibrated detection limit for any circular RNA in a matched matrix, so a prior negative in any series still means "not detected by this method" and not an upper bound on abundance. It found no measurement of free environmental polymerase activity after natural lysis, which is the supply term Section 20 depends on. It found no half-life for a free RNA fraction in natural sediment. It could not obtain the full text behind record L2. And it reports that the sub-0.22-micrometre fraction is **not** established as a low-loss setting, which is the assumption Section 20 is built on: filtrate retains active enzymes, a marker persisted in it for at least ten days, and even artificial control water contained cells.

### I.5 How to read this supplement against the rest

A reader who wants the shortest honest summary of this paper can take it from here rather than from Section 19. The register is a list of entities whose descent is undemonstrated and whose searches are mostly undocumented. The one quantity that would move the question is a measured appearance rate, the data for it are public and named, and even that rate cannot separate origination from arrival without a precursor test applied case by case. Nothing in the audit supports recurrence, and nothing in it excludes recurrence.

## Supplement J. What would have to be done by hand


This supplement exists so that the physical work can be handed over, and so that it stops being read as work this project is going to do. The division of labour has been stated in the conventions since version 3.0 and recorded nowhere, so every question read alike. From version 4.8 each question carries a `needs` field and the table below is rendered from it.

**Nothing in this supplement has been done.** No measurement in it has been attempted, and **the paper's standing does not depend on any of it being attempted**: Section 19.2 states what the paper has, and none of its records establishes the meaning of origin its title claims. A reader should not take the paper to be waiting on these experiments.

### J.1 What cannot be answered out of data alone

| Needs | Question | Also needs |
| --- | --- | --- |
| Bench | **Q-004** Does protein-state heredity occur outside cells? | -- |
| Bench | **Q-005** How many particles are active but yield no reads? | -- |
| Bench | **Q-006** Would a polymer of the other handedness be detectable at all, and at what abundance? | -- |
| Bench | **Q-007** Is there any detector that does not assume the answer? | data |
| Bench | **Q-010** Can a precursor and its product be captured in one series of observations outside a flask? | field |
| Bench | **Q-016** What distinguishes an RNA that yields a single product from one that sustains successive generations? | data |
| Bench | **Q-020** Which presences and absences in the public data can be trusted? | data |
| Bench | **Q-022** In a closed vessel, what is the rate at which a product becomes a template for a second round? | author |
| Bench | **Q-036** What stands next to each not-yet-living structure on the living side, and has any crossing between them been measured? | data |
| Bench | **Q-042** What is the longest functional structure recoverable twice from independent random pools? | data |
| Field | **Q-031** On a soda lake shore watched through one re-flooding, does a boundary form around matter that was already there? | author |
| Access | **Q-021** What did Biebricher and Orgel (1973) and Wettich and Biebricher (2001) actually establish? | -- |

19 of the 33 live questions need data alone. The 12 above need an instrument, a season or access. A further 2 wait on a decision or on another person, and are in J.4.

### J.2 The bench work, in the order its own decisions impose

**The rate of a transition to productive copying** (Q-022) is the only item here that would produce a number this project has ever asked for, and it would not be the number in the title. Four constraints, each from a decision taken when something was got wrong:

1. **A read-out that distinguishes *cis* from *trans*** — whether the product templates the synthesis of a separate molecule or only elongates its own folded-back 3′ end. First, because a record was once written on a sentence describing the wrong one. Nothing else in the design matters until this is validated.
2. **Process background and detection delay**, calibrated across the whole preparation and read-out, not the enzyme alone. A closed vessel sets inflow to zero only from the moment of closure; templates present at the start, their later activation and material carried in during preparation all survive it, and apparently spontaneous amplification has been traced to RNA in laboratory air (D-0018).
3. **One event defined, and a minimum interesting rate stated.** Neither is derivable from the records, and without the second a null result bounds nothing anyone cares about. A hundred reactions of ten microlitres over a day give 0.024 litre-hours, which bounds the rate at about 1.1 × 10⁶ events per litre-year at a perfect detection probability — worth having or not depending entirely on a number nobody has stated.
4. **The holo against core comparison in an identical mixture.** The existing comparison of the two 2001 products confounds the enzyme with the supplied pool and the substrates.

**What it cannot reach, stated before it is funded.** A rate of competence acquisition supports the variant of the hypothesis that predicts acquisition and says nothing about independent origins, because competence can be reassembled from parts that had it or conferred by the surroundings with no change to the lineage at all (D-0021). This is the central limitation of all the bench work in this supplement.

The other bench items are detector questions rather than rate questions: whether protein-state heredity occurs outside cells, for which no assay exists (Q-004); how many particles are active and yield no reads (Q-005); whether a polymer of the other handedness would be detectable at all (Q-006); and what distinguishes an RNA that yields one product from one that sustains successive generations (Q-016). Each would tell this paper what its instruments cannot see, which is Line 6's claim and has never been measured.

### J.3 The field work, and the arithmetic to do before the season

**One site, one event, one first decision** (Q-031). The shore of a soda lake watched from before it is re-wetted, through the re-flooding of the salt crust, and through the re-concentration that follows. The swing is already recorded: salinity at one site fell from 321.54 to 163.23 g/l and phosphate from 21.11 to 5.11 mmol/l within a day, and the ion ratios moved as simple dilution would not. The first decision is not whether a structure is present but **whether a boundary formed around matter already dispersed there, or a ready-made object drifted into the field of view or was released from the sediment.**

**The arithmetic that belongs before the travel and not after.** The denominator is independent re-flooding episodes watched from before they began; image fields from one rainfall are nested inside one event. At a recognition probability of 0.5, **59 episodes without a hit** are needed for the one-sided 95 percent bound on the per-episode probability to fall below 0.10; thirty episodes leave it at 0.19. **A single season is two orders of magnitude short of bounding anything.**

**And it concerns boundaries, not heredity.** A boundary forming around dispersed matter is not a hereditary system. Q-031's ladder states the furthest justified conclusion at each rung, and the top rung still requires separate evidence of where a capacity to transmit came from.

The older field-and-bench item, capturing a precursor and its product in one series outside a flask (Q-010), is the same requirement as part 2 of the test in Section 4.3 applied to nature, and it is what no record in this paper satisfies.

### J.4 What is needed from people rather than from instruments

**Access.** Four full texts have defeated every route tried from this machine and are recorded with those routes in Q-021: the 1973, 1991, 1994 and 2001 papers. Two register records cannot move without them. A browser session or an institutional subscription settles it.

**Decisions.** Four live questions wait on a judgement about scope rather than on work, and they are listed with their costs in `TODO.md`. The two that block most are what counts as one event in Q-022, and whether this paper is about new units of propagation or about abiogenesis in the strong sense.

**A second person.** An independent second grading of the register has been recommended since version 1.7 and never done. Until it happens, Figure 8 and every count derived from it are self-assessment. The depositors of one dataset are the only people who can resolve a metadata contradiction that currently leaves Section 18.4 without a control.

### J.5 What this project does itself

Questions marked `data` alone can be pursued using public data, literature or this repository. In Q-028 the project checked the day-1 and day-5 bulk libraries for the third RNA in Jain et al., Fig. S20C. Both libraries can be identified. The published observations leave open which DNA molecule gave rise to the first separate strand and whether that strand served as a template. A higher grade for L3 requires evidence of that link. The source tables and accessions are recorded in `analysis/jain-s20c-provenance.md`.

`python life.py work` prints the partition, and the table in J.1 is rendered from the same field, so a handover list cannot drift from the questions it hands over.

## Supplement K. The index of objects, and how far each is documented along the axis

Three collections name the objects this project tracks: the register of Supplement D, the research atlas kept under `sources/atlas/`, and the functional-memory track under `research/`. Each numbers its objects independently, and one identifier, K1, meant three different things among them. Decision D-0028 gives every object one entry, and every outside identifier a namespace: `register:`, `atlas:` or `fm:`.

Decision D-0030 places an object on an axis of four steps, formation, maintenance, heredity and lineage, and only where the collection that names the object says how far it has been documented to go. An object known only from the register is left unassessed, because the register's evidentiary levels are deliberately not mapped onto the axis.

**A step is not a claim about origin.** The table is rendered from the entries under `entities/`, each of which quotes the statement its step rests on.

| ID | Object | Named in | Role | Step |
| --- | --- | --- | --- | --- |
| ENT-025 | Eggplant latent viroid (ELVd) | atlas:06 | control | lineage |
| ENT-027 | Saccharibacteria TM7x | atlas:09 | control | lineage |
| ENT-028 | Nanoarchaeum equitans | atlas:10 | control | lineage · *found in part* |
| ENT-029 | Prometheoarchaeum syntrophicum MK-D1 | atlas:11 | control | lineage · *found in part* |
| ENT-030 | Deep-biosphere community at IODP Site C0020 | atlas:12 | control | lineage |
| ENT-031 | Dormant Micrococcus luteus | atlas:13 | control | lineage |
| ENT-032 | Bacillus subtilis L-forms | atlas:14 | control | lineage |
| ENT-033 | Prototaxites taiti | atlas:15 | candidate | lineage |
| ENT-036 | Fractofusus and rangeomorphs | atlas:18 | candidate | lineage |
| ENT-037 | Lokiarchaeum | atlas:19 | context | lineage |
| ENT-040 | Dickinsonia | atlas:K3 | control | lineage |
| ENT-046 | Known microorganisms and their extracellular material | fm:C03 | control | lineage · *found in part* |
| ENT-026 | Yeast [GAR+] prion-like state | atlas:07 | candidate | heredity |
| ENT-050 | Droplets protected during starvation (Tena-Solsona et al. 2018) | fm:C07 | control | maintenance |
| ENT-052 | Droplets carrying supplied noncopying DNA (Machatzke et al. 2026) | fm:C09 | control | maintenance |
| ENT-022 | Aster-like nanoparticles (ALNs) | atlas:01 | candidate | formation |
| ENT-023 | Marine microgels and transparent exopolymer particles | atlas:02, fm:K02 | candidate | formation |
| ENT-024 | Prochlorococcus extracellular vesicles | atlas:03 | control | formation |
| ENT-038 | Nanobacteria (mineralo-fetuin particles) | atlas:K1, fm:C01 | control | formation · *found in part* |
| ENT-041 | Mineral-organic particles in incubated natural water | fm:K01 | control | formation |
| ENT-042 | Carbon-sulphur organic structures | fm:K03 | candidate | formation |
| ENT-043 | Chemical gardens | fm:K04, fm:C02 | candidate | formation |
| ENT-044 | Bacterial extracellular vesicles and other particles | fm:K05 | candidate | formation |
| ENT-001 | Parakaryon myojinensis | register:C1 | candidate | unassessed · *not compared with the source* |
| ENT-002 | Borgs | register:G1, atlas:08 | candidate | unassessed · *found in part* |
| ENT-003 | RNA selected from supplied random copolymer libraries | register:K1 | control | unassessed · *not compared with the source* |
| ENT-004 | RQ135 RNA | register:L1 | candidate | unassessed · *not compared with the source* |
| ENT-005 | Template derived from a transfer RNA of E. coli | register:L2 | candidate | unassessed · *not compared with the source* |
| ENT-006 | Replicons generated from DNA seeds by a transcription polymerase | register:L3 | candidate | unassessed · *not compared with the source* |
| ENT-007 | EcorpG | register:L4 | candidate | unassessed · *not compared with the source* |
| ENT-008 | Hammerhead ribozyme | register:M1 | candidate | unassessed · *not compared with the source* |
| ENT-009 | HDV-like and CPEB3 ribozymes | register:M2 | candidate | unassessed · *not compared with the source* |
| ENT-010 | Twister, pistol and hatchet ribozymes | register:M3 | candidate | unassessed · *not compared with the source* |
| ENT-011 | Obelisks | register:P1, atlas:04 | candidate | unassessed |
| ENT-012 | Ambiviruses | register:P2 | candidate | unassessed · *not compared with the source* |
| ENT-013 | Zeta viruses | register:P3 | candidate | unassessed · *not compared with the source* |
| ENT-014 | Betaviroid-like RNAs | register:P4 | candidate | unassessed · *not compared with the source* |
| ENT-015 | Deltaviruses | register:P5 | candidate | unassessed · *not compared with the source* |
| ENT-016 | Viroids | register:R1 | candidate | unassessed · *not compared with the source* |
| ENT-017 | Retrozymes | register:R2, atlas:05 | candidate | unassessed |
| ENT-018 | Unassigned circular RNA set | register:R3 | candidate | unassessed · *not compared with the source* |
| ENT-019 | DmlaVdlRNA1 | register:R4 | candidate | unassessed · *not compared with the source* |
| ENT-020 | CCAV | register:R5 | candidate | unassessed · *not compared with the source* |
| ENT-021 | Yeast prion [PSI+] | register:X1 | candidate | unassessed · *not compared with the source* |
| ENT-034 | Francevillian structures | atlas:16 | candidate | unassessed |
| ENT-035 | Nuvvuagittuq hematite filaments | atlas:17 | candidate | unassessed |
| ENT-039 | Apex chert microstructures | atlas:K2 | control | unassessed |
| ENT-051 | Active coacervates that fragment on dissolution | fm:C08 | control | unassessed |
| ENT-045 | Active microfractures under heat flow | fm:K06 | candidate | not-applicable · *found in part* |
| ENT-047 | FM-001 bistability model | fm:C04 | model | not-applicable · *found in part* |
| ENT-048 | FM-002 finite-growth model | fm:C05 | model | not-applicable · *found in part* |
| ENT-049 | Formation, maintenance and dissolution thresholds (Chen et al. 2026) | fm:C06 | model | not-applicable |

### K.1 Whether the statement each entry quotes is in its source, which this index could not say until version 5.34

Every entry rests its step on a statement of the atlas or of the functional-memory track, written in the entry, and until version 5.34 nothing said whether that statement was in the source. D-0032 says that every statement not confirmed in the source as read is marked, and the register took it up in version 5.33. Every entry now carries `statement`, one of the same five words, and says under `## Against the source` what it was compared with. The atlas was read in full as text on receipt and was extracted again for this comparison, from the file whose hash is in `sources/atlas/README.md`; the files of the track are held. Where the statement was not found in full, the mark follows the step in the table above.

| Of 52 entries, the statement is | Count | Of the 23 that are placed on a step |
| --- | --- | --- |
| found in what was read of its source | 26 | 19 |
| found in part | 8 | 4 |
| different from what the source says | 0 | 0 |
| not found in what was read | 0 | 0 |
| not compared with any text | 18 | 0 |

| Entity | Statement | What it was compared with, and what was not found |
| --- | --- | --- |
| entity ENT-001 | not compared | Not compared: the entry is known here only from register record C1 and carries no statement of a source of its own. That record's own level and signatures are marked in Supplement D.9. |
| entity ENT-002 | found in part | Compared in version 5.34 with the atlas, case 08. Found: the words the entry quotes, in "Precise origins, replication mechanisms and the roles of many genes remain unresolved." **The list they are attached to is the entry's:** the atlas does not say that host assignment remains unresolved, it puts it among the next tests, "Resolve physical location, host assignment, copying and transmission". The entry's quotation is the atlas's, and the list in front of it is not. |
| entity ENT-003 | not compared | Not compared: the entry is known here only from register record K1 and carries no statement of a source of its own. That record's own level and signatures are marked in Supplement D.9. |
| entity ENT-004 | not compared | Not compared: the entry is known here only from register record L1 and carries no statement of a source of its own. That record's own level and signatures are marked in Supplement D.9. |
| entity ENT-005 | not compared | Not compared: the entry is known here only from register record L2 and carries no statement of a source of its own. That record's own level and signatures are marked in Supplement D.9. |
| entity ENT-006 | not compared | Not compared: the entry is known here only from register record L3 and carries no statement of a source of its own. That record's own level and signatures are marked in Supplement D.9. |
| entity ENT-007 | not compared | Not compared: the entry is known here only from register record L4 and carries no statement of a source of its own. That record's own level and signatures are marked in Supplement D.9. |
| entity ENT-008 | not compared | Not compared: the entry is known here only from register record M1 and carries no statement of a source of its own. That record's own level and signatures are marked in Supplement D.9. |
| entity ENT-009 | not compared | Not compared: the entry is known here only from register record M2 and carries no statement of a source of its own. That record's own level and signatures are marked in Supplement D.9. |
| entity ENT-010 | not compared | Not compared: the entry is known here only from register record M3 and carries no statement of a source of its own. That record's own level and signatures are marked in Supplement D.9. |
| entity ENT-012 | not compared | Not compared: the entry is known here only from register record P2 and carries no statement of a source of its own. That record's own level and signatures are marked in Supplement D.9. |
| entity ENT-013 | not compared | Not compared: the entry is known here only from register record P3 and carries no statement of a source of its own. That record's own level and signatures are marked in Supplement D.9. |
| entity ENT-014 | not compared | Not compared: the entry is known here only from register record P4 and carries no statement of a source of its own. That record's own level and signatures are marked in Supplement D.9. |
| entity ENT-015 | not compared | Not compared: the entry is known here only from register record P5 and carries no statement of a source of its own. That record's own level and signatures are marked in Supplement D.9. |
| entity ENT-016 | not compared | Not compared: the entry is known here only from register record R1 and carries no statement of a source of its own. That record's own level and signatures are marked in Supplement D.9. |
| entity ENT-018 | not compared | Not compared: the entry is known here only from register record R3 and carries no statement of a source of its own. That record's own level and signatures are marked in Supplement D.9. |
| entity ENT-019 | not compared | Not compared: the entry is known here only from register record R4 and carries no statement of a source of its own. That record's own level and signatures are marked in Supplement D.9. |
| entity ENT-020 | not compared | Not compared: the entry is known here only from register record R5 and carries no statement of a source of its own. That record's own level and signatures are marked in Supplement D.9. |
| entity ENT-021 | not compared | Not compared: the entry is known here only from register record X1 and carries no statement of a source of its own. That record's own level and signatures are marked in Supplement D.9. |
| entity ENT-028 | found in part | Compared in version 5.34 with the atlas, case 10. The words are the atlas's and **the quotation stops before the condition they stand under.** The atlas says "Established archaeal ancestry and reproduction make this a control, absent extraordinary additional evidence of an independent origin." The entry closes the quotation with a full stop after "a control", which the atlas does not have there, and leaves out "absent extraordinary additional evidence of an independent origin". |
| entity ENT-029 | found in part | Compared in version 5.34 with the atlas, case 11. Found: "Once reproduction and archaeal genealogy are established, retain as a detection-method control, not a new origin." The entry quotes it with its first letter lowered and stops before ", not a new origin". **One word differs:** the entry says a reported doubling time, and the atlas says "Reported culture lag: 30-60 d" beside "Estimated doubling time: 14-25 d". The doubling time is an estimate in the atlas, and a reported one in the entry. |
| entity ENT-038 | found in part | Compared in version 5.34 with the atlas, control K1. Found: that the particles were "reported to form and increase in number" and that work in 2008 "implicated mineral-protein complexes containing fetuin rather than bacterial cells". **The second quotation is the entry's wording.** The atlas draws it as two labels, "More particles" and "≠ new lineage", and the entry writes the symbol as words inside quotation marks, `not a new lineage`. The meaning is the same and the words are not the atlas's. |
| entity ENT-045 | found in part | Compared in version 5.34 with the track's English candidate register, K06. Found, and it is the setting: "Heat flow in model fissures selectively concentrates over 50 compounds and promotes a specified reaction." **That a setting is not an object that could be at a step is the entry's reading** and the track does not say it. |
| entity ENT-046 | found in part | Compared in version 5.34 with the track's candidate register, C03. The Polish original says "jednoznaczne przykłady znanych mikroorganizmów i ich materiału pozakomórkowego, pozytywna kontrola"; the English version says "Known microorganisms and their extracellular material provide positive morphology-recognition controls." **The entry's quotation, `unambiguous examples of known microorganisms`, is its own translation of the Polish,** and is in neither of the track's two texts as English. |
| entity ENT-047 | found in part | Compared in version 5.34 with the track's candidate register, C04, and the track's README. Found: "FM-001 chemical bistability with renewal controls for equating memory with heredity." and, in the track's README, "constructed and checked a bistable renewal counterexample". Not found: that it is a mathematical model, which the entry says. |
| entity ENT-048 | found in part | Compared in version 5.34 with the track's candidate register, C05, and the track's README. Found: "FM-002 finite growth followed by loss controls for equating amplification with a persistent lineage." and, in the README, "ran an independent seeded-growth model". Not found: the entry's description of it as a finite-growth model in those words. |

Of the 52 entries, the statement is found for 26, found in part for 8 and not compared for 18. Four things this does and does not mean. First, the 18 not compared are exactly the entries known here only from a register record: they quote nothing, so there is nothing to compare, and the validator refuses any other state for them, as it refuses *not compared* for an entry placed on a step. Second, what is compared is the statement written in the entry and never the step, which is this index's reading under D-0030, and *found* means that the atlas or the track says it: both are secondary to the papers they name, and the atlas states in its own README that nothing in it is entered as evidence. Third, several sentences that entries quote are the atlas's downgrade criteria, the conditions under which a case would be retired, and an entry that quotes one as the atlas's verdict has made it stronger than a condition: ENT-025, ENT-027, ENT-028 and ENT-029 do, and are marked *found* or *found in part* by whether the words are the atlas's. Fourth, the eight found in part are each small and say where. An atlas phrase is attached to a list the atlas does not give it (ENT-002); a quotation stops before the condition it stands under (ENT-028); one word is changed, estimated to reported, in a doubling time (ENT-029); a symbol is written as words inside quotation marks (ENT-038); and four describe a model or a setting in words the track does not use (ENT-045 to ENT-048), one of them a translation presented as a quotation (ENT-046). They are corrections owed, each in a pass of its own, and **the pass that marks does not correct**.

Read with that warning, the table says something the main text should not be read without. Everything at lineage is a known organism, a known replicator or a fossil of one. The only candidates placed beyond formation are two fossils of extinct organisms and one heritable state of an existing cell. Nothing in any of the three collections is documented crossing from one step to the next, which is the event the hypothesis is about.

## Supplement L. The questions in full

Section 22 gives each open question one entry: its opening, where it stands, what would close it and its caveat. This supplement gives the records themselves, every section of every one in the order it stands, because an entry is a summary and a record is not. Until version 5.32 the sections that no entry carried reached no output at all: the dated measurement sections of Q-001, which hold five corrections of one count; the openings of the seventeen questions written under the heading *The question*; and the notes.

**What is here is rendered, not retyped.** Each entry below is the record under `questions/` and nothing else, so a statement that stands in a record and not here cannot exist. A heading that no renderer reads is refused by the validator, which is how this supplement came to exist.

### Q-001 · At what rate do replicon lineages appear and disappear in nature?

**Status:** open · **Needs:** data · **Threads:** T-03, T-11

#### What would close it

A fitted appearance rate with an interval, against a measured detection floor — including a rate indistinguishable from zero, which would be the first real upper bound on origination in the present.

#### Where it stands

The design is standard in virome work and the adjacent rates are published. The quantity itself has never been reported — including in the cohort where obelisk-alpha was first found, where persistence was measured and acquisition was not. Datasets: PRJNA398089 (762 runs, 104 donors, 98 with 3 or more dates), PRJEB90671 and PRJEB90631 (33 dates, one station, polyA-selected), PRJEB12234, ERP000118.

#### Discussion

This is the quantity the hypothesis needs, and Section 4.2 has recorded its absence since version 1.7 without noticing that the data exist. Longitudinal microbiome series follow the same subjects over months or years, and the obelisk survey itself drew on one of about a hundred people followed for about a year. Catalogue the circular and viroid-like RNAs by visit, score each lineage as present or absent, and fit the appearance rate lambda and the loss rate mu of Section 16.2. Three results are possible and all three are informative: a measurable appearance rate, which gives the first such figure in nature; an appearance rate indistinguishable from zero with a known detection floor, which is the first real upper bound; or appearances that always trace to another subject, which shows the pool is closed and transmission explains it. *Why it was missed:* the paper looked for entities, and this is a measurement on a population. **Verdict, corrected twice.** The first pass said the design was standard but acquisition unreported. A second audit (Supplement I) found that **acquisition by the same host has been recorded, and the paper's claim as written was false.** In a hop plantation, twelve plants were tested for hop latent viroid in 2000, 2001 and 2002; in 2002 two of nine previously negative plants were positive, and the individual plants are identifiable in the published table. New infections are likewise recorded for citrus viroids in orchards, and in a human cohort 50 of 498 initially seronegative individuals later tested positive for hepatitis delta.

What those cases establish is that a host's status changes and that this is observable. What none of them establishes is a new genealogy: each is a change at the level of presence, none reports a numerical detection limit for the earlier negative sample, and transmission from neighbouring hosts is the explanation their own authors reach for. For the entities this paper actually points at the narrower claim still holds: of 104 donors in the obelisk cohort, seven yielded reads of obelisk-alpha and three carried it beyond 200 days, and **no acquisition of an obelisk with an individually calibrated prior negative has been reported.**

So the question survives in a form two steps narrower than it was first written: not whether a host's status changes, but whether a propagating unit appears against a measured floor, with import excluded.

**Measured in version 5.16 and corrected three times since, for one element in one cohort; it is a bound on showing up and not a rate of birth.** `analysis/obelisk_appearance.py` joins the survey's own table of Obelisk-alpha by sample to the archive's read counts and dates for all 762 metatranscriptomes of the 104 donors, and `analysis/obelisk_read_count.py` counts the reads themselves in ~~seven runs~~ 47 runs (version 5.97). Against a prior sample deep enough to have shown it, the element ~~appears once in 68.6 donor-years at risk~~ **appears once in 68.5 donor-years at risk** (version 5.97), in a donor never positive before. From one event the rate is **at most 0.081 per donor-year at 95 percent** (exact Poisson; the point value, 0.015, is not to be quoted without it). It is lost twice. All three events rest on zeros checked in the reads. **In version 5.97 one of the two losses moved:** in the donor of the one appearance the element was counted and not found six weeks after its positive sample, and counted again, two fragments, three months later, so that loss is now counted from the later date. Thirty of the 97 donors the survey reports as without the element were asked once each in their deepest sample, and none holds a fragment. The earlier figures, each overturned by the next check: ~~four appearances in 69.2 donor-years, 0.058 per donor-year (version 5.16)~~, ~~three in 69.0, 0.043 (version 5.17)~~, ~~two in 68.9, 0.029 (version 5.18)~~. A first detection of a named element in a host is an arrival, a bloom from below the floor or a stray read from another library before it is anything else; the figure bounds how often this element newly shows in a person and says nothing about origin.

#### Steps

- [x] **The event defined before anything is counted** (defined in version 5.15, in the section of that version below): first detection, colonisation of a host, activation of material already present, appearance of a variant, or acquisition of a propagation route. These are different events and the model must say which
- [ ] Detection calibrated on positive and negative material (Q-020), without which an appearance and a change in what the method can see are indistinguishable
- [x] Qualifying public series identified with accessions (v2.6)
- [x] The narrowed measurement run on one element in one cohort, from the survey's table and the archive's read counts (version 5.16, in the section of that version below)
- [x] Reads of the element counted in the four runs named in the section of version 5.16 below, against the prediction written there (version 5.18: the prediction failed for one run, and one of the two first detections fell)
- [x] Reads counted in the three runs the remaining return and losses rest on, against the prediction written in the section of version 5.18 below (version 5.20: the prediction held; the return and one loss fell)
- [x] Reads counted in a sample of the runs of donors the survey reports as without the element, and in the nine zeros of its table not yet examined (version 5.97: the zeros were ten; one held two fragments and one loss moved; none of thirty donors holds a fragment)
- [ ] Detection floor measured by matched-matrix spike-in dilution
- [x] A first catalogue of the whole class from the survey's own assemblies, with the test of the restated hit of step 11 applied to it (designed in version 5.117; run in version 5.118: two clusters, four first assemblies, and neither of the two that can be checked is an appearance)
- [x] The reads of the second cluster counted in the ten metatranscriptomes of the two donors it was assembled in, by the rule of version 5.79 (version 5.122: in the first sample of one donor; an appearance and a loss in the other)
- [x] The appearance of the second element tested against an artefact of preparation: the other samples received with it, counted (criterion fixed in version 5.123; version 5.124: the two donors' samples stand under different orders and none shares both order and date, so the five of the same date are to be counted; version 5.125: none of the five holds a fragment, and the appearance stands by the criterion)
- [ ] Per-visit catalogue built with the circularity and strand-co-occurrence detector
- [ ] Appearance and loss rates fitted with detection probability as a separate parameter
- [ ] Each appearance tested for a precursor that itself replicated

#### Caveat

**Added in version 3.2, and it is a constraint on the model rather than on the data.** Three sampling dates and a fixed similarity threshold do not by themselves identify the parameters of a two-state model, and the quantity being modelled must be fixed first: the presence of one unit is not the same quantity as the number of units, and the two are not interchangeable. Published work on occupancy models also shows that false positives inflate estimated appearance and loss rates, so the detection parameter is not a refinement to be added later — it determines the answer.

Presence-only data cannot separate arrival from local origination: the fitted rate merges them. What this question can deliver is an upper bound on origination, not a measurement of it.

#### Unblocks

Closing this question opens: Q-007, Q-010.

#### Version 4.2: a second confound, larger than the first

The caveat above names one confound, that presence-only data merge arrival with local origination. A second was missing and may be the larger of the two.

**Defective genomes arise constantly during ordinary replication, cannot replicate without a helper, and are abundant.** For one coronavirus, 70 percent or more of those present at an examined passage had been generated de novo (search extract). A longitudinal count of replicon lineages appearing and disappearing in sequence data would therefore be measuring, in large part, the production of defective genomes and the availability of helpers — neither of which requires an origin of anything.

So the upper bound this question can deliver is looser than the caveat implies, and the measurement needs a stated rule for excluding sequences that are recognisably derived from a co-present replicon. Indel generation rates in adapting virus populations have been measured, which is where a null expectation for the derived class would come from (Aguilar Rangel and colleagues, 2023; search extract). Q-029 carries the general problem.

#### Version 5.15: the event defined and a prediction written before any table is opened

The author left the choice of the next piece of work to this project (1 December 2026), and this is it, in the only form that can be run from this machine. Building a per-visit catalogue from raw reads, as the steps above describe, needs hundreds of gigabytes and an assembler and cannot be done here. What can be done is narrower: the public deposit of the obelisk survey (purl.stanford.edu/wb363nt3637) lists, beside its large archives, small ones named as tables and as revision data. **Only the list of file names has been read. No table has been opened.**

**The event, fixed now.** One *appearance* is: for one named element in one donor, a sample with reads of the element, preceded by at least one earlier sample from the same donor with none, where the earlier sample was deep enough that the element would have been seen with probability 0.95 or more at the abundance it later shows in that donor. One *loss* is the same in reverse. A positive first sample is neither. This is **first detection in a host against a calibrated prior negative**. It is not an origin, not an acquisition of competence, and by the caveats above it cannot separate arrival from local formation.

**The denominator, fixed now.** Donor-intervals at risk: pairs of consecutive samples of one donor in which the earlier one meets the depth condition.

**Prediction, 1 December 2026, before looking.** The survey's own summary is that seven of 104 donors yielded reads of one element and three carried it beyond 200 days. On that I predict: **between zero and three qualifying appearances; most positive donors positive at their first sample or lacking a calibrated prior negative; and the tables will not carry per-sample depth in a form that allows the depth condition to be applied at all**, in which case the result is that the deposit cannot answer the question, and that is recorded as the result.

**What would count as the prediction failing:** five or more qualifying appearances, or a usable per-sample table of reads and depth by donor and date.

#### Version 5.16: the measurement, and what happened to the prediction

Run on 1 December 2026, after the event, the denominator and the prediction of the section above were committed and pushed. Inputs, checksums and the saved output are in `analysis/obelisk-appearance/`.

| | |
| --- | --- |
| Cohort | 762 metatranscriptomes, 104 donors, BioProject PRJNA398089 |
| Content of the element known for | 43 runs of 7 donors, from the survey's table; the other 97 donors taken as negative on the survey's statement |
| Positive samples | 28 |
| Intervals at risk (earlier sample negative) | ~~617, which is 69.2 donor-years~~ ~~**5.17:** 616, which is 69.0 donor-years~~ ~~**5.18:** 615, which is 68.9 donor-years~~ ~~**5.20:** 614, which is 68.6 donor-years~~ **5.97:** 613, which is 68.5 donor-years |
| Appearances as defined | ~~4: two first detections (donors 2071 and 3034), two returns after a gap (donors 2025 and 2068)~~ ~~**5.17: 3**, two first detections (donors 2071 and 3034) and one return after a gap (donor 2025)~~ ~~**5.18: 2**, one first detection (donor 3034) and one return after a gap (donor 2025)~~ **5.20: 1**, a first detection (donor 3034) |
| Losses | ~~4~~ ~~**5.17:** 3~~ **5.20:** 2 **5.97:** 2, one of them at a later date in its donor |
| Rate, all appearances | ~~0.058 per donor-year, 95 percent interval 0.016 to 0.148~~ ~~**5.17:** 0.043 per donor-year, 95 percent interval 0.009 to 0.127~~ ~~**5.18:** 0.029 per donor-year, 95 percent interval 0.004 to 0.105~~ **5.20:** one event, at most 0.081 per donor-year at 95 percent |
| Rate, first detections only | ~~0.029 per donor-year, 95 percent interval 0.004 to 0.104~~ ~~**5.17:** 0.029 per donor-year, 95 percent interval 0.004 to 0.105~~ **5.18:** 0.015 per donor-year, 95 percent interval 0.000 to 0.081 |

**The prediction failed, in its main part.** It said the public tables would not carry depth by sample and that the deposit could therefore not answer the question. The deposit alone does not; joined to the archive's run table, which gives the read count and date of every run, it does. ~~On the count it said zero to three and the definition gives four.~~ **Corrected in version 5.17:** on the count it said zero to three, and once the zero that held reads is no longer read as an absence the definition gives three, so that part held.

**Two defects of the definition written beforehand, found by running it.** It did not separate a first detection from a return in a donor already positive, so both are reported. And its depth condition refers to the abundance the element later shows in that donor, which is undefined for a donor never positive; the denominator was therefore computed without a depth condition, and the script prints two sensitivity rows added afterwards and labelled so (~~61.1 and 68.9~~ 60.9 and 68.7 donor-years as corrected in version 5.17, the count unchanged).

**An error caught before this was recorded.** The first run reported seven appearances. Three were artefacts: four runs of the listed donors are in the archive and absent from the survey's table, and the script had taken absent to mean zero. Their content is unknown; they are now left out and counted as left out.

**What the number is, and is not.**

- It is the first rate of this kind this project has computed, and the first of Q-001's three possible outcomes: a measurable appearance rate, small.
- It is not a rate of origin. The element is named and its sequence known, so its appearance in a new host is by default a transmission or a bloom. It is also not an acquisition of competence.
- Both first detections are single positive samples of about 49 and 13 reads in series otherwise negative, in a cohort where another donor carries the element at up to a thousand times that content. A stray read from another library cannot be excluded without the sequencing batches, which are not in either input. **Version 5.18:** one of the two is no longer a first detection; the remark holds for the one that stands, of eleven fragments.
- **A zero in the survey's table may not be zero reads.** The deposit's per-donor summary is not reproduced by its per-sample sheet. Its read totals differ from the archive's by up to a fifth; for donor 2071 the two agree with a single positive sample; for donor 3034 the summary gives a mean of 3 reads per sample where one positive sample among six implies about 2. ~~Both first detections rest on the earlier sample being an absence, and for donor 3034 that is not established.~~ **Corrected in version 5.18:** the reads say the opposite of what this cross-check suggested. Donor 3034's earlier sample is empty; donor 2071's is not.
- No detection floor was measured. The step asking for one, by spike-in dilution, stands.
- One element, one cohort, one body site.

**What it is worth.** It is the baseline any later claim has to beat: a new element reported as appearing in a host must appear more often than a known one does by arrival alone, or the appearance shows nothing.

#### Version 5.17: one of the table's zeros was not an absence

Found on 1 December 2026, an hour after version 5.16 was pushed, in a file of the same deposit that 5.16 had not opened: the survey's variant calls for the element in this cohort (`analysis/obelisk-appearance/lp_SNPs.vcf`, 59 called sites, depth by run).

- Its 29 runs are the 28 the table gives as positive, and SRR5950426, which the table gives as 0. That run has depth at 27 of the 59 sites and at most 4. The three positive runs with the fewest reads by the table, about 12 to 13 each, have depth at 34 to 49 sites and at most 4 to 6.
- SRR5950426 is the sample of donor 2068 on 5 October 2015. Version 5.16 counted a loss into it and a return out of it. Both go: the donor carried the element throughout.
- ~~**Corrected count: three appearances and three losses in 69.0 donor-years at risk**, 0.043 per donor-year (0.009 to 0.127). The two first detections are untouched by this, and the rate for first detections alone is 0.029 (0.004 to 0.105).~~ **Superseded in version 5.18, below:** one of the two first detections fell when the reads were counted.
- The other 14 zeros of the table are not in the variant file. What put a run into that file is not stated, so this does not show those runs held no reads. It does show that the table's 0 is not a count of zero, which is what the cross-check of 5.16 could only suspect.
- The deposit's small archive of working files would have said which runs were searched and at what depth. It unpacks to 5,867 files of zero bytes and one with content; the full copies are inside an archive of 216 GB that was not fetched. Recorded in `analysis/obelisk-appearance/README.md` with the checksum.

The script now prints both readings, and its self-test holds a case for a zero that a second file contradicts.

**The next test, and its prediction written before any read file is opened**

What would settle the point above is not in a table. It is in the reads: count, in the run itself, the reads that match the element. Four runs are enough. Two are the earlier negatives the first detections rest on, SRR5949222 (donor 2071) and SRR5949148 (donor 3034). Two are the positive samples that follow them, SRR5949120 and SRR5949435, and they are the control: a count that finds nothing in a run the survey reports as positive has tested nothing.

**Prediction, 1 December 2026.** No read file has been opened and no reference sequence fetched. The two positive runs show reads of the element, within a factor of two of about 49 and about 13. SRR5949222 shows none. SRR5949148 shows none, or at most two.

**What would count as failing:** three or more matching reads in either earlier run, in which case that first detection is not one and the count of first detections falls; or a positive run showing none, in which case the test is void and says nothing.

#### Version 5.18: the reads counted, and one of the two first detections falls

Run on 1 December 2026 by `analysis/obelisk_read_count.py`, on the eight read files of the four runs named above, 2.68 GB, each with the archive's size and MD5. A read is kept if it holds an exact 31-mer of the element; fragments are counted, a fragment being a pair of mates. Inputs, the extraction command and every kept read are in `analysis/obelisk-appearance/reads/`.

| Run | Donor | What it is | The table implies | Fragments counted |
| --- | --- | --- | --- | --- |
| SRR5949120 | 2071 | positive, the control | about 49 | 46 |
| SRR5949435 | 3034 | positive, the control | about 13 | 11 |
| SRR5949222 | 2071 | the earlier sample, 0 in the table | 0 | **2** |
| SRR5949148 | 3034 | the earlier sample, 0 in the table | 0 | 0 |

**The prediction failed for one run of the four.** The controls held, so the count can see what the table sees. SRR5949148 holds none, as predicted. SRR5949222 was predicted to hold none and holds two fragments, four mates. The failure criterion was written as three or more matching reads without saying whether a read is a mate or a fragment, which is a defect of the prediction; on either reading the plain statement that the run shows none is false.

**What falls.** Donor 2071 carried the element on 15 June 2015, at about three fragments in ten million, eleven days before the sample version 5.16 called its first detection, where it is at about sixty in ten million. That is a rise of some twentyfold from below what the table records, and not an arrival. Two of the four mates differ from the reference where the same donor's later sample agrees with them, which is what presence in this donor predicts; it does not exclude a stray read from another library carrying the same variants.

**What stands.** Donor 3034: no fragment in 10.4 million on 8 July 2015, eleven in 4.9 million on 4 August. At the later abundance about 23 were expected in the earlier sample. This is the one appearance in the cohort whose earlier absence has been checked in the reads.

~~**The count now: two appearances in 68.9 donor-years at risk**, one first detection and one return; 0.029 per donor-year (0.004 to 0.105), and 0.015 (0.000 to 0.081) for the first detection alone. Three losses.~~ **Superseded in version 5.20, below.**

**What the three corrections of one day show together.** The count went four, three, two as each zero of the survey's table was set against other evidence. Of fifteen zeros, three have been examined and two held reads. The cross-check of version 5.16 pointed at the wrong donor: it doubted donor 3034's zeros and cleared donor 2071's, and the reads say the opposite of the two earlier samples. The return in donor 2025 and all three losses rest on zeros nobody has examined. And the denominator rests on 97 donors the survey reports as without the element, which now means without it above a level the table does not state.

**The next test, and its prediction written before those read files are opened**

Three runs carry what is left: SRR5949284 (donor 2025, 28 August 2014), on which one loss and the return both rest; SRR5949586 (donor 2071, 19 August 2015) and SRR5950377 (donor 3034, 17 September 2015), on each of which one loss rests.

**Prediction, 1 December 2026.** None of the three files has been opened. SRR5949284 holds at least one fragment, so that the loss and the return in donor 2025 both go and the count of appearances falls to one. SRR5950377 holds none. On SRR5949586 no prediction is made in either direction.

**What would count as failing:** no fragment in SRR5949284, or one or more in SRR5950377.

#### Version 5.20: three more zeros counted, and the prediction held

Run on 1 December 2026, on the six read files of the three runs named above, 2.70 GB, each with the archive's size and MD5.

| Run | Donor | What rested on its zero | Fragments counted |
| --- | --- | --- | --- |
| SRR5949284 | 2025 | one loss and the return | **9** |
| SRR5949586 | 2071 | one loss | 0 |
| SRR5950377 | 3034 | one loss | 0 |

**The prediction held in both of its parts**: at least one fragment in the first, none in the last. On the middle run none was made.

**What falls.** Donor 2025 carried the element in all three of its samples, at about 13, 9 and 27 fragments. The loss counted into the second and the return counted out of it were neither.

**What stands, and on what.** One appearance, the first detection in donor 3034. Two losses, in donors 2071 and 3034. Each of the three rests on a zero that was counted in the reads and found empty.

**The figure, stated as a bound.** One event in 68.6 donor-years at risk: **at most 0.081 per donor-year at 95 percent**. An outside review of version 5.18, received on the day this was run, pointed out that a number which had fallen at every check was being quoted with a central value in three files. It is right. Until the zeros below are examined the figure is an upper bound and is written as one.

**What is still unexamined.** Nine of the fifteen zeros in the survey's table, none of which carries an event. And the 97 donors the survey reports as without the element: three of six zeros examined held reads, so *without* means below a level the table does not state. An appearance hidden there would raise the count, which is why the bound is on first detections above that level and on nothing wider.

#### Version 5.79: ten zeros and six donors, a prediction written before any read is fetched

Written on 1 December 2026 and committed before a single read file of the runs below was fetched; the commit of this version is the evidence of the order. It is the step listed above as *reads counted in a sample of the runs of donors the survey reports as without the element, and in the nine zeros of its table not yet examined*.

**What will be counted,** by the method of versions 5.18 and 5.20 (every read holding an exact 31-mer of the element, each file fetched whole and its MD5 compared with the archive's before anything is read from it):

| Run | Donor | Date | Why |
| --- | --- | --- | --- |
| SRR5950426 | 2068 | 2015-10-05 | a zero of the table with depth at 27 sites of the survey's variant file: **the control**, known to hold reads |
| SRR5950375, SRR5950383, SRR5963925, SRR5950464, SRR5950281, SRR5950429 | 2071 | 2015-09-16 to 2016-07-06 | the six zeros after the loss in this donor |
| SRR5949267 | 3034 | 2015-06-23 | the zero before the examined zero that precedes the one appearance |
| SRR5950332, SRR5950460 | 3034 | 2015-12-11, 2016-02-02 | the two zeros after the loss in this donor |
| SRR5950270, SRR5949424, SRR5950295, SRR5949484, SRR5949159, SRR5950289 | 2079, 3009, 2083, 3006, 3001, 2085 | one each | donors the table does not list |

The zeros are ten and not nine: the count of nine in version 5.20 left out the control, which is a zero of the table that the variant file had already shown not to be an absence.

**How the six donors were drawn.** From the 97 donors with metatranscriptomes that the survey's table does not list, sorted by number, six by `random.Random(20261201).sample`; for each, the metatranscriptome with the most reads, since the deepest sample is the one most able to show a low level. Drawn before anything was fetched and not to be redrawn.

**The prediction.**

1. **The control holds at least one fragment.** If it holds none, the method is not seeing what the variant file saw and nothing below can be read.
2. **Donor 2071, six later zeros: at most one holds a fragment.** If two or more do, the loss in donor 2071 falls.
3. **Donor 3034, three zeros: none holds a fragment.** If the run of 23 June 2015 holds one, **the one appearance falls**: the element was in that donor before the sample that was counted empty, and the first detection of August 2015 is a return. The count of appearances is then zero. If either later run holds one, the loss in donor 3034 falls.
4. **The six donors the table does not list: none holds a fragment.** If any does, *without the element* in the survey is not an absence at this depth, and both the donor-years at risk and the meaning of a first detection are wrong as now computed. How many of the six do is then the result.

**How the bound will be restated, fixed now.** An appearance is a first detection in a donor preceded by a sample in which the reads were counted and none found; a loss is a last detection followed by such a sample. The bound is the exact Poisson upper limit at 95 percent on the count of appearances over the donor-years at risk, written as a bound and with no central value. If part 4 fails, no bound is restated in the same pass: the denominator is then a question and not a number.

**What this cannot show, whatever it finds.** An exact 31-mer is a floor, so a run with none may hold a diverged variant. Six donors of 97 is a sample, and one run of each is one date. And a first detection, counted empty before, is still an arrival, a bloom from below the floor or a stray read from another library as readily as a beginning.

#### Version 5.80: the fetch was started three times and stopped; nothing is counted

Recorded on 1 December 2026, because an attempt that did not complete says how it failed and what would complete it.

- **First start:** stopped at once, before anything was fetched. One run of the sixteen, SRR5949424, has a single read file in the archive, and the driver expected a pair.
- **Second start:** six files were fetched and their MD5 sums agreed with the archive's, and no output was written for any of them. The driver called `bash` from Python, which on this machine is not the shell the pipeline was written for. Stopped after half an hour; the six files were discarded.
- **Third start:** with the pipe run as two processes and tested on a constructed file. **Stopped after nine minutes on the author's instruction to close the pass.**

**What was seen before it stopped, said so that it is not carried in silence.** One run had completed: SRR5950375, donor 2071, 16 September 2015, both files verified, and it held no read of the element. The first file of the control, SRR5950426, held reads. Both are what the prediction of version 5.79 says, and neither is recorded as a count: one run of sixteen is not the test, the control is half fetched, and the kept files were removed with the rest. **The prediction stands as written and untested.**

**How to complete it.** The driver is now in the repository, `analysis/obelisk_fetch_count.py`, with a self-test of the pipe. From the repository root, with a work folder outside it and about 15 GB free:

```sh python analysis/obelisk_fetch_count.py --self-test python analysis/obelisk_fetch_count.py --work WORK SRR5950426 SRR5950375 SRR5950383 SRR5963925 SRR5950464 SRR5950281 SRR5950429 SRR5949267 SRR5950332 SRR5950460 SRR5950270 SRR5949424 SRR5950295 SRR5949484 SRR5949159 SRR5950289 ```

It took about nine minutes for three files, so some three hours for the thirty-one. Then the rows of `WORK/files_new.tsv` go into `analysis/obelisk-appearance/reads/files.tsv`, the sixteen runs into the list in `analysis/obelisk_read_count.py` (which must learn that SRR5949424 has one file), and the result is set beside the four parts of the prediction, whichever way each comes out.

#### Version 5.94: the power of the step that is running, and a second stage of 24 donors, recorded before any count is seen

The author said on 1 December 2026 to do this measurement with the best power known. Written while the fetch of the sixteen runs of version 5.79 is running and before any of its counts has been looked at. What has been seen is what the section of version 5.80 says and no more: one run of the sixteen was empty and the first file of the control held reads.

**What a run can see** (`analysis/obelisk_power.py`, saved in `analysis/obelisk-appearance/power.txt`). A run shows at least one counted fragment with probability 0.95 if the element is there at a relative content of 2.996 over nine tenths of its fragments. For the sixteen runs that floor lies between 1.6 x 10^-7 and 7.7 x 10^-7. The lowest content counted so far in this cohort is about 3 x 10^-7 (donor 2071, June 2015), and thirteen of the sixteen runs would show that level with a probability of at least 0.85.

**The run that matters most is the shallowest.** The one appearance this measurement has rests on donor 3034 being empty before August 2015. The run of 23 June 2015, SRR5949267, has 4.3 million fragments: its floor is 7.7 x 10^-7, and it would show a content of 3 x 10^-7 with probability 0.69. **So if it is found empty, there remains about one chance in three that a level like the lowest seen elsewhere was there and missed,** and the appearance stands on that footing and no firmer. This is said now so that an empty run is not later read as an absence.

**What six donors can see.** If a tenth of the 97 unlisted donors carried the element at a content their runs would show, six donors asked once each would find at least one with probability 0.44 to 0.47. That is less than a coin. If none of six shows it, the carriers are below 39 percent at 95 percent, which bounds very little.

**The second stage.** Twenty-four further donors, drawn by `random.Random(20261202).sample` from the 91 unlisted donors that stage one did not take, the deepest metatranscriptome of each (the run accessions are in `power.txt`). With thirty donors the same probability is **0.95 to 0.96**, and if none shows the element the carriers are **below 10 percent at 95 percent**. Drawn before any count of either stage was seen, and not to be redrawn.

**The prediction for the second stage,** written on 1 December 2026: none of the 24 runs holds a fragment of the element. With stage one, part 4 of the prediction of version 5.79 then reads: none of 30. **If one or more does,** the number of the 30 is the result, *without the element* in the survey is not an absence at these depths, and no bound is restated in the same pass, as that version already said.

**What the power does not buy.** A donor is asked once, on the date of its deepest run; a carrier that held the element only at other dates is missed, so the real power is below the figures above, and the 10 percent is a bound on carriers *at the date asked*. An exact 31-mer is a floor on its own account. And thirty of 97 is still a sample.

#### Version 5.97: the counts, beside the predictions of versions 5.79 and 5.94

Counted on 2 December 2026, when both fetches had finished and not before. Forty runs: the ten zeros of the survey's table that had not been counted, and one run each of thirty donors the table does not list. The saved result is `analysis/obelisk-appearance/reads/results.txt`; the bound is recomputed in `analysis/obelisk-appearance/results.txt`.

| Prediction | Written in | Result | |
| --- | --- | --- | --- |
| 1. The control holds at least one fragment | 5.79 | 5 fragments | held |
| 2. Donor 2071, six later zeros: at most one holds a fragment | 5.79 | none of six | held |
| 3. Donor 3034, three zeros: none holds a fragment | 5.79 | **one of three: the sample of 11 December 2015 holds 2 fragments** | **failed** |
| 4. Six donors the table does not list: none holds a fragment | 5.79 | none of six | held |
| The 24 further donors of the second stage: none holds a fragment | 5.94 | none of 24 | held |

**The one appearance stands, on the footing stated beforehand.** The sample of donor 3034 of 23 June 2015 holds no fragment, so two samples before the first detection of 4 August were counted and found empty. That run is the shallowest of the forty: as version 5.94 said before it was read, it would have shown a level like the lowest seen elsewhere with probability 0.69, so about one chance in three remains that such a level was there and missed.

**One of the two losses was not a loss where it was counted.** In donor 3034 the element was in the sample of 4 August 2015, was counted and not found on 17 September in 15.3 million reads, and was counted again, two fragments in 8.1 million reads, on 11 December; on 2 February 2016 it was not found in 13.9 million. Version 5.79 said that a fragment in either later sample would make the loss in this donor fall, and it falls as it was counted, from August to September. By the rule fixed in that version a loss is a last detection followed by a sample counted and found empty, so a loss stands in this donor from 11 December 2015 to 2 February 2016. The count of losses is two as before; one of them has moved.

**What the two fragments say about the zeros.** If the element had been in the September sample at December's level, that run would have shown it with probability 0.97 (two fragments in 8.1 million reads is a content of 2.5 x 10^-7; the September run holds 15.3 million). So between September and December the element either fell below what a deep run sees and rose again, or left and came back, or the two fragments are not this donor's. **Whichever it is, a sample counted and found empty was followed by a detection in a donor already known to carry the element.** The one appearance rests on exactly that pattern, with the difference that the donor was not known to carry it before: two empty samples and then a detection. This result does not remove the appearance. It shows, inside the same donor, that the pattern occurs without anything having begun.

**Whose version of the element the two fragments carry** (exploratory, added after the count was seen; `results.txt` holds the figures). One mate of one fragment has 31 stretches of 31 bases that differ from the reference, and 14 of them occur in this donor's own sample of August and in none of the samples of donors 2071, 2025 and 2068 that were counted. That is what presence in the donor predicts. Most of the comparison cannot be made: the August sample holds 11 fragments and covers little of the element, and the other mates fall where it has nothing. A stray read from this donor's own August library is not excluded, because the archive's read names do not carry the run and the lane.

**Thirty donors of the 97 that the survey reports as without the element, asked once each in their deepest sample: none holds a fragment.** Part 4 held, so the bound is restated, by the rule fixed beforehand. On the assumptions of version 5.94, donors carrying the element at a level these runs would show are **below 10 percent at 95 percent, on the date asked**. That is the first check of the survey's word *without* in the reads themselves, and it supports the denominator; it is a sample of 30 of 97, each on one date.

**The bound, restated by the rule of version 5.79.** One appearance in 68.5 donor-years at risk: **at most 0.081 per donor-year at 95 percent**, exact Poisson, written as a bound and with no central value. The donor-years fall from 68.6 because the interval after the December sample is no longer one in which the earlier sample was empty. All fifteen zeros of the survey's table have now been examined against the reads or the variant file, and four of them held the element.

**How exact this is, said where the result stands.**

- **One file of the 76 could not be had.** The second read file of run SRR5950270 (donor 2079) is listed by the archive with a size and a checksum, and its address returns an empty directory by HTTPS and no file by FTP. That run is counted on its first file alone, and a fragment whose only matching read is the second mate is missed in it.
- **Four other runs have one read file in the archive** (SRR5949424, SRR5949378, SRR5950339, SRR5950451) and are counted on it whole.
- **Seven downloads went wrong.** Four ended short of the archive's size with no error raised, one came at the full size with an MD5 that was not the archive's, and two failed with an error. Each was fetched again in one piece; every file used has the archive's size and MD5.
- **An exact stretch of 31 bases is a floor.** Donor 3034's own copy of the element differs from the reference so often that most stretches of its reads are not the reference's; a fragment is counted if any one stretch in either mate is.
- **No count was read before both stages had finished**, except what version 5.80 records as seen when the first attempt was stopped.

**The forecast of version 5.92** is not scored: the question is not closed. What happened is on its second branch as much as its first: the appearance stands as a bound, and the same donor shows that a detection after empty samples need not be an arrival.

#### Version 5.117: a first catalogue of the whole class, by the survey's assemblies, designed before the tables are joined

Written on 2 December 2026. Everything this question has measured is of one element, chosen because the survey followed it in this cohort. Decision D-0038 restated the hit of step 11 as a property of a catalogue: more appearances with no recognisable relative than a calibration allows. The calibration was made in version 5.115 (Q-049). **The catalogue has a cheap first form that was not seen until the calibration's table was open:** the survey's table of 7,202 obelisks names, for each, the run it was assembled from, and this repository holds the cohort's runs with donor and date.

**What is counted** (`analysis/obelisk_catalogue.py`, whose header states the rule). A detection is an obelisk of the table assembled from a metatranscriptome of the cohort. An appearance is the first detection of a cluster in a donor who has a metatranscriptome of an earlier date. An orphan is a cluster that, hidden, has no relative in another cluster at the threshold read in version 5.115. The test is the one of the simulation: are orphans a larger share of the appearing clusters than of the other clusters of the table, by Fisher's exact test, one-sided.

**What is weaker here than the rule of version 5.79, said before the result.** That rule asks for a sample *counted and found empty* before a first detection. Here an earlier sample only has no obelisk of that cluster in the survey's table. The table does not say which runs the survey searched, and an obelisk too thin to assemble is not in it; version 5.97 found two fragments of the element in a sample the survey's own table gave as zero. **So an appearance by assembly is an upper bound on appearances,** and arrival, a return from below what assembly sees, and a beginning all give one.

**What is known before the tables are joined.** From this question: one appearance of Obelisk-alpha by counted reads, among seven donors who carry it. From the table, looked at for its form only: its first three rows are of alpha in runs of two donors of this cohort, and ten of its 7,202 values begin with the cohort's own prefix. From version 5.115: alpha's cluster is an orphan when hidden.

**What is expected.**

- **E1.** Between 10 and 60 obelisks of the table were assembled from this cohort's metatranscriptomes, in one to eight clusters.
- **E2.** Between one and ten appearances by assembly, all clusters together.
- **E3. The test does not reject,** and with that number of appearances its power, at one beginning for every ten arrivals, is below 0.2. A cohort of this size cannot do what step 11 asks, whichever picture holds.
- **E4.** More than half of the pairs of donor and cluster are of alpha's cluster.

**What it would mean.** If E3 holds, the gain is a number the programme has lacked: how many appearances a real cohort yields for every donor-year, and so how large a cohort the 300 appearances of version 5.115 ask for. If the test rejects, the first thing to doubt is the catalogue and the second is the assumption that clusters found in people are like the rest of the table; a rejection here would be reported as a result about the method.

#### Version 5.118: the catalogue. Every expectation held, and neither first assembly that can be checked is an appearance

Run on 2 December 2026 after the design and the expectations of version 5.117 were committed and pushed; the saved run is `analysis/obelisk-catalogue-results.txt`.

| Expectation | Result | |
| --- | --- | --- |
| E1. Between 10 and 60 obelisks of the table were assembled from this cohort, in one to eight clusters | 18 obelisks, from 18 of the 762 metatranscriptomes, in 2 clusters | held |
| E2. Between one and ten appearances by assembly | 4, in four donors | held |
| E3. The test does not reject, and its power at one beginning for every ten arrivals is below 0.2 | orphans are 2 of the 4 appearances and 302 of the 1,742 other clusters; p = 0.14; power 0.05 | held |
| E4. More than half of the pairs of donor and cluster are of alpha's cluster | 4 of 6 | held |

**The catalogue of this class in this cohort is two clusters.** Of 104 donors watched for 71.8 donor-years between first and last sample, four have an obelisk of alpha's cluster assembled and two have one of a second cluster, which the survey's table names delta and which has a relative when hidden.

**Added after the result was seen: the survey's own count of the element's reads, set beside its assemblies.** The survey's table of alpha's content by run, which this question has used since version 5.16, has the element in seven donors; an obelisk of its cluster was assembled in four of them. Of 28 runs with a content above zero, 13 have one assembled. And both first assemblies of alpha that the catalogue counts as appearances follow samples in which the element was already there by content: in donor 2068 a month before, and in donor 5001 three months and six weeks before.

**So neither first assembly that can be checked is an appearance.** And the one appearance this question holds by counted reads, in donor 3034 on 4 August 2015 after a sample counted and found empty, is of a donor in which nothing was ever assembled. The catalogue by assembly and the count of reads agree on no event.

**What that does to the test and to the yield.** The test was applied to four events, of which two are now known not to be appearances. The two that remain are both of the second cluster, cannot be checked against a count of its reads because none is held, and fall on one date, 23 December 2014, in two donors whose samples carry the same site letter. The figures the program prints from the four, 0.056 appearances for a donor-year and 5,384 donor-years for 300, are computed from a count half of which is wrong, and are not a yield. What stands without them: this cohort holds two clusters of the class, and by any rule the 300 appearances of version 5.115 are some two orders of magnitude more than it can give.

**What it means for step 11.** A catalogue made from assemblies cannot serve it, because what assembly records as a first is a crossing of its own threshold. The design said before the result that such an appearance would be an upper bound; it is worse than a bound, since it also missed the one event the reads show. The catalogue step 11 needs is the rule of version 5.79 applied to a class: the reads of every cluster counted in every sample.

**What it does not show.** Whether the two first assemblies of the second cluster are appearances. Whether their one date in two donors of one site is a shared batch: the table held has no batch. Which runs the survey searched. And the expectations that held were not bold ones.

#### Version 5.119: the reads of the second cluster in ten samples, a prediction written before any read file is fetched

Written on 2 December 2026. The catalogue of version 5.118 holds two first assemblies of a second cluster, the survey's delta: in donors 4016 and 4022, both on 23 December 2014, both donors of one site. Nothing held says whether the samples before them were empty. For the first element both first assemblies that could be checked followed samples that already held it.

**What is to be fetched and counted.** The ten metatranscriptomes of the two donors, five each: three in which the survey assembled the element, three before a first assembly, and four after one in which nothing was assembled. The seeds are the 31-mers of the seven sequences of the cluster in the survey's table. The rule is the one fixed in version 5.79: a fragment is a pair of reads of which either mate holds an exact 31-mer of the element, and an appearance is a first sample with a fragment, preceded by a sample counted and found to hold none. The programs are `analysis/obelisk_fetch_count.py --element delta` and `analysis/obelisk_delta_count.py`.

**One thing differs from the first element and is said now.** This cluster has a relative in another cluster, and a read of a relative can hold one of its 31-mers. So the count is given twice: every fragment, and only those of which a mate has at least half of its 31-mers the element's.

**What is expected.**

- **D1.** Each of the three runs in which the survey assembled the element holds at least 20 fragments. They are the control: if one does not, the seeds or the fetch are at fault and nothing else is read.
- **D2. In at least one of the two donors a sample before the first assembly holds fragments,** so that at most one of the two first assemblies stands as an appearance. For the first element neither stood.
- **D3.** Of the four samples after a first assembly in which nothing was assembled, at least two hold fragments.
- **D4.** In donor 4022 fragments are found on at least one date other than 23 December 2014. If they are found on that date alone, in the one run of that donor that is three times deeper than its others, a batch shared with donor 4016 is the likelier reading, and that is said now and not after.
- **D5.** Fewer than one kept fragment in ten is a read of a relative.

**What it cannot show.** Whether one date in two donors of one site is a shared batch, if both donors hold the element on other dates too: no batch is in the tables held. And an element below one fragment in a sample: for each empty sample the program gives how many fragments the content of the donor's first positive sample would have put there.

#### Version 5.122: the reads of the second element. One of its two first assemblies is an appearance, and the element is gone again within five months

Fetched and counted on 2 December 2026 after the design and the expectations of version 5.119 were committed and pushed; the saved run is `analysis/obelisk-appearance/reads-delta/results.txt`. Nineteen read files of the ten runs, each with the archive's size and MD5.

| Run | Donor | Date | Reads | Fragments with a 31-mer of the element | Of them the element's own | In the catalogue of version 5.118 |
| --- | --- | --- | --- | --- | --- | --- |
| SRR5949389 | 4016 | 2014-11-12 | 8,876,351 | 563 | 552 | before the first assembly |
| SRR5949418 | 4016 | 2014-12-23 | 4,224,493 | 2,951 | 2,825 | assembled, the first |
| SRR5949451 | 4016 | 2015-03-17 | 8,494,779 | 139 | 138 | nothing assembled |
| SRR5949345 | 4016 | 2015-05-12 | 4,136,508 | 58 | 58 | nothing assembled |
| SRR5949244 | 4016 | 2015-07-29 | 8,006,206 | 2,545 | 2,477 | assembled, the second |
| SRR5949306 | 4022 | 2014-11-12 | 11,259,465 | 0 | 0 | before the first assembly |
| SRR5949168 | 4022 | 2014-12-09 | 3,947,010 | 0 | 0 | before the first assembly |
| SRR5949419 | 4022 | 2014-12-23 | 13,784,439 | 1,848 | 1,817 | assembled, the only one |
| SRR5949183 | 4022 | 2015-02-04 | 4,008,478 | 6 | 6 | nothing assembled |
| SRR5949365 | 4022 | 2015-05-14 | 3,242,229 | 0 | 0 | nothing assembled |

| Expectation | Result | |
| --- | --- | --- |
| D1. Each run in which the survey assembled the element holds at least 20 fragments | 2,951, 2,545 and 1,848 | held: the seeds and the fetch work |
| D2. In at least one donor a sample before the first assembly holds fragments | donor 4016, 563 fragments six weeks before | held |
| D3. Of the four samples after a first assembly with nothing assembled, at least two hold fragments | three of four: 139, 58 and 6 | held |
| D4. In donor 4022 fragments are found on a date other than 23 December 2014 | six fragments on 4 February 2015 | held, on six fragments |
| D5. Fewer than one kept fragment in ten is a read of a relative | 237 of 8,110 | held |

**In donor 4016 the first assembly was not an appearance.** The element is in the donor's first sample, and in all five, over eight and a half months. It was there six weeks before the survey first assembled it, and it was assembled in the two samples where it is densest. That is the third first assembly of four in this cohort known not to be an appearance.

**In donor 4022 it is an appearance by the rule of version 5.79, and then a loss.** Two samples counted and found empty, of 11.3 and 3.9 million reads; at the content of the first positive sample they would have held about 1,500 and 530 fragments. Then 1,848 fragments two weeks after the second empty sample, six fragments six weeks later, and none fourteen weeks after that. The element came between 9 and 23 December 2014 and was nearly gone by February.

**The shared date.** The appearance falls on the day of donor 4016's densest sample, at a fifth of that sample's content, in two donors whose samples carry one site letter. Two things in the counts speak against a batch shared by the two samples. On the other date the two donors share, 12 November 2014, donor 4016 holds 563 fragments and donor 4022 none in 11.3 million reads. And donor 4022 holds its six fragments on a date on which donor 4016 has no sample. Neither excludes it: no batch is in the tables held, and the expectation D4 held on six fragments.

**What it adds to this question.** A second appearance by counted reads, of a second element, and like the first it is brief: the first element was in donor 3034 at one visit, absent at the next, and back as two fragments. Both elements were known beforehand and both are in another donor of the cohort at the time, which is what arrival gives under either picture. **It adds an event and no rate:** this element was counted in two donors of the 104, the two in whom it had been assembled, and the first element is in seven donors by its reads and was assembled in four.

**And to step 11.** The element that appears here has a relative when hidden, and the first is an orphan. Two events test nothing.

**What it does not show.** Where the element came from. Whether any of the other 102 donors holds it below what assembly sees. ~~Whether the two samples of 23 December 2014 were prepared together.~~ (Version 5.123: the cohort's metadata gives the order and the date of receipt of each sample, and the question is put to a test.) And the expectations held; four of the five were not bold.

#### Version 5.123: is the appearance an artefact of preparation? A criterion written before the metadata is read

Written on 2 December 2026. Version 5.122 said that whether the two samples of 23 December 2014 were prepared together could not be learned from here. **That was wrong about what is held in public.** The cohort's own metadata table, the one used for question Q-017, has for each metatranscriptome the number of the order it was processed under and the date the sample was received. Five of its columns are now kept as `analysis/obelisk-appearance/reads-delta/batch.tsv`.

**What was looked at before this was written:** the names of the columns and how full they are. The order is given for 815 of 835 metatranscriptome rows and takes nine values; the date of receipt is given for all and takes 331. The columns for a library set and for lanes are filled for 78 rows only, with one value, and cannot serve. No sample's values were read.

**What an order and a date can and cannot say.** An order holds about ninety samples, so two samples under one order may never have stood near each other. Two samples under different orders, or received on different dates, were not prepared together. The date of receipt is the finer of the two.

**The test, which needs reads.** If the element came into donor 4022's sample from donor 4016's dense one during preparation, the same route was open to the samples prepared beside them. So the other donors' samples received on the same date under the same order are named by `python analysis/obelisk_delta_count.py --batch`, at most twelve of them by a seeded draw, and the element's reads are counted in each by the rule and the seeds of version 5.119.

**The criterion, fixed now.** The appearance in donor 4022 is withdrawn as an artefact of preparation if two or more of those neighbours hold 20 fragments or more of the element. It stands as counted if none holds more than five. Anything between is reported as it is and decides nothing.

**What is expected.**

- **B1.** The two samples of 23 December 2014 share an order and a date of receipt.
- **B2.** So do the two samples of 12 November 2014, in which donor 4016 holds 563 fragments and donor 4022 none; if so, that pair is already one case of two samples received together with no carry-over.
- **B3.** Between two and twenty other donors' samples were received on that date under that order.
- **B4. None of the neighbours counted holds more than five fragments,** and the appearance stands.

**What it cannot show.** A splash from one sample into the one beside it and no further would leave every neighbour clean. The position of a sample on a plate is not in the table.

#### Version 5.124: the two samples were not processed under one order, and the test as designed has nothing to count

Read on 2 December 2026 after the criterion of version 5.123 was committed and pushed; the saved run is `analysis/obelisk-appearance/reads-delta/batch-results.txt`.

| Expectation | Result | |
| --- | --- | --- |
| B1. The two samples of 23 December 2014 share an order and a date of receipt | the same date; donor 4016's under order PDO-10519, donor 4022's under PDO-10520 | failed |
| B2. So do the two samples of 12 November 2014 | the same date, the same two orders | failed |
| B3. Between two and twenty other donors' samples were received on that date under that order | none | failed |
| B4. None of the neighbours counted holds more than five fragments | there is no neighbour to count | cannot be asked |

**What the table says.** The eight orders hold 71 to 95 samples each, and all five samples of a donor stand under one order: donor 4016's under one, donor 4022's under the next. The date of receipt is the date of collection for these ten samples, and no library set or lane is given. By the premise written before the table was read, two samples under different orders were not prepared together.

**And an artefact that touches a whole order is ruled out from inside it.** Donor 4022's five samples were processed under one order and hold 0, 0, 1,848, 6 and 0 fragments. Whatever put the element into the third did not put it into the first two or the last.

**A second design, made because the first has nothing to count, and before anything is fetched.** If samples were handled by the day they came in and not by their order, the neighbours are the other donors' samples received on 23 December 2014 under any order. The table names five, of donors 2025, 2041, 3015, 3023 and 4008; the last stands under donor 4016's order, received on the day of that donor's densest sample. They are to be counted by the same rule and seeds, and the criterion of version 5.123 is kept: withdrawn if two or more hold 20 fragments or more, standing if none holds more than five. **This design was chosen after the orders were seen,** and it is said here before the reads are.

- **B5. None of the five holds more than five fragments.**

**What it adds whichever way it comes out.** Five more donors counted for the element, of the 102 in whom it has not been looked for.

#### Version 5.125: the five other samples of that date hold none, and the appearance stands by the criterion fixed beforehand

Fetched and counted on 2 December 2026 after the second design of version 5.124 was committed and pushed; the saved run is `analysis/obelisk-appearance/reads-delta/results.txt`. Ten read files of the five runs, each with the archive's size and MD5.

| Expectation | Result | |
| --- | --- | --- |
| B5. None of the five other donors' samples received on 23 December 2014 holds more than five fragments | none holds one: 0 fragments in 2.5, 2.7, 10.4, 4.9 and 6.5 million reads, 26.8 million in all | held |

**By the criterion of version 5.123 the appearance stands as counted.** At the content of donor 4022's sample of that date, the smallest of the five would have held some 330 fragments. One of the five, of donor 4008, was processed under donor 4016's own order and received on the day of that donor's densest sample, with 2,951 fragments; it holds none in 2.7 million reads. So the dense sample left no trace in the one sample that shares both its order and its date.

**Added after the count was seen, and not predicted: is the stool sample the donor's own?** The cohort's table of organisms per metagenome, used for question Q-017, was asked how unlike the metagenome of donor 4022's sample of 23 December is to the donor's thirteen other metagenomes and to donor 4016's fourteen (`python analysis/obelisk_delta_count.py --identity`, saved as `identity-results.txt`). By Bray and Curtis's measure, where 0 is the same and 1 is nothing shared, it stands at a median of 0.26 from the donor's own other samples, which stand at 0.31 from one another, and at 0.67 from donor 4016's, 0.77 from that donor's sample of the same date. **The stool sample is donor 4022's, and no large share of it is donor 4016's.** That is said of the DNA of the sample; the RNA was a separate preparation.

**What is now ruled out, and what is not.** Ruled out, each by a count: an artefact touching the whole order (the donor's own four other samples), a carry-over to what came in on the same day (the five), a leak from the dense sample into its own order on its own day (donor 4008's sample), and a swap or gross mixing of the two stool samples (the organisms). Not ruled out: a contamination of that one RNA preparation alone, from a source and at a step the tables do not record. The second design was made after the first had failed, and five samples are five.

**What it adds.** Five more donors counted for the element, each in one sample, and none holds it. With the two it was assembled in, seven of the 104 donors have been looked at for it, and it is in two.

#### Decided in version 5.131.1, on the author's delegation: the whole cohort is not read

Version 5.128.1 put a choice with its costs: to stop here, to count the second element in one sample each of thirty more donors (about 25 GB and two hours), or to read all 762 metatranscriptomes (about 500 GB and a day and a half at the speed of 2 December 2026). **It is taken as the first, on the author's delegation of 1 December 2026, and it can be reversed by the author's word.**

The ground. The cohort holds two clusters of the class by assembly; versions 5.115 and 5.118 put the 300 appearances the test of step 11 needs some two orders of magnitude beyond it; so no count of this cohort can change what Section 18 says of that step. The thirty donors would bound how many carry the second element and give no rate. The whole cohort would give each element's rate a denominator, at the cost of the author's connection for a day and a half, and an earlier fetch was stopped on the author's word.

What it leaves undone, said plainly: the second element has been looked for in seven donors of 104, and its one appearance has no rate.

### Q-002 · How much of the catalogue has never been tested by sequence?

**Status:** answered · **Needs:** data · **Threads:** T-13

#### What would close it

A count by kingdom and year of description, which the dark-taxa literature already provides.

#### Where it stands

Not a new question. This is the dark-taxa subfield's own question and the paper cites it rather than proposing it. The residual is narrow: the rate at which placements are reopened.

#### Discussion

Section 21.1. Join public taxonomy to the sequence archives and report the unsequenced fraction by kingdom and by year of description. **Verdict: not a new question.** This is the dark-taxa literature, which has its own definitions, its own thresholds and twenty years of work behind it. The paper should cite it rather than propose it. What remains worth doing is narrow: the most quoted global figure has unclear provenance, and no version of the count has been computed for the groups where an unplaced lineage could still sit.

#### Steps

- [x] Literature located (v2.3)
- [x] Novelty claim withdrawn (v2.3)
- [x] Reopening rate of placements per year, which nobody appears to report: **for viruses, 1.27 percent of species a release** changed placement above the genus between 2015 and 2025, from 0 to 2.53 percent a release (version 5.29, Q-037, `analysis/ictv-revisions/results.txt`)
- [ ] The same for prokaryotes and for eukaryotes, under their own codes

#### Caveat

The most quoted global figure, about 15 percent, traces to one marker at one historical database state and must not be extended to all data types or to the present.

### Q-003 · How many predicted protein folds have no sequence-detectable relative?

**Status:** answered · **Needs:** data · **Threads:** T-06, T-13

#### What would close it

The published clustering applied to this register's own records, with database version and date per record.

#### Where it stands

Substantially answered elsewhere: 1,080,862 of 2,597,930 clusters unannotated, or 41.60 percent, against 4.01 percent counted over all entries. Withdrawn as a proposal; the figures become a control.

#### Discussion

Supplement E.2 requires both a sequence and a structural search for any orphan claim, and no record in the register carries the structural result. The public fold archives now hold hundreds of millions of predicted structures and structure-level search tools are routine. The measurement is a clustering job: report clusters with no sequence-detectable relative, and the size distribution of those clusters. The controls are in the paper already, because the Asgard case shows homology surviving below the sequence floor and Pandoravirus shows orphans arising inside existing genomes. **Verdict: substantially answered, and the paper had not read it.** The clustering of the predicted-structure archive has been published; in its current release **41.60 percent of clusters** carry no structural or domain-family annotation, up from 30.90 percent in the release this paper first cited, while dark representatives account for **4.01 percent of all entries**. The two figures are different denominators of the same thing and the paper now says which it means. A companion literature reports a comparable functionally dark fraction and the finding that proteins with fewer homologs are the hardest to annotate. Two consequences. The measurement this paper asked for exists, so the question is withdrawn as a proposal and the figures become a control for the signature OR in Supplement D. And the shape of the answer cuts against the register: structural darkness is concentrated in small clusters of low abundance, which is what divergence beyond recognition predicts, not what a separate genealogy at appreciable abundance would predict. What is still undone is applying the published clustering to the paper's own sixteen records, which is a day's work and which Supplement E.2 has required since version 1.8.

#### Steps

- [x] Published clustering located; figures updated to the current release (v2.6)
- [x] Register audited against published searches (v2.6)
- [ ] Applicable searches run and dated for the records where a protein criterion applies

#### Caveat

Structural darkness is concentrated in small clusters of short representatives, which is what divergence beyond recognition predicts and not what a separate genealogy at appreciable abundance predicts.

### Q-004 · Does protein-state heredity occur outside cells?

**Status:** open · **Needs:** laboratory · **Threads:** T-03

#### What would close it

A seeded-amplification screen on environmental samples with serial transfer, against a floor established per matrix.

#### Where it stands

The assay is established for one known agent; the novelty is its use as a discovery screen for unknown self-templating states. This remains the paper's strongest unexplored line.

#### Discussion

W5 has stood untested since version 1.5 for want of a method, and the paper did not look for one. Amyloid-seeding assays detect a self-templating protein conformation by its ability to convert added substrate, and they are sensitive enough for clinical use on dilute material. Pointed at pore water, biofilm and lysate, with serial transfer to distinguish propagation from one-off conversion, they would turn the only clue in this paper about a second carrier from an argument into a measurement. The obvious confounder is that the substrate is supplied, which makes any hit S1 at best; the result would still be the first evidence that the carrier works in the wild. **Verdict: narrowed, with an obstacle the paper had not known about.** Seeded-amplification assays have been applied to soil and water for years, in wildlife disease surveillance for one known agent, so the environmental application is established and the novelty is only in using them as a discovery screen for unknown self-templating states. The obstacle is specific and quantified: soil matrices inhibit these assays, performance depends on clay and silt content, and the detection threshold has to be recalibrated by soil texture. A screen of this kind would therefore need its floor established per matrix before a negative result meant anything, which is the same requirement as in Section 22.3 and is the reason this question is cheaper in water and pore fluid than in sediment.

#### Steps

- [x] Method confirmed mature and already applied to soil and water (v2.3)
- [ ] Floor established per matrix
- [ ] Screen run with serial transfer

#### Caveat

Soil matrices inhibit these assays and performance depends on clay and silt content, so the threshold must be recalibrated per texture. Cheaper in water and pore fluid than in sediment.

### Q-005 · How many particles are active but yield no reads?

**Status:** open · **Needs:** laboratory · **Threads:** T-06

#### What would close it

A count of labelled particles against particles yielding assignable sequence, from data already collected.

#### Where it stands

The method is mature: activity labelling with sorting and sequencing raised the estimate of the translationally active soil fraction to 25 to 70 percent against earlier figures of 0.1 to 2 percent.

#### Discussion

Step 8 has named no method since version 1.5. Activity labelling followed by sorting, in any of its established forms, counts particles that take up label and compares that count with the number that yield sequence. The difference is the blind spot of Line 6, measured rather than argued. **Verdict: the method exists and the paper's complaint was wrong.** Version 1.5 said step 8 named no method, and versions through 2.2 repeated it. Activity labelling followed by sorting and sequencing is established: in soil it raised the estimate of the translationally active fraction to 25 to 70 percent of cells against earlier figures of 0.1 to 2 percent, the active fraction proved to be a taxonomic subset of the whole, and the approach has now been extended to the virosphere. The paper's point survives in one form only: these studies compare activity with read *abundance* within known taxa, and none reports the quantity Line 6 needs, which is the count of labelled particles yielding no assignable reads at all. That is a re-analysis of data already collected, not a new experiment.

#### Steps

- [x] Method located; the paper's standing complaint that none existed withdrawn (v2.3)
- [ ] Re-analysis for labelled particles yielding no assignable reads
- [ ] The same count on a label that does not presuppose translation, the uptake of an isotope into mass, wherever such data were collected with sorting and sequencing (added in version 5.23; the caveat below says why)

#### Caveat

Published studies compare activity with read abundance within known taxa. The quantity this line needs is the count that yields no assignable reads at all.

**Added in version 5.23.** The figure this question quotes is for the *translationally* active fraction. A label that reads the making of protein marks only what translates, and what translates has a ribosome. So the count as posed measures established cells that sequencing misses, which is Line 6's claim about our instruments, and it cannot show a system without the common machinery, which is what the author's claims about slow or unfinished reproduction need. That takes the second step above, and it is why the slowness test proposed in Q-036 does not rest on this count.

#### Added in version 5.48: which routine steps would destroy a fragile object

The outside conversation of 1 December 2026 (`sources/audit/outside-chat-2026-12-01-prereproductive.md`) asked whether the methods themselves could be what keeps a pre-reproductive system out of view: filtering, pumping, net collection, fixation, sequencing that needs DNA, culture that needs growth. It cited a study of 2022 showing that pumps, filters and nets destroy delicate aggregates; **that study was searched for and not found**, and the claim stands as the conversation's and not as a result. The concern is the response function of the detection methods, which Line 6 and step 8 of the programme already name; what is missing is the part of it that is documented for the objects this question concerns.

- [ ] A literature audit of which routine steps of marine sampling and analysis are documented to fragment or lose delicate aggregates, with the studies, the queries and the reading level of each, as the input to step 8's blind-spot calibration

### Q-006 · Would a polymer of the other handedness be detectable at all, and at what abundance?

**Status:** open · **Needs:** laboratory · **Threads:** T-06

#### What would close it

A spike-in of a defined mirror-image polymer into a real sample, recording the pipeline stage at which it disappears.

#### Where it stands

Open as a measurement, closed as an idea. Cite the proposal and drop any implication of novelty.

#### Discussion

Clue 6.1 asserts that sequencing is blind to it. The assertion has never been tested against a real sample, and the test is a spike-in: add a defined mirror-image polymer to an environmental sample and record the stage of a standard pipeline at which it disappears. Chiral separation and mass spectrometry of the environmental polymer fraction is the complementary approach, and it presupposes no homology at all. **Verdict: duplicates a published proposal.** The spike-in test appears to be unreported, but the chiral-detection half of this question was proposed in 2026 as a circularly polarised luminescence measurement on wild samples such as soil and water, and the earlier shadow-biosphere literature had already proposed enrichment in media that ordinary life cannot use. Both remain untested, so the question is open as a measurement and closed as an idea. The paper must cite them and drop the implication that nobody had thought of it.

#### Steps

- [x] Primary reference for the chiral-detection proposal identified (v2.6)
- [ ] Spike-in through a standard pipeline
- [ ] Chiral measurement on an environmental polymer fraction (this is the measurement the handedness row of Q-040 needs: of seven features shared by all known life, one handedness is one of the four placed as contingent in version 5.149, and nothing held would show the other hand)
- [ ] The same added polymer followed in time in natural water, beside an ordinary polymer of the same length: whether what is not of the common chemistry is eaten at all. The reading of Q-033 by removal assumes that it is, and nothing held here has measured it (added in version 5.23 from the assessment of 1 December 2026, `sources/audit/assessment-2026-12-01-seven-claims.md`)

#### Caveat

The chiral half of this question duplicates a published proposal, which reports no detection and no validated field threshold. The spike-in half appears unreported.

### Q-007 · Is there any detector that does not assume the answer?

**Status:** open · **Needs:** laboratory, data · **Threads:** T-06, T-13

#### What would close it

A detector keyed on a physical property rather than on similarity, with its recall for known entities measured.

#### Where it stands

Answered as a statistic and standing as a warning. Annotation rates run from about 2 to 16 percent depending on method and definition.

#### Discussion

Supplement E.4 says every standard method presupposes homology. Two classes of detector do not: those keyed on physical properties, such as circularity, strand co-occurrence or duplex intermediates, which is how the obelisks and the hot-spring elements were found; and untargeted chemistry, where the unknown features of an untargeted metabolomics run are a catalogue of molecules nobody has assigned. *Question:* what fraction of the recurring unknown features in public metabolomics archives has a mass and isotope pattern consistent with a polymer, and has anyone looked? **Verdict: answered as a statistic, and it is a warning rather than a reservoir.** The unidentified fraction is large and well documented: annotation rates are reported between about 2 and 16 percent depending on method and definition, and the field calls the remainder the dark metabolome. The warning is the part this paper needs. A 2025 re-analysis of one data set raised annotation from 9 percent to over 50 percent by identifying dark signals as reaction artefacts formed during the measurement itself, and separately a substantial share of features are fragments produced in the instrument rather than molecules in the sample. An unassigned signal is therefore not a candidate for anything until the measurement's own chemistry is excluded. This is the nanobacteria lesson of Supplement E.5 arriving in a second discipline, and version 2.3 records it against the paper: the unassigned fraction of any archive is a reservoir of artefacts first and of unknown molecules second.

#### Steps

- [x] Two classes identified: physical-property detectors and untargeted chemistry (v2.3)
- [ ] Recurring unassigned features in untargeted archives screened for polymer-consistent mass and isotope pattern

#### Caveat

**The unassigned fraction of any archive is a reservoir of artefacts before it is a reservoir of unknowns.** One re-analysis raised annotation of a data set from 9 percent to over 50 percent by assigning dark signals to reactions occurring during the measurement itself. This is the nanobacteria lesson in a second discipline.

### Q-008 · Has the rate ever been zero?

**Status:** open · **Needs:** data · **Threads:** T-05

#### What would close it

An upper bound on *r* per epoch, and whether any proposed sterilisation interval leaves a detectable signature.

#### Where it stands

A borrowed frame, not a novelty, for the deep past. Untouched for the present.

#### Discussion

Section 1.1. A gap requires a mechanism, and two are available in the literature: a setting that disappears, and a biosphere that consumes the products. Neither has been evaluated for any epoch. The question is worth asking because an intermittent rate is the weakest form of the paper's claim and the only one compatible with every observation, including the absence of candidates now. **Verdict: a live debate in another field for the deep past, and unasked for the present.** The question whether life arose and was extinguished more than once has a substantial literature on Hadean impacts, and it is unresolved in a specific way: modelling gives impactor sizes large enough that complete sterilisation may have been rare or absent, one analysis finds no plausible situation in which the habitable zone was fully sterilised, and the existence and intensity of a late bombardment are themselves disputed. So the intermittent reading of Section 1.1 is not new for the Archean, and the paper should present it as a borrowed frame rather than a novelty. What that literature does not treat is the only part this paper needs: whether the rate is bounded away from zero *now*, in a setting where the limiting factor is not sterilisation but an occupied biosphere.

#### Steps

- [x] Established as a live debate in the Hadean-impact literature (v2.3)
- [ ] Bounds per epoch for the occupied Earth
- [ ] The present-day form, where the limiting factor is an occupied biosphere rather than sterilisation

#### Caveat

One analysis finds no plausible situation in which the early Earth's habitable zone was fully sterilised, and subsurface habitability is modelled as growing continuously. This removes the cleanest mechanism for a gap.

### Q-009 · Does the biosphere raise or lower the rate, and can the two effects be separated?

**Status:** open · **Needs:** data · **Threads:** T-05, T-11

#### What would close it

A curve of origination and establishment against biological density, measured with one detector across a graded series of settings.

#### Where it stands

Open, with both factors partly measured and the product unmeasured. The loss side has a gradient: ribosomal RNA half-lives of 5.72, 18.71 and 30.70 hours in natural, diluted and artificial water.

#### Discussion

Section 8.3 argues both ways and does not resolve it: the biosphere supplies nucleotides, polymerases and compartments, and it also eats. The experiment of Section 20 confounds them. A graded series of settings, from sterile brine through hot sediment to biofilm, with the same detector throughout, would separate supply from predation, and the shape of the curve is the answer. **Verdict: open, with both factors now partly measured and the product still unmeasured (Supplement I).** Supply and loss have primary values in the literature, listed in Section 25.2, including one measured gradient of RNA loss against microbial density — half-lives of 5.72, 18.71 and 30.70 hours across natural, diluted and artificial water. What no study reports is a rate of origination *and establishment* against biological density, even through a calibrated proxy for the same event. Darwin's remark is the only statement about consumption of material formed now and it is qualitative; one planetary-scale model carries a building-block availability term and estimates nothing contemporary. The audit also shows the question is harder than posed: the two factors are not separable from their product, and the multiplicative form cannot represent a route that exists only because the biosphere does (Section 25.2).

#### Steps

- [x] Supply and loss values located in the primary literature (v2.6)
- [x] One measured gradient of loss against microbial density found (v2.6)
- [ ] The supply side on the same gradient
- [ ] The product measured against density
- [ ] The comparison of whole water against filtrate specified so that it separates being eaten from a changed chemistry: taking the cells out also takes out what they supply, so the two differ in more than who eats. At the least a third arm with the cells returned inactivated, and the supply side measured in every arm (added in version 5.23 from the assessment of 1 December 2026, `sources/audit/assessment-2026-12-01-seven-claims.md`)

#### Caveat

**The two factors are not separable from their product**: every supply value has a loss value consistent with the same measurement. And if the rate in a lifeless setting is identically zero, no finite supply term describes a route that exists only because the biosphere does — which is the paper's own central claim. The multiplicative form cannot represent it.

### Q-010 · Can a precursor and its product be captured in one series of observations outside a flask?

**Status:** open · **Needs:** field, laboratory · **Threads:** T-03, T-11

#### What would close it

An appearance in a dated series whose precursor is identified in the same material and shown not to have replicated.

#### Where it stands

Open. Archived series are the only place it could be met retrospectively.

#### Discussion

This is part 2 of the test in Section 4.3, and it is the only part no natural record meets. Archived sample series are the only place it could be met retrospectively, which makes Q1 and Q10 the same work done twice over, once for rates and once for lineage.

#### Steps

- [x] Established as part 2 of the three-part test, met by no natural record (v2.1)
- [ ] Archived series searched for the pairing

#### Caveat

This is the same work as Q-001 done twice over, once for rates and once for lineage. It is the only part of the three-part test that no natural record meets.

### Q-011 · For short replicators, is the number of origins recoverable from sequence at all?

**Status:** closed · **Needs:** data · **Threads:** T-11, T-12

#### What would close it

Settled by the audit of version 2.6; see D-0008.

#### Where it stands

**Answered, and it split in two.** The number of roots represented by sampled RNA is recoverable in principle, because the two models differ at every finite branch length, but no test has uniformly high power. The total historical number is formally non-identifiable whatever the data. And origin is establishable retrospectively, so the earlier claim that the question is decidable only prospectively was wrong.

#### Discussion

**Answered, and the answer splits in two (Supplement I).** The number of roots represented by sampled RNA is recoverable in principle — the two models differ at any finite branch length — but no test has uniformly high power, because the detectable difference decays exponentially with branch length. The **total historical number of origins is non-identifiable** in this observation scheme whatever the data quality, because origins without sampled descendants change nothing in the observed distribution. Earlier versions of this paper conflated the two and asserted the stronger claim for both, and also asserted that the question is decidable only prospectively, which is false: origin can be established retrospectively when a product traces to identified precursors that did not replicate, which is exactly how the three laboratory records of Section 4.3 were made. What survives, and matters, is that **counting entities, clusters or first detections estimates nothing about the number of origins.**

#### Steps

- [x] Identifiability of the two models established (v2.6)
- [x] Non-identifiability of the historical total established (v2.6)
- [x] Earlier formulation withdrawn (v2.6)

#### Caveat

The ban on counting survives and is permanent: no count of records, clusters or first detections estimates the number of origins, whatever the sampling effort.

### Q-012 · How precise is the primary literature about what it claims?

**Status:** closed · **Needs:** data · **Threads:** T-14

#### What would close it

Thirty primary papers coded on three dimensions.

#### Where it stands

**Answered against the paper.** Fifteen of thirty separate material from capacity, and the earliest paper in the dispute gave a numerical contamination control. Imprecision does not explain a half-century dispute.

#### Discussion

**Answered, and against the paper (Supplement I).** Thirty papers coded: fifteen separate material from capacity, seventeen claim novelty in the third sense and **none in the fourth**, and the earliest paper in the dispute both considered contamination and reported a numerical control. The strong form of Line 14 — that imprecision explains a half-century dispute — is withdrawn in Section 26.4. The line keeps its narrow form, which is that terms carry assumptions worth naming.

#### Steps

- [x] Thirty papers coded (v2.6)
- [x] Strong form of Line 14 withdrawn (v2.6)

#### Caveat

Across the thirty, **none** claims origination from matter that was never alive, and seventeen claim a propagation unit formed from pre-existing material. That is the clearest available statement of where the boldest strength stands, and it comes from the literature rather than from us.

### Q-013 · Are species boundaries in the simplest organisms set by data or by a threshold?

**Status:** open · **Needs:** data · **Threads:** T-13

#### What would close it

A threshold sweep: recompute the cluster counts this paper relies on at several identity cutoffs, and report which conclusions survive. Separately, whether a discontinuity exists in the pairwise identity distribution at all.

#### Where it stands

**A first pass is designed in version 5.132, in the section of that version below, on records held since version 5.110.** As this section was first written: Proposed in conversation, not yet written into the manuscript. The 90 percent threshold the paper leans on comes from the taxonomy of viroids and was never calibrated for detecting ancestry.

#### Steps

- [x] Threshold sweep over the viroid-like cluster set (version 5.133: over the named viroids of one database; 25 groups at 0.85, 39 at 0.90, 79 at 0.95, and no stretch on which the count holds still)
- [ ] The same sweep over the viroid-like RNAs of `lee2023`, which the paper's own counts of clusters come from and whose sequences are not held here
- [x] Gap-or-continuum test for selected groups (version 5.133: 22 of 50 names have a gap; the pairs of two names thin out steadily across 0.90)
- [ ] Cryptic-pair screen against the claims that a form recurs (touched in version 5.133: four of 50 names hold two records less alike than 0.80; the screen against the clues that a form recurs is not made)

#### Caveat

This cuts both ways and must be reported as such. Morphology under-splits, which strengthens the detectability line but **undermines this paper's own clues that the same forms recur**. Thresholds over-split, which undermines the cluster scatter. Neither direction favours the hypothesis.

#### Unblocks

Closing this question opens: Q-001.

#### Version 5.132: a sweep and a test for a gap, designed before the program is run on the records

Written on 2 December 2026. This question has stood proposed since version 3.0 with no pass of its own, and it blocks Q-001. The records it needs have been in the repository since version 5.110: the 16,427 viroid sequences of the calibration of Q-049, each with the name of organism the database gives it. Version 5.111 already found one thing that bears on it: the database holds one species under two names.

**What is computed** (`analysis/species_thresholds.py`, whose header states it). A sample of at most thirty records of each name. For every pair, an estimate of how alike the two sequences are, from the words of ten letters they share, each sequence read as a circle and on both strands. The sweep: at thresholds from 0.70 to 0.99 the sample is joined into groups by single links and the groups are counted, with how many names are split over groups and how many groups hold two names. The gap: for each name with five records or more, the least likeness between two of its own records, set against the greatest likeness of any of them to a record of another name.

**What the estimate is.** It is not an alignment. On constructed sequences changed at 3, 10 and 20 letters in a hundred it returned 0.968, 0.899 and 0.798; under about 0.65 it cannot tell one value from another.

**What would count as each answer,** fixed now. *Set by the data:* a step of the sweep between 0.75 and 0.97 over which the number of groups changes by a tenth or less, and most names with a gap. *Set by the threshold:* no such step, and most names without a gap.

**What is expected.**

- **T1.** No step of the sweep between 0.75 and 0.97 leaves the number of groups within a tenth: the count keeps moving with the threshold.
- **T2.** At 0.90, which is the threshold the taxonomy of viroids uses and this paper leans on, at least a fifth of the names with five records or more have a record that is as like a record of another name. The threshold would join them.
- **T3.** Fewer than half of those names have a gap.
- **T4.** More than a tenth of them hold two of their own records under 0.90. The threshold would split them.

**What it cannot show.** The names are the database's, which is the thing in question, and the double names found in version 5.111 will count against a gap whatever the biology. Single links join groups through one intermediate record. The sample is thirty of a name. And the question's third step, a screen for pairs of one form and unlike sequence, is touched only by the count of names with two records under 0.80.

#### Version 5.133: the result. No threshold at which the count of groups holds still, and fewer than half of the names stand apart

Run on 2 December 2026 after the design and the expectations of version 5.132 were committed and pushed; the saved run is `analysis/species-thresholds-results.txt`. A sample of 1,182 records of 87 names, 697,971 pairs.

| Expectation | Result | |
| --- | --- | --- |
| T1. No step of the sweep between 0.75 and 0.97 leaves the number of groups within a tenth | none does | held |
| T2. At 0.90, at least a fifth of the names with five records or more have a record as like a record of another name | 32 of 50 | held |
| T3. Fewer than half of those names have a gap | 22 of 50 have one | held |
| T4. More than a tenth of them hold two of their own records under 0.90 | 15 of 50 | held |

| Threshold | 0.70 | 0.75 | 0.80 | 0.85 | 0.88 | 0.90 | 0.92 | 0.95 | 0.97 | 0.99 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Groups by single links | 5 | 7 | 14 | 25 | 34 | 39 | 47 | 79 | 148 | 400 |
| Names split over groups | 0 | 0 | 3 | 3 | 3 | 4 | 7 | 16 | 30 | 48 |
| Groups holding two names or more | 3 | 3 | 8 | 11 | 14 | 14 | 15 | 20 | 20 | 26 |

**By what was fixed beforehand the answer is: by the threshold.** The number of groups among these records is 25 at 0.85, 39 at 0.90 and 79 at 0.95, and there is no stretch of the sweep on which it holds still. The pairs of records of two different names thin out steadily from 0.80 to 0.99, about 2,300 pairs in each of the bands on either side of 0.90, with no drop at the taxonomy's threshold. Of the 50 names with five records or more, 28 have no gap: some record of theirs is as like a record of another name as two of their own are like each other.

**It cuts both ways, as the caveat of this question said it would.** At 0.90 the threshold would join 32 of the 50 names to another, and split 15. A count of groups made at one threshold is a number about the threshold as much as about the records, in either direction.

**A name can hold unlike things.** Four of the 50 names hold two records less alike than 0.80: under one name two records share no word of ten letters, and under two others the least likeness is 0.56 and 0.57. And 524 pairs of records of *different* names are alike at 0.99 or more, which is the double naming found in version 5.111 seen from the other side.

**What it does not show.** That the same holds of the set the paper's own counts of clusters come from, the viroid-like RNAs of `lee2023`, whose sequences are not held here; the sweep was made on the named viroids of one database. The likeness is an estimate from shared words and not an alignment. Single links join through one intermediate record, which raises the count of names joined. And the names are the database's, so that a gap missing between two names for one species is a finding about the names.

### Q-014 · Could origination happen deep in the crust, with slow transport explaining the geography?

**Status:** proposed · **Needs:** data · **Threads:** T-05, T-07

#### What would close it

A depth gradient in unplaceable sequence, and a biogeography that follows flow paths rather than chance.

#### Where it stands

Proposed in conversation. Its distinguishing feature is that it supplies a clock: transit time bounds the age of a lineage independently of molecular clocks. It also competes with the designed experiment of Section 20, which looks in biosphere debris rather than in the deep crust, and that fork should be stated rather than hidden.

#### Steps

- [ ] Depth gradient tested on existing drilling data
- [ ] Flow-path biogeography tested: the same lineage in sites sharing a path, absent from sites that do not share one
- [ ] Isolation age against divergence from surface relatives

#### Caveat

**Continental deep fracture water cannot be the venue**: water isolated for hundreds of millions of years transports nothing, so that part of the deep biosphere is compartmentalised rather than a conveyor. Oceanic crust with ridge-flank circulation is the candidate. The paper's clue about a bacterium identical across three continents is continental and therefore does **not** support this mechanism.

### Q-015 · Does the number of distinct architectures saturate while sequence families keep growing?

**Status:** closed · **Needs:** data · **Threads:** T-12

#### What would close it

Accumulation curves for architecture against sequence family, over increasing metatranscriptome sampling.

#### Where it stands

**Closed against the proposal in version 3.4, by the audit that raised it.** The prediction was that frequent beginnings in a small set of attractors make the number of architectures saturate while sequence families keep growing, and that a single old origin makes both grow together. It does not discriminate: **structural conservation under sequence divergence produces the same curve.** One origin whose descendants keep a fold while their sequences diverge beyond recognition saturates architectures and multiplies families exactly as the recurrence reading predicts.

The claim written here in version 3.2 — that this was the only test in the register evading the sequence horizon — is withdrawn. What survives is a description of diversity and nothing genealogical, which is the same verdict D-0008 reaches generally.

#### Steps

- [x] Architecture classes defined independently of sequence — the premise, and it is where the prediction fails
- [x] Accumulation curves plotted for both — withdrawn: the two hypotheses predict the same curve
- [x] The positive pattern of a laboratory-born replicator applied to catalogued entities — moved to Q-023, where it is about a signature rather than a count
- [x] The environment-signature prediction tested on obelisks from three habitats — moved to Q-024, which is prospective and cannot be mimicked by influx

#### Caveat

Convergence is demonstrated only at the scale of tens of nucleotides. An obelisk is about a thousand, thirty times above the demonstrated range, so the claim that whole architectures recur needs a threshold nobody has measured.

### Q-016 · What distinguishes an RNA that yields a single product from one that sustains successive generations?

**Status:** open · **Needs:** laboratory, data · **Threads:** T-03, T-11

#### What would close it

A demonstration, for one specified RNA in one specified setting, that products of a first copying become productive templates for a second — distinguished from a continued supply of transcripts from DNA. A negative result that names the stage at which the cycle stops is equally decisive.

#### Where it stands

**The central mechanistic question, and the one this paper would now put first.** Two results point at the host apparatus rather than at the RNA: a bacterial polymerase extends RNA on an RNA template, reportedly without visible inhibition by promoter-bearing DNA; and a plant polymerase is reported to reorganise while copying a viroid, with a host factor mediating the RNA contact, the structural part resting on prediction supported by experiment. Neither shows a sustained cycle. A single extension, the synthesis of a complementary strand, and an inherited lineage are three different achievements.

#### Steps

- [ ] The stage at which the cycle stops identified for one RNA: template recognition, completion, separation of products, end processing, or re-use
- [ ] Products shown to act as templates, with continued transcription from DNA excluded
- [ ] The result placed against W24, which it tests directly
- [x] What the full text of `rnatemplated2025` says of where the cycle stops, taken into the record (version 5.25; the section of that version below)
- [ ] The count of reads carrying the mark of an extension in cis repeated on the public data the authors used, PRJNA640168, with a control for extensions made while the library is prepared, and on any public data from cells lacking the Gre factors (both runs counted, in versions 5.49 and 5.53, with the 5' control; a control that covers the 3' end, and data lacking the Gre factors, remain)

#### Added in version 5.25: the first numbers on where the cycle stops

`rnatemplated2025` is held in full. Its section on extension beside a DNA template, its Discussion and the paragraph of its Methods on living cells were read for this question on 1 December 2026. Three things in them bear on the first step above, and none had been taken into the records.

**In a test tube, with DNA present, extension is the common outcome.** In an ordinary DNA-templated reaction with the polymerase of E. coli, "88% of reads beginning with the predicted sequence of the full-length transcript also contained" an extension at the 3' end, thirteen to fifteen nucleotides long and complementary to the transcript itself. One transcript, one set of conditions.

**In a living cell it is rare.** The authors counted, in published sequencing of wild-type E. coli (PRJNA640168), reads that carry the mark of an extension in cis: at least six nucleotides past the end of the genomic match whose reverse complement is found inside the match. They were about 1 in 100,000 of reads, in total RNA and in data on 3' ends alike. The authors call this a preliminary analysis, and the paragraph names no control for extensions made while the library was prepared, so the figure is an upper bound on the mark and not a measured rate of the event.

**The authors' reading, and their candidate.** Together with the absence of such extensions from the literature on 3' ends in cells, they write that the extension "may be suppressed inside cells", by the difference in conditions or by a factor, and they name the Gre factors. `altmann1994`, read here as an abstract, had already shown "GreA/GreB-dependent cleavage of the RNA" in a complex of the same polymerase with RNA and no DNA.

**What follows for this question.** The stage at which the cycle stops has a first candidate with numbers on either side of it: the first extension happens freely outside the cell and about five orders of magnitude less often inside, on these two figures, which were not measured to be compared. The authors say what the rest of the path would need, a rolling replication of an RNA hairpin, and that it "has not yet been described" for RNA in a cell or in a test tube. And they say plainly how far their result reaches: "such an extension event would only be the first step on the path to a replicable RNA agent".

**What it does not show.** Nothing here is a second round of copying. An extension of thirteen nucleotides on a transcript's own end is the first of the three achievements this question keeps apart, and the other two are not in the paper.

#### Caveat

An increase in the amount of an RNA has several possible causes, and the quantity alone does not separate them. This question replaces a general one — are such beginnings possible — with a specific one that a negative answer also settles: which step forbids them.

#### Prediction for the repeat count, written before any read was opened (1 December 2026)

**What was checked first, and what was not.** The run list of PRJNA640168 was read from the European Nucleotide Archive, as metadata only: one single-end run of 12.0 million reads of about 30 nucleotides (SRR12047715) and paired runs of 18 to 30 million reads of about 83 nucleotides. No read was opened.

**The count.** Reads of one end of one run are screened for the mark the authors define, as stated in the section of version 5.25: a stretch of at least six nucleotides past the end of the exact genomic match whose reverse complement lies inside the match. Reads whose tail has a reverse complement inside the read are the candidates, and each candidate is then placed on the genome of *E. coli* K-12 MG1655 (NC_000913.3) by exact search on both strands, the tail counting only if the genome does not continue as the tail does.

**The control that public data allow.** The same test applied to the *other* end of the read, the 5' end, where a polymerase cannot extend an RNA and a tail of this kind can only be made by library preparation, adapters, trimming or mapping. It controls for what does not depend on the polarity of the end. **It does not control for a step that is specific to the 3' end**, such as the ligation of the 3' adapter or a template switch in reverse transcription, and a comparison with libraries made by another method, or with a spike-in of a known RNA, is what would; neither is in these data.

**The prediction.**

1. The 3' mark will be found in between 1 in 1,000,000 and 1 in 10,000 of the reads of each run, that is, within a factor of ten of the authors' figure of about 1 in 100,000.
2. The 5' control will be found at **at least a third** of the frequency of the 3' mark. If so the 3' mark does not stand clear of what the library makes, and the authors' figure is an upper bound on the mark, as they say it may be, and not a rate.

**What each outcome would mean.** If the 3' mark exceeds the 5' control by more than a factor of three at the depth of these runs, an extension in cis in a living cell is distinguishable from artefact at that depth, and its rate has a first lower bound. If it does not, the number of reads per cell and the artefact together cannot be told from no extension, and the figure of version 5.25, about 1 in 100,000, stays what it was written as: an upper bound.

#### Result for the first run, version 5.49 (1 December 2026)

`python analysis/cis_extension_count.py DIR SRR12047715` was run on the single-end run of PRJNA640168 after the prediction of version 5.37 and the script of version 5.39 were committed. The output is kept in `analysis/cis-extension-count-results.txt`. **Of the two runs named, one is counted.** The paired run, `SRR12047167_1`, was downloaded and not counted: at the measured speed it takes about three hours.

| Prediction as written in version 5.37 | What the run gives | Held? |
| --- | --- | --- |
| 1. The 3' mark is found in between 1 in 1,000,000 and 1 in 10,000 of the reads of each run | 621 of 12,008,820 reads, 5.2 in 100,000; or 7.7 in 100,000 of the 8,103,811 usable reads (25 nt or more, no N). Within a factor of ten of the authors' 1 in 100,000 | Yes, for this run |
| 2. The 5' control is at least a third as frequent as the 3' mark | 273 reads, 3.4 in 100,000 usable, which is 44 percent of the 3' count | Yes |

**What the prediction said each outcome would mean.** If the 3' mark exceeded the 5' control by more than a factor of three, an extension in cis in a living cell would be distinguishable from artefact at this depth; if not, the authors' figure stays an upper bound on the mark. The ratio is **2.27**. By the bar written before the run, **the 3' mark does not stand clear of the control**, and the figure of version 5.25 stays what it was written as, an upper bound.

**Descriptive, added after scoring, and not part of the prediction.** The 3' end carries more of these tails than the 5' end, and not by chance: 621 against 273 is not consistent with equal rates (p of the order of 10^-32 by an exact binomial test), and 273 is also too many for a ratio of three (p about 10^-4 if the true ratio were 3). So there is a 3'-specific excess of about 350 reads in 8.1 million, 4.3 in a million, and the ratio is about 2.3 and not 1 and not 3. **What these data cannot tell is whether that excess is an extension in cis made in the cell or a step specific to the 3' end of the library**, which is the limit of the control written into the prediction; a library made by another method, or a spike-in of a known RNA, is what would. The count of the mark's candidates, 130,490 3' and 81,147 5', shows that the cheap condition on the read alone passes for about 1.6 percent of reads and is mostly chance, so everything rests on the placement on the genome and on the rule that the genome does not continue as the tail does.

**Limits of this count, fixed with the definition.** Reads of about 30 nucleotides, so a match of 18 to 24; an exact match, so a read with a sequencing error in it is not counted at either end; the first genomic occurrence only; a quarter of true extensions discarded by the rule that the first nucleotide of the tail must differ from the genome's. The authors' count was made with a different pipeline on total RNA and on data on 3' ends, and their figure is quoted from the paper as it was read in version 5.25.

#### Result for the second run, version 5.53 (1 December 2026)

`python analysis/cis_extension_count.py DIR SRR12047167_1` was run on the first mate of the paired run, reads of about 83 nucleotides, 18,443,211 of them (18,423,232 usable). The output is the last section of `analysis/cis-extension-count-results.txt`.

| Prediction as written in version 5.37 | What the run gives | Held? |
| --- | --- | --- |
| 1. The 3' mark is found in between 1 in 1,000,000 and 1 in 10,000 of the reads of each run | 286 reads, 1.55 in 100,000 usable. Within a factor of ten of the authors' 1 in 100,000 | Yes |
| 2. The 5' control is at least a third as frequent as the 3' mark | 695 reads, 3.77 in 100,000, which is **243 percent** of the 3' count | Yes |

**The ratio is 0.41, the other way round from the first run.** By the bar written before either run, a ratio above three, the 3' mark does not stand clear of the control in this run either, and the authors' figure stays an upper bound. The first run (single-end, reads of 30 nucleotides) gave 2.27, a 3' excess of about 350 reads in 8.1 million; this one gives a 5' excess, 695 against 286. **The 3'-specific excess of the first run is not a property of PRJNA640168 as a whole:** it was not reproduced in the second library, and where the second library differs from the first the 5' end carries more of these tails, which is what a library step at the 5' end could make and not what extension in a cell makes. Both runs are of one project, two library layouts, and the tails the screen counts are made at the ends of reads by steps that differ between layouts.

**What the two runs say together.** The mark the authors count is of the order of 1 to 8 in 100,000 reads at either end, its frequency at the end where a polymerase cannot extend an RNA is as high as at the end where it can, and the sign of the difference between the ends is reversed between the two layouts. **No excess at the 3' end that belongs to the molecule and not to the library has been shown by a public control, and the figure of version 5.25 stays an upper bound.** That is a bound and not a finding of absence: an extension at a rate far below 1 in 100,000 would be invisible against this background, and the control does not cover a step that is specific to the 3' end of a library.

**Limits, as for the first run.** Reads of 83 nucleotides give a longer head to match, so the two layouts are not counted at the same sensitivity; an exact match, the first genomic occurrence only, and the quarter of true extensions discarded by the rule that the first nucleotide of the tail differ from the genome's. One mate of one paired run: the second mate was not counted. The authors' pipeline is theirs and not this one.

### Q-017 · Is an RNA appearing, or is its host?

**Status:** open · **Needs:** data · **Threads:** T-03, T-06

#### What would close it

Paired dynamics of a candidate RNA and its potential host across the same samples, separating three situations: more hosts, more RNA per host, or a new association between them.

#### Where it stands

Not asked anywhere in this paper before version 3.2, and it bears directly on every appearance event Q-001 would record. If an RNA depends on a particular microorganism, a rise in its signal may be a rise in that organism. For the entities this paper points at, a host is demonstrated for one obelisk lineage only, so for the rest the absence of host information is itself part of the uncertainty and should be reported as such.

**After the first step (version 5.104).** For the one element this project has followed, the cohort's own tables of organisms were asked whether any organism comes and goes with it. None does, in a test that would have missed a host seen in eight tenths of the samples two times in three. Thirteen organisms arrive in the sample of the one appearance. The three situations are not told apart for that event, and the uncertainty is stated where the appearance is reported.

#### Steps

- [x] Candidate RNA and host abundance tracked together where paired data exist (version 5.104: for Obelisk-alpha, against every species of the cohort's metagenome tables, by presence; no host is known and none was found)
- [ ] The three situations distinguished for at least one event
- [x] For host-unknown candidates, the uncertainty stated rather than omitted (version 5.104, for the one element followed: here and in Section 4.2)

#### Caveat

Each of the three situations leads to a different next study, so collapsing them loses the direction of the work as well as the interpretation.

#### Dependency corrected in version 5.36

Until version 5.36 this question declared itself blocked by Q-001, while Q-001 declared itself blocked by this one. **That was a cycle, and it kept both, with Q-007 and Q-010 that wait on Q-001, out of the work order that `life blocked` prints.** One edge was wrong and it was this one. The first step here is to track a candidate RNA and its host together where paired data exist, and that needs the paired data and not the answer to Q-001; the edge in the other direction is the true one, because what Q-001 would record as an appearance cannot be read until this question has said whether the RNA or its host is the thing that rose. The declaration `blocked_by: [Q-001]` is removed, `blocks: [Q-001]` is added so that the two files say the same thing, and the validator now refuses a cycle in the graph of questions.

#### Version 5.103: the first step designed, with its rule and a prediction, before any abundance is read

Written on 2 December 2026. The one appearance that Q-001 has left, a first detection of Obelisk-alpha in donor 3034 on 4 August 2015, is exactly the event this question is about: if the element lives in a particular organism, the detection may be that organism arriving or blooming. No host of this element is known. The cohort publishes, for nearly every stool sample, a table of the organisms in its metagenome. That is the paired data the first step asks for.

**The inputs** (`analysis/obelisk-appearance/host/`, with sources and checksums): the cohort's table of organisms per metagenome, and six columns of its sample metadata. They have been fetched. What has been looked at is the names of the columns, the number of rows of each kind, and how many metatranscriptome runs have a metagenome of the same sample in the table: 742 of 762. **No abundance has been read.** The element's state in each run is what `analysis/obelisk_appearance.py` already holds: present by the survey's table, its variant file or the reads counted; absent where the reads were counted and none found; unknown otherwise, and then left out.

**What will be computed,** by `analysis/obelisk_cooccurrence.py`, which has been run on constructed cases and not on the data:

1. **Within the donors that carry the element:** for every species, in how many of a donor's samples its presence agrees with the element's, beyond what the species' own frequency in that donor gives. The largest such excess over all species is compared with what comes of shuffling the element's presence among the samples of each donor, taking the largest over species in every shuffle, so that looking at several hundred species is paid for.
2. **Between donors:** for every species, the share of carrier donors that hold it against the share of the thirty donors counted and found without the element. The largest difference is compared with what comes of shuffling which donors are the carriers.
3. **The one appearance:** in donor 3034, the species whose presence over its dated samples is the element's own pattern, and the species absent in every sample before the first detection and present in it; the first count beside what shuffling the dates gives.
4. **The power of the first:** a made-up organism is given the element's own presence, seen in all, in eight tenths or in half of the samples where the element is and in one in twenty where it is not, and is put among the real species. How often statistic 1 finds it is the chance that a host like that would have been found.

**The rule, fixed now.** A species is a *host candidate* if statistic 1 or statistic 2 reaches its value in fewer than 5 percent of shuffles. If none is, the result is *no host candidate at this power*, and the third step of this question applies: the uncertainty is stated, with the power beside it.

**What a host candidate would do to the appearance,** which is why this is worth asking. If the candidate is absent from the donor's samples before 4 August 2015 and present in that one, the appearance reads as the host arriving, and is less than ever a beginning. If the candidate is present before, the element appeared in an organism that was already there, which these tables cannot take further. These are the first and the last of the three situations this question separates; the second, more RNA per host, needs counts that a table of presence does not give.

**The prediction, written before any abundance is read.**

- **R1. No host candidate, by either statistic.** The element is one part in a hundred thousand to a million of a sample's RNA; an organism that hosts it may be rarer than this table lists, or absent from its database; and seven donors carry it.
- **R2.** In donor 3034 fewer than five species have the element's own pattern, and that count is reached in at least 5 percent of orderings of the dates.
- **R3.** At least five species are absent in every sample of donor 3034 before the first detection and present in it. If so, *something arrived with it* is true of several organisms at once and singles none out.
- **R4.** The power for an organism seen in eight tenths of the samples where the element is, is at least 0.8. **If it is below that, a result of no candidate says little, and that is the result.**

**What this cannot show, whichever way it comes out.** That the element has no host: a host below what the table lists is invisible to it. That a candidate is the host: an organism that goes with the element may share a diet, a drug or a season with it. And the samples of one donor are not exchangeable if the donor's community drifts, which makes the shuffle too kind to a species that drifts the same way as the element.

#### Version 5.104: the result. No organism goes with the element, at a power that says little, and one of the two tests was badly made

Run on 2 December 2026 after the design and the predictions of version 5.103 were committed; the saved run is `analysis/obelisk-cooccurrence-results.txt`. Seventy-two samples of 37 donors have the element's state known and a metagenome of the same sample; one counted run has none and is left out. Seven donors carry the element: in their 42 samples it is present in 32 and counted absent in 10. Of 572 species in the table, 277 are in at least one of the 72.

| Prediction | Result | |
| --- | --- | --- |
| R1. No host candidate, by either statistic | within the carriers, none: the best species does as well in 35 percent of shuffles. **Between donors the rule names one**, *Clostridiaceae bacterium JC118*, held by 6 of 7 carriers and 4 of 30 others, a difference reached in under 1 percent of shuffles | **failed, on the letter of the rule** |
| R2. Fewer than five species with the element's own pattern in donor 3034, a count that shuffling the dates reaches | none has it | held |
| R3. At least five species absent before the first detection and present in it | 13 of the 51 present then | held |
| R4. Power of at least 0.8 for an organism seen in eight tenths of the samples with the element | **0.32**; 0.92 if seen in all of them, 0.06 if in half | **failed** |

**The second test was badly made, and that is this repository's fault.** It gave each carrier the species of all its samples with the element, four or five samples on the mean, and each of the thirty other donors the species of one sample. A carrier therefore holds more species whatever it carries: 87 on the mean against 56. The shuffle of donors does not remove that, because the seven large sets are the seven carriers. It was seen only when the result came out. **With one sample for every donor the difference is not told from chance:** taking each carrier's deepest sample with the element, which is how the other donors' sample was chosen, the largest difference is reached in 11 percent of shuffles; taking one at random, it is below 5 percent in 17 draws of 100, with a median of 10 percent. That correction was made after the result was seen and is exploratory. The rule as written named a candidate; the rule was wrong.

**The organism the rule named does not go with the element inside a donor.** It is in 19 of the carriers' 32 samples with the element and in 5 of their 10 without it. In donor 2025 the element is present in all three samples and the organism in none. In donor 3034 it is absent on the first date and present on the other five, whether the element is there or not. It stays a thing seen: an organism commoner among the carriers, 5 of 7 against 4 of 30 with one sample each, on seven donors.

**Within the carriers nothing is found, and little would have been.** A made-up organism that went with the element and was seen in every sample where the element is would have been found 92 times in 100. Seen in eight tenths of them, 32 times. In half, 6. A table of organisms lists what its method detects, and a host at the abundance this element has may be under it. **So *no candidate* here is not *no host*.** The prediction asked for a power of 0.8 before the result could mean much, and it is not there.

**The one appearance.** In donor 3034 no species has the element's own pattern over the six dates. Thirteen of the 51 species present on 4 August 2015 were absent on both earlier dates. *Something arrived with it* is true of thirteen organisms at once and singles none out, as R3 expected.

**What this does to the question.** Of the three situations it separates, more hosts, more RNA per host, or a new association, none is told from the others for this event. The first is not excluded: thirteen organisms arrived in the sample of the first detection, and the element's host, if it has one, is not known to be absent from them. The third step of this question is therefore the result: for this element the host is unknown, the cohort's own tables do not find one, and the one appearance of Q-001 may be an organism arriving. That is said where the appearance stands, in Section 4.2.

**What it does not show.** That the element has no host. That the organisms of the metagenome are those of the metatranscriptome's portion of the sample. And nothing about the other elements of the cohort, which were not asked.

### Q-018 · Which appearance events survive a change in the definition of a lineage?

**Status:** proposed · **Needs:** data · **Threads:** T-11, T-13

#### What would close it

The same series analysed under several defensible clustering rules, reporting which appearance and loss events persist under all of them.

#### Where it stands

Raised in version 3.2 as the sharper, event-level form of Q-013. Sequences counted as one lineage at one identity threshold are separate lineages at another, and a change in the length of the assembled region can move the assignment too. If an apparent birth disappears under a small change in the grouping rule, that is information about the stability of the unit of measurement rather than about biology.

#### Steps

- [ ] Several defensible lineage definitions specified in advance
- [ ] Appearance and loss events recomputed under each
- [ ] Only the events stable under all of them carried forward

#### Caveat

This may matter more than increasing the number of samples analysed, and it is cheaper. It is listed as proposed because it has had no literature pass.

#### Unblocks

Closing this question opens: Q-001.

### Q-019 · Can the pipeline discover the object, or only recover it when given its sequence?

**Status:** open · **Needs:** data · **Threads:** T-06, T-13

#### What would close it

Two separate tests on the same material: recovery of a known target given its reference, and detection of the same object as an unknown candidate with its sequence and family hidden until the result is scored.

#### Where it stands

A method can recover an RNA reliably when handed its exact reference and still fail to flag the same object as a novel candidate. The two abilities are routinely reported as one. This question also carries the stage-by-stage loss record: for each candidate, where it is lost — library preparation, reads, assembly, filtering, interpretation, or comparison across time. A general statement that methods carry biases is far less useful than naming the stage.

#### Steps

- [ ] Recovery test with the reference supplied
- [ ] Discovery test with the reference withheld until scoring
- [ ] A per-stage loss record kept for every candidate

#### Caveat

High diagnostic sensitivity is not the same as the ability to discover a new class of object, and this paper's claims about the blind spot of Line 6 need the second, not the first.

### Q-020 · Which presences and absences in the public data can be trusted?

**Status:** open · **Needs:** data, laboratory · **Threads:** T-06

#### What would close it

A map of the conditions under which a known presence becomes a negative result, and under which a negative control produces an apparent positive, reported per pipeline stage. A finding that every pipeline tested is stable across a stated range is equally useful, since it is what later dynamics would be interpreted against.

#### Where it stands

**The first task in the programme as of version 3.2 (D-0015).** One deposit is suitable: 41 sequencing runs — 27 RNA-seq, 8 whole-genome and 6 amplicon — covering derivatives of a known obelisk host that the original authors describe as positive and negative, together with medium controls. Nine total-RNA libraries, three of each kind, are enough to begin. Metadata have been checked; no raw reads have been analysed.

Four questions for the first pass: does each pipeline recover the known positive signal; does any produce an apparent signal in the negative controls; at which stage does the result change — reads, assembly, filtering or classification; and how does the result depend on depth and library preparation.

#### Steps

- [x] Deposit identified and its metadata checked (v3.2)
- [ ] Nine total-RNA libraries analysed through each candidate pipeline
- [ ] Stage at which a known signal is lost, located by read-level dilution
- [ ] Apparent positives in negative controls counted
- [ ] The map written up, including the case where everything proves stable

#### Caveat

The derivatives and the preparation variants are not independent instances of an obelisk arising, and the preparation variants differ in working day and fragmentation, so comparing them evaluates whole procedures rather than single factors. Six of the long-read sets are sequenced RT-PCR products rather than native long RNA. Read-level dilution locates a computational failure point; it does not reproduce extraction losses and gives no physical limit in copies per millilitre. A result for one element of about a kilobase does not calibrate detection for elements of 100 to 400 nucleotides.

#### Unblocks

Closing this question opens: Q-001.

### Q-021 · What did Biebricher and Orgel (1973) and Wettich and Biebricher (2001) actually establish?

**Status:** open · **Needs:** access · **Threads:** T-02, T-03

#### What would close it

Full texts of both, read for: how many molecular generations were demonstrated, what contamination controls were run, and what the history of the starting material was.

#### Where it stands

**Stage 0 was begun in version 3.5 and it cost the review that raised it its central claim.** Both abstracts were obtained; **neither full text is reachable from this machine.** The open-access route fails because the 1973 article is in PMC but outside the machine-readable subset, Europe PMC returns an error for its full text, the scanned PDF is behind a bot check, and the 2001 paper is behind a publisher paywall. Reading them needs a browser session or institutional access, which is the author's to do.

What the abstracts already settle, against the reading that prompted this question:

- The **1973** product was *selected from a mixture of random polynucleotides* and replicates with the *E. coli* polymerase **only if the medium contains Mn²⁺ and ITP** besides ATP, CTP and UTP; about 125 ± 25 nucleotides, apparently of defined non-repetitive sequence. A template pool was therefore supplied, and the conditions are not a cell's: inosine triphosphate is not a cellular substrate ~~as version 3.5 put it~~ (corrected in v3.6: ITP does arise in cells, but they maintain an enzyme to destroy it and its accumulation is a disease state) and manganese replacing magnesium is a known way of loosening polymerase specificity.
- **EcorpI** (2001) was likewise *selected from a random poly(A,U,I,C) library*, also with ITP.
- **EcorpG** (2001) is the one that survives, and differently from how it was offered: obtained *by template-free incubation of holo RNA polymerase* with ATP, CTP, GTP and UTP — the standard four, no inosine, no manganese — with an autocatalytic amplification profile at a rate in the range of other replicons.

So **the project's central measurement was not made in 2001.** Two of the three products are selection experiments from supplied libraries under non-cellular conditions, now filed as register control K1. The third is a template-free claim with a cellular enzyme, recorded as L4 at ~~level 3~~ **level 2 since version 3.6** (corrected here in version 5.4.6) rather than 4, because template-free means no identified precursor and therefore nothing showing the capacity arising from something that lacked it. It extends the dispute of Section 4.4 to a cellular enzyme, and the authors give the reason it cannot settle it in their own words: **the reaction was highly sensitive, and a few RNA strands sufficed to trigger an amplification avalanche.**

What the full texts can still deliver is the item that matters most for L4: a quantitative bound on residual template in the enzyme preparation, and the number of serial transfers behind the word *indefinitely* in the 1973 title.

#### Steps

- [x] Both abstracts obtained verbatim (v3.5)
- [ ] Both full texts obtained — **not reachable from this machine**; needs a browser session or institutional access
- [x] Starting material and reaction conditions recorded for each, from the abstracts (v3.5)
- [ ] Molecular generations, serial-transfer count and total dilution recorded
- [ ] Any quantitative bound on residual template in the enzyme preparation recorded
- [x] Verdict: **it must make the measurement itself.** One product is a genuine template-free result on a cellular enzyme (L4); two are selections from supplied libraries under non-cellular conditions (K1)

#### Caveat

An afternoon of reading with no material cost, and the stake is that the project either inherits a model and skips three stages, or learns precisely what is missing. Either outcome moves it; no other cheap result can.

#### Unblocks

Closing this question opens: Q-022.

#### Version 3.6: the retrieval is exhausted from this machine, and the priority changed

Eight routes have now been tried for the two full texts. The 1973 paper is in Europe PMC with a PDF held (`PMC433391`, `inEPMC=Y`) but `isOpenAccess=N`, and the NCBI open-access service returns 404 for it, which is the service saying plainly that the item is outside the machine-readable subset. The 2001 paper is not in Europe PMC at all (`inEPMC=N`) and Semantic Scholar reports no open copy. Neither is a transient failure: **both need a browser session or institutional access, and that is the author's part, not mine.**

Three routes did succeed and are recorded here because they changed other things:

| Target | Outcome |
| --- | --- |
| Galls 2025, `PMC12001968` | **open access, read in full.** The quotation Section 4.1 relied on is verbatim, and so is the mechanism that raised Q-028 |
| Chetverin 1997, `PMC7173214` | **open access, read in full.** ~~Supplied the rate in Section 27.3~~ gives a frequency only (version 4.0; struck here in version 5.4.6), and the contamination control behind D-0018 |
| RQ135, `X54509.1` | sequence retrieved and measured directly: 135 nt, 62.2222 % GC, five runs of AAA, none of UUU |

**What is wanted from the 2001 full text has changed.** It was a bound on residual template. It is now, first, whether the autocatalytic amplification the abstract reports can be reconciled with the intramolecular elongation the same abstract reports — because they cannot both describe the whole reaction, and which one does decides whether L4 belongs in the replication literature at all (Q-028). The contamination bound is second now, not first.

What is wanted from 1973 is unchanged and is one number: the serial transfer count and dilution factor behind the word *indefinitely* in the title. Version 3.6 adds that **this number cannot settle what it was wanted for.** A large cumulative dilution excludes the survival of the original molecules without copying; it does not exclude their amplifying progeny. So the passage count bears on sustained propagation and not on the origin of the capacity, which was the point of asking.

#### Version 4.1: what later versions settled, so this entry is read correctly

Two statements above are superseded and are left in place because the record is not rewritten. The version 3.6 note says the 2001 abstract reports two things that "cannot both describe the whole reaction"; the cis/trans audit of version 3.9 found the right word is **unassignable** — autocatalytic profiles are attributed to both products and intramolecular elongation is reported separately, tied to neither a product nor a phase. And the 1997 experiment cited in that note as a source of a rate gives a frequency only (version 4.0).

The state of retrieval is unchanged: the full texts of 1973, 1991, 1994 and 2001 are unreachable from this machine after every route recorded here and in `sources/audit/cis-trans-2026-11-30.md`. One route did open in version 3.9 and is worth keeping: the supplement of the 2020 paper was reached through BioStudies, accession S-EPMC7445081, after two other routes failed.

#### A lead from an outside review (version 5.21)

The review of version 5.18 (`sources/audit/review-2026-12-01-v5.18.md`, section 4) reports that the 2025 paper this repository holds in full text, `rnatemplated2025`, describes the products of the 1973 and 2001 reports this question could not reach: an *E. coli* RNA polymerase replicating several AU-rich, repetitive RNA species in vitro, and two further reports of nucleotides added to the 3' end of RNA templates, read at the time as untemplated tailing with a templated event not excluded. **This is the review's reading and has not been checked against our copy.** Checked, it is a partial answer here and material for Q-027.

### Q-022 · In a closed vessel, what is the rate at which a product becomes a template for a second round?

**Status:** open · **Needs:** laboratory, author · **Threads:** T-02, T-11

#### What would close it

Events per unit of polymerase per unit of template pool per hour, with a cellular polymerase and a defined pool of non-replicating RNA — **against a measured process background**, without which a rate is not interpretable (D-0018).

#### Where it stands

~~This is the measurement that dissolves the influx problem rather than working around it. In a closed vessel λ influx is zero by definition. It would also be the first value this paper has ever had for *p*.~~ **All three claims withdrawn in version 3.6; this entry was left contradicting the decisions taken in the same version and is corrected in 3.7.**

What stands instead:

- Closure removes influx **from the moment of closure**, leaving templates present at the start, their later activation, and material carried in during preparation. It converts an unidentifiable confound into a measurable background, which is a real gain of a smaller kind (D-0018).
- The quantity measured is **the rate of a defined transition to productive copying in a defined enzymatic setting**. It is not *p*, and the step towards a rate at which life arises is an argument this paper has not made (D-0019). Section 25's table still enters "nothing".
- The primary axis is ***cis* against *trans***: whether the product templates synthesis of a separate molecule, or only elongates itself. Nothing else in the design matters until that is settled, and Q-028 asks it of the published record first, where it costs nothing.
- ~~It would not be the first such measurement: Chetverin and colleagues, 1997, have one, 150 events in 7.5 × 10⁻⁶ litre-hours.~~ **Withdrawn in version 4.0.** The time in that calculation was a preincubation before the enzyme was present, so the experiment gives a frequency of about 10⁻⁷ per fragment molecule and no rate. This would be the first measurement.
- **What it can show is bounded by D-0021.** A rate of acquisition supports the variant that predicts acquisition and says nothing about independent origins.

#### Steps

- [x] Q-028 answered from the literature first: copying in *trans* is shown for one variant of one system, and extension in *trans* for another (v3.9)
- [ ] *Cis* and *trans* distinguished by a validated read-out, before any rate work
- [ ] One event defined, and a minimum interesting rate stated — both marked `[decide]`, neither derivable from the records
- [ ] Process background and detection delay calibrated across the whole preparation and read-out (D-0018)
- [ ] Vessel, polymerase and template pool specified
- [ ] A rate with an interval, or a measured zero with a stated floor **and a stated background**

#### Caveat

Zero events with modern enzymes is a real negative result and must be reported as one. The rate obtained is for the enzymes and conditions used and does not transfer to a natural setting without the exposure term of Q-026.

#### Unblocks

Closing this question opens: Q-023.

#### What counts as one event, version 5.66 (1 December 2026)

D-0034, proposed and not yet confirmed by the author, fixes it: one event is a first product used as a template for a second round, with the second-round product detected apart from the first; recombination of the supplied RNAs is counted and reported apart, as a background, and is not an event; and no rate is fixed in advance, the design having to state its detection floor before it is run. Two results would change what the paper says, a rate above the process background and a bound below the stated floor. This removes the two inputs that the question could not be designed without. It does not remove its other blocker, the four papers of Q-021, and it does not make the question something this project can run: it needs a laboratory.

### Q-023 · Do the laboratory products share a recognisable property?

**Status:** open · **Needs:** data · **Threads:** T-11, T-12

#### What would close it

A shared property across RQ135, the transfer-RNA-derived template, the two products of the 1973 and 2001 work, and the DNA-seeded replicons: length, structural class, end chemistry, or a motif.

#### Where it stands

Raised by the audit of version 3.4, which observed that the five agree in shape: an ordinary molecule that was doing something else becomes a template in the presence of a polymerase already present for another reason. Anything they share is searchable in genomes, which is what makes this worth more than a sixth specimen.

**As of version 4.1 the set is thinner and the use of any result is conditional.** The two products of the 1973 and 2001 selection work are controls, made from supplied random libraries (K1). The tRNA-derived product has no public sequence. The DNA-seeded replicons are a family, not a sequence. Only RQ135 is both public and verified (X54509.1). And a signature, if one were found, would not by itself distinguish origination from arrival, since arrivals that persist longer in suitable hosts produce the same field pattern (Q-024).

#### Steps

- [ ] The five products assembled with their sequences and context
- [ ] Candidate shared properties tested against a matched background
- [ ] Any signature stated in a form that can be searched

#### Caveat

Two of the five rest on papers not yet obtained (Q-021), and those full texts are unreachable from this machine, so this is blocked on the author's access. A shared property among five laboratory products may reflect the conditions of the laboratory rather than anything general — the null that must be excluded is the one Supplement E.3 already names, that sequence is set by the environment of origin.

#### Unblocks

Closing this question opens: Q-024.

### Q-024 · Does the density of a competence signature predict where replicons are found?

**Status:** answered · **Needs:** data · **Threads:** T-06, T-11

#### What would close it

A prospective test: signature density measured in host transcriptomes, used to predict which hosts carry replicons, scored against the outcome.

#### Where it stands

~~**The only test in the programme that influx cannot imitate**, which is why it matters more than its position in the queue suggests. Arrival from outside knows nothing about the sequence composition of a host. If signature density predicts where replicons occur, that is a difference between hypotheses rather than another candidate.~~ **Refuted in version 4.0 and struck here in version 5.4.6:** influx plus differential persistence imitates the prediction; see the last section. The three steps below stand for the narrower, conditioned test, which also needs differential persistence measured in the same hosts. Proposed in version 3.4 and dependent on Q-023 producing a signature at all.

#### Steps

- [ ] A signature available from Q-023
- [ ] Prediction registered before the outcome is examined
- [ ] Scored against hosts with and without known replicons

#### Caveat

The prediction must be recorded before looking, or it becomes the post-hoc pattern-finding this project has caught itself in before. Host range is confounded with sampling depth, so the comparison needs hosts matched for how well they have been sequenced.

#### Refuted in version 4.0, and it was the programme's only influx-proof test

The claim was that arrival from outside knows nothing about the sequence composition of a host, so a signature density that predicts where replicons occur would discriminate between hypotheses rather than supply another specimen.

**It does not, and the counterexample is two lines long.** Suppose zero local births. Arrivals land everywhere, but they *persist longer* in hosts whose composition suits them. Sample the hosts and the signature density predicts replicon presence exactly as the hypothesis says it should — with no origination anywhere in the system. Influx plus differential persistence imitates the prediction perfectly.

The same error runs on both sides of the event, which is why it was missed. Before a birth, a longer-lasting precursor has more time to make a first transmission. After one, a longer-surviving lineage is likelier to be in the sample. **Persistence can imitate frequent births in both directions**, and a research branch of this project (FM-001) supplies the formal version: a model in which, after 99.9 percent of the material has turned over, two states with sixfold different fluxes still coexist — in a model containing no offspring at all.

So Section 27.4's heading, "the one prediction influx cannot imitate", was wrong, and with it the claim that Stage 2 would yield something arrival cannot mimic. What survives is narrower: signature density is a prediction the hypothesis makes, and testing it requires measuring **differential persistence** in the same hosts. Without that measurement a positive result means nothing. The question is therefore not abandoned but conditioned, and it has lost its special status in the programme.

### Q-025 · Is competence gained and lost within one lineage?

**Status:** answered · **Needs:** data · **Threads:** T-11, T-13

#### What would close it

One lineage observed to acquire replication competence and later to lose it, or the reverse, with the lineage identity independent of the competence.

#### Where it stands

**The question that decides whether the register is the wrong instrument for a deep reason or a shallow one.** If competence is a state a lineage enters and leaves, then independent origin is not a property of an entity, the register groups things by something none of them has on its own, and D-0016 follows for the whole project rather than for a word. Raised in version 3.4.

#### Steps

- [x] A candidate lineage with competence varying across conditions or time
- [x] Lineage identity established independently of competence
- [ ] Gain and loss distinguished from the appearance and disappearance of the molecule

#### Caveat

Loss of competence and loss of the molecule look identical in sequence data, which is the same conflation Q-017 raises for hosts. A conditional competence demonstrated in vitro is weaker evidence than one observed to vary in a lineage that persists.

#### Version 3.6: two precedents found, and they are partial

The question asks whether competence is gained and lost within one lineage, because if it is, independent origin is not a property of an entity and the register is the wrong instrument for a deep reason rather than a shallow one. A verification audit found two cases in known genealogies:

- **Hepatitis delta virus.** Insertions sharply reduced replication; after transfer, products were recovered with the insertions removed and replication restored (Gudima, Chang and Taylor, 2006; reported by the audit from the full text).
- **Potato spindle tuber viroid.** A non-infectious mutant regained infectivity after a further deletion (Wassenegger, Heimes and Sänger, 1994; abstract).

Both are **loss and restoration of a phenotype in a lineage that never left the replication-competent world**, which is weaker than what this question asks. A strong reduction is not a demonstrated zero, and infectivity in a plant involves more than copying. Neither is a case of competence being acquired by material that lacked it.

They do establish that competence is **not a stable attribute of a sequence**, which is enough to support D-0016's claim that replication is a relation. The status stays open, and what would close it is a lineage observed crossing the boundary in both directions with copying itself, not infectivity, as the measured quantity.

#### Answered in version 4.2, and the answer is yes, abundantly, and against the interest of the question

The two precedents found in version 3.6 were both **mutational** — insertions reducing replication, a deletion restoring infectivity — and both stayed inside the replication-competent world. The obvious class was missed, and the record contained nothing about it: nucleic acids whose replication is **conditional on their surroundings**, with the molecule unchanged.

Satellite RNAs and satellite viruses replicate only with a helper. Virophages need a giant virus in the same cell. A prophage replicates passively in a chromosome and autonomously after induction. An endogenous element replicates or does not according to the host's silencing. A plasmid replicates in a permissive host and not in another. And the sharpest case: the minimal replicon of plasmid pSC101 has **conditional boundaries**, and a 310-base-pair fragment carrying only the origin and its binding sites replicates autonomously once the *host's* topoisomerase I gene is mutated (Miller, Ingmer and Cohen, 1995; search extract).

So competence is gained and lost within a lineage, routinely, and often **with no change to the lineage at all.**

**That settles this question and makes the register's problem worse, not better.** The question was asked in the expectation that a yes would show independent origin is not a property of an entity, and so that the register is the wrong instrument for a deep reason. The yes is stronger than expected and the consequence is harder: if competence is conferred by the setting, then the count of acquisitions is decoupled from the count of beginnings by a mechanism much larger than the one D-0021 recorded, and the paper has no criterion separating a beginning from the permitting of an old capacity. That is now Q-029.

What remains of the original question is the one form that would still bear on the hypothesis, and no case for it has been found: a lineage that **loses the capacity entirely and later regains it**, with copying as the measured quantity, where the regain is not the return of a helper or a host allele.

### Q-026 · What is the effective exposure of every search ever run?

**Status:** open · **Needs:** data · **Threads:** T-06

#### What would close it

E in litre-years, or an equivalent unit, for each published search for unplaceable replicating material, including every search this paper proposes.

#### Where it stands

**Without this the paper has no upper bound on the rate of origination in any setting at all** — not a weak bound, none. Section 9.1 gives the Poisson value 2.996/E for zero detections, and E has never been reported by anyone, this paper included. Raised in version 3.4, and it is the item that makes Stage 3 of the track different from Section 20: a search with an unknown expected yield cannot bound anything, whichever way it comes out.

#### Steps

- [ ] Exposure computed for the published surveys of unassigned material
- [ ] Exposure computed for the searches this paper proposes, before they are run
- [ ] The resulting bound stated, or its absence stated as such

#### Caveat

Exposure is not volume: it needs the suitable fraction and the detection floor, and both are the subject of other questions (Q-020, Section 25.1). An exposure computed from volume alone would reproduce the error of the scale argument, which Section 8.1 already concedes.

#### Unblocks

Closing this question opens: Q-020.

#### Version 3.6: the construction of E was wrong, and one worked example exists

E cannot be volume times time times one sensitivity. That form assumes an event is as likely to be caught whenever it occurs, and it is not: an event near the end of an observation has less chance of reaching a confirmed endpoint than one near the start. The form now used in Section 9.1 and implemented in `analysis/exposure.py` carries a per-reaction probability q(t) that an event at time t yields a confirmed detection before the observation ends, and q must absorb survival of the product, time to detectability, recovery, and correct attribution.

Two consequences, both against this paper:

- If r varies in time, zero events bound a **weighted integral** of r rather than r at any moment. No finite search can bound "the rate now" as such.
- If q is zero for some class of possible systems, the search yields **no finite bound for that class at all**, whatever V and T are.

~~One worked example now exists: Chetverin 1997, 150 events in a 10 µl aliquot over 45 minutes, giving 2.0 × 10⁷ events per L·h.~~ **Withdrawn in version 4.0.** The forty-five minutes are a preincubation in magnesium-free buffer, before the replicase is present, and the authors allow that only a non-covalent association of the two fragments forms in them. There is no time denominator in that experiment, so there is no rate — only at most 150 colonies from 2.7 × 10⁹ molecules of each fragment, about 10⁻⁷ per molecule. **No measured rate of acquisition exists in this literature, from anyone**, which is also the honest answer to what Stage 1 of Section 27.3 would be: a first measurement, not a second.

The question therefore splits. **Q-026a**: what is E for the searches already run, which needs q and nobody reports it. **Q-026b**: what q would have to be for any published search to bound a rate anyone would care about — which is answerable now, from the volumes and durations the papers do report, and is the cheaper half.

The exemplar for reporting remains outside biology: a dark matter search states 4.2 ± 0.1 tonne-years of exposure from 280 live days with a detector response model beside it, and that is the standard this project should be held to.

#### Version 3.9: Q-026b is answered, and the answer is that the effort is too small

The split made in ~~v3.8~~ **v3.6, corrected in version 5.4.5** was into **Q-026a**, E for searches already run, which needs q and nobody reports it, and **Q-026b**, what q would have to be for any published search to bound a rate anyone would care about. The second is answered.

For one event per litre-year as the target, required q ranges from **5.5 to 219** across five settings whose volumes and durations their papers do state. q is a probability, so every one of those is impossible: no detection efficiency could make those searches bound that rate. Reaching q = 1 needs at least 2.996 litre-years of exposure.

Two of the largest surveys could not be placed in the table at all, because they aggregate millions of public datasets with no common volume and time. That is not a gap in our reading; it is the state of the literature.

**Q-026a remains open and is now less interesting.** If the effort is this far from the scale where a null result means anything, then recovering q retrospectively for each search would refine a number that is already known to be useless. The live question has moved to the design side: what V and T a search would need, which is Q-022's problem.

#### Version 4.7: the first prospective exposure, for a field search

Every exposure in this question so far has been retrospective and has failed: for published searches the detection probability needed to bound even one event per litre-year runs from 5.5 to 219, against a maximum of 1. Q-031 supplies the first **prospective** one, for a field observation, and it is the shape this question has been asking for.

The denominator is the number of **independent re-flooding episodes watched from before they began**, with area and time stated. Image fields from one rainfall are nested inside one event and do not count separately — which is the same error as treating a campaign's length as the observation time of each litre.

With probability *p* of a transition per episode and *q* the chance of recognising it, zero in *n* independent episodes has probability (1 − *pq*)^*n*. Reproduced here: at *q* = 0.5, **59 episodes without a hit** bring the one-sided 95 percent bound on *p* below 0.10, and 30 episodes leave it at 0.19.

Two things to carry from it. A field pilot of a single season is **two orders of magnitude short** of bounding anything at the 0.1 level, which is worth knowing before the season rather than after. And for a class whose detectability is unknown the calculation gives no bound at all, which is the same limitation as everywhere else in this question — the difference is that here *q* can be measured in advance, by the blinded calibration set Q-031 specifies.

#### Version 5.0: the limit is q, not V·T, and the numbers were already here

Every exposure in this question has been read as a volume-and-time problem. For an unmaintained product it is not. The three half-lives the audit of version 2.6 recorded for a free ribosomal RNA fraction — 5.72 hours in natural water, 18.71 diluted, 30.70 artificial — put a ceiling on q that no instrument can raise: **0.055 at daily sampling and 1.4 × 10⁻⁹ at weekly, in natural water.**

Against a required q of 5.5 to 219, the shortfall at weekly sampling is about **4 × 10⁹**. Q-026b's answer therefore understated the case: the published searches are not merely too small. For a product that is not yet propagating they could not have worked, and this question has already recorded that where q is zero for a class, no finite bound exists for it.

Three things follow. The design problem is **sampling interval before volume**, which reverses the order a field or survey proposal would naturally take. The one setting where the project has no figure at all is sediment, where a beginning is most often proposed. And a replicating lineage is maintained against decay, so this bounds detection of the transition and not of its product once established — the window the hypothesis most needs.

### Q-027 · How many unrecognised events of this kind lie in the enzymology literature?

**Status:** open · **Needs:** data · **Threads:** T-02, T-13

#### What would close it

A search of enzymology papers for reactions in which an RNA became a template and the authors described it as an artefact, a contaminant, or an unexplained product.

#### Where it stands

Cheap, and it tests the second of the audit's three challenges: that the boundary between origins research and molecular biology is a faculty boundary rather than a natural one. If a cellular polymerase can make RNA that propagates, those events were happening on laboratory benches before prebiotic chemistry settled its vocabulary, and were filed in another drawer. The two papers of Q-021 were found this way, by an audit looking for something else. Proposed in version 3.4.

#### Steps

- [ ] Search terms designed around the words enzymologists would have used
- [ ] Candidate reports collected with what their authors concluded
- [ ] Count reported, including zero (twelve reports and a zero, as abstracts; version 5.40)
- [x] A first pass from the reference list of `rnatemplated2025`: ten reports, seven read as abstracts, and a count with its zero (version 5.25; the section of that version below)

#### Caveat

A reaction described as an artefact is usually an artefact, and this search will return mostly those. Its value is in whether any case has the controls to be read otherwise — and a handful would turn the second challenge from speculation into a finding.

#### A lead from an outside review (version 5.21)

The review of version 5.18 (`sources/audit/review-2026-12-01-v5.18.md`, section 4) reports that the 2025 paper this repository holds in full text, `rnatemplated2025`, describes the products of the 1973 and 2001 reports this question could not reach: an *E. coli* RNA polymerase replicating several AU-rich, repetitive RNA species in vitro, and two further reports of nucleotides added to the 3' end of RNA templates, read at the time as untemplated tailing with a templated event not excluded. **This is the review's reading and has not been checked against our copy.** Checked, it is material for this question and a partial answer to Q-021.

#### First pass, version 5.25: what one paper's reference list holds

`rnatemplated2025` is held in full, and its Introduction and Discussion were read for this question on 1 December 2026, with the abstracts of seven of the reports it names, kept in `sources/abstracts/q027-2026-12-01.json`. The outside review of version 5.18 had read the same passage, and its reading is confirmed.

The question asks for reactions in which an RNA became a template and the authors described it otherwise. Read that way, ten reports fall into three groups.

| Group | Report | Polymerase | In its authors' words | Read here as |
| --- | --- | --- | --- | --- |
| Recognised as copying when published | `biebricher1973` | E. coli | an RNA selected from random polynucleotides that replicates with the polymerase, given manganese and ITP | abstract |
| | `konarska1989` | phage T7 | the polymerase "utilizes a specific RNA as a template and replicates it efficiently and accurately" | abstract |
| | `biebricher1996` | phage T7 | RNA species made without a template and then replicated, differing from sample to sample | abstract (clue 2.1) |
| | `wettich2001` | E. coli | a product of incubation without a template that replicates | abstract (record L4) |
| Met as an anomaly and traced to a template | `cazenave1994` | phage T7 | "a major transcript was produced that was much longer than expected", traced to synthesis on the transcript's own 3' end | abstract |
| | `zaher2004` | phage T7 | "anomalous transcripts in the absence of a promoter", shown to be extension of a loop closed by a single base pair | abstract |
| | `gholamalipour2018` | phage T7 | additions at the 3' end long treated as untemplated, shown to follow the RNA's own sequence | secondary |
| Read as something else | `altmann1994` | E. coli | "elongation by 3'-terminal addition of NMP from NTP" in a complex of polymerase and RNA with no DNA; the abstract does not say whether a template was followed | abstract |
| | `johnson1994` | yeast polymerase II | the same reaction, with cleavage that depends on TFIIS | abstract |
| | `izban1998` | polymerase II | run-off products "15-16-nucleotide (nt) longer than expected", read as the polymerase passing from one end of the template to the other | abstract |

Of the last group `rnatemplated2025` says, for the first two, that the activity "was interpreted as a nonspecific, nontemplated tailing activity; however, a templating event was not excluded", and for the third it offers as "one potential model" that the longer transcripts were made by extension on RNA.

**The count, with its zero.** Ten reports between 1973 and 2018, before the paper of 2025 itself, in which a polymerase whose work is to copy DNA made RNA on RNA. Three were read at the time as something else, and three more were met first as an anomaly. **None is an origin that went unrecognised.** The four in which the products were copied again were called replication by their own authors. The six that were misread or met as anomalies show an extension, which is one step and no cycle.

So the challenge this question tests holds in its weaker form and fails in its stronger one. The first step toward an RNA that can be copied was seen on benches for decades and filed as tailing, as a switch of templates or as an unwanted product: the reference list of `rnatemplated2025` holds a paper of 2019 titled "A facile method for the removal of dsRNA contaminant from in vitro-transcribed mRNA". No report found so far holds an event with the controls of an origin that its authors failed to see.

**One sentence of 1994 is older than this project's idea.** `cazenave1994` ends: "Presumably, such a process could have generated some of the RNAs found to be efficiently replicated by T7 RNA polymerase." The route from extension to a replicating RNA was put forward by enzymologists thirty years before Section 27 of this paper.

**A discrepancy to carry.** `rnatemplated2025` describes the products of `biebricher1973` and `wettich2001` together as "AU-rich, repetitive RNA species". The abstract of `biebricher1973` says its RNA "appears to have a defined, nonrepetitive sequence".

**What this pass is not.** It is one paper's reference list and seven abstracts; nothing was read in full but the paper itself. The reports recognised as replication are the ones a review would cite, and the ones filed as artefacts are the ones it would not, so a list drawn from a reference list is biased against exactly what this question looks for. The search under the enzymologists' own words is the test of that, and it is recorded below as far as it went.

**The search under the enzymologists' own words, as far as it went**

Europe PMC, 1 December 2026, each phrase restricted to abstracts; the first eight records of each answer were read by title only. A first set of eight wider queries was refused or timed out, in part because of a parameter the service does not accept, and the queries below are the second set.

| Query | Hits | What they are, by title |
| --- | --- | --- |
| `ABSTRACT:"RNA template-directed RNA synthesis"` | 1 | `cazenave1994` |
| `ABSTRACT:"RNA-templated RNA" AND ABSTRACT:"RNA polymerase"` | 6 | transcription on the RNA of hepatitis delta by polymerase II (2000), 6S RNA (2017), two papers on viroid and delta biology, and a polymerase ribozyme (2024 and 2026); none is an anomaly |
| `ABSTRACT:"longer than expected" AND ABSTRACT:"run-off" AND ABSTRACT:"RNA polymerase"` | 4 | `cazenave1994`, `izban1998` and its companion paper of the same year, and one the reference list does not hold: RNAs synthesized in vitro from the replication control of plasmid pMV158 (2013, PMID 23541653), unread |
| `ABSTRACT:"anomalous transcripts"` | 8 | `zaher2004`; the other seven concern splicing and gene expression |
| `ABSTRACT:"template-free" AND ABSTRACT:"RNA polymerase" AND ABSTRACT:"replication"` | 3 | `biebricher1996`, `wettich2001`, and a paper on rinderpest virus that is not of this kind |
| `(ABSTRACT:"non-templated" OR ABSTRACT:"nontemplated") AND ABSTRACT:"T7 RNA polymerase"` | 9 | `gholamalipour2018`, here with its title, *3' end additions by T7 RNA polymerase are RNA self-templated, distributive and diverse in character* (PMID 30219859); a paper of 2018 on a promoter-independent activity of the same polymerase (PMID 30224735), unread; methods papers; and three patent records titled *Improved methods and materials for reducing production of aberrant products during RNA synthesis* |
| `ABSTRACT:"dsRNA" AND ABSTRACT:"in vitro transcription" AND (ABSTRACT:"contaminant" OR ABSTRACT:"byproduct" OR ABSTRACT:"by-product")` | 26 | of the eight read by title, seven concern removing or preventing double-stranded RNA made during the synthesis of messenger RNA, which their titles call an impurity; five are of 2025 or 2026 |
| `ABSTRACT:"self-primed" AND ABSTRACT:"RNA polymerase"` | 8 | two methods papers on raising the purity of transcribed RNA; the rest concern the polymerases of RNA viruses and of plants |

Two candidates that the reference list did not hold, each known by its title alone. Otherwise the phrases return the reports the reference list already gave, which is weak evidence that the list is not badly incomplete among the cases that reached an abstract.

**What the search adds is the size of the drawer.** One narrow phrase returns 26 papers, most of them recent, about getting rid of RNA that a polymerase made on RNA while it was meant to be copying DNA, and patents exist for reducing *aberrant products*. The product this question looks for is not hidden in that literature: it is named in titles, as an impurity. What that literature does not ask is whether any of it goes on to be copied again, and nothing read here says that it does.

It is no evidence about what was thrown away before a paper was written, which is where an event filed as an artefact would be.

#### Second pass, version 5.40 (1 December 2026): the two reports read, and the impurity literature read as abstracts

**The two reports that the search of version 5.25 knew only by their titles are now read, as abstracts** (`lopezaguilar2013` and `sarcar2018`, kept in `sources/abstracts/q027-second-2026-12-01.json`, the second open access).

| Group | Report | Polymerase | In its authors' words | Read here as |
| --- | --- | --- | --- | --- |
| Met as an anomaly and traced to a template | `lopezaguilar2013` | phage T7 | the target transcripts "were actually longer-than-expected, and contained a 3'-terminal hairpin wherein the extra nucleotides base-paired to the expected 3'-terminus"; the longer products "were proposed to arise from the RNA-dependent polymerizing activity of T7RNA polymerase" | abstract |
| Read as something else | `sarcar2018` | phage T7 | an activity that "can add specific ribonucleotides to 3' ends of RNA or DNA" through "Watson-Crick base pairing with the non-base paired nucleotide adjacent to the 3' end", which the authors call editing and which "define a T7 RNAP activity different from either transcriptional elongation or initiation" | abstract |

**The count, with its zero, restated.** Twelve reports between 1973 and 2018, before the paper of 2025: four recognised as copying when published, four met as an anomaly and traced to a template, four read as something else. **None is an origin that went unrecognised.** The two added do not change what the first pass said: an extension on the RNA's own end, seen on benches and given another name. Both are 3' extensions on a transcript's own end, the first of the three achievements Q-016 keeps apart.

**The impurity literature, read as abstracts.** The query of 26 records, which the first pass had read by title, returns 26 records that are 23 distinct works, since three are preprints of papers that are also in the list. A scan of all 26 abstracts for *replicat* finds no match, and for *amplif* one, an abstract about self-amplifying messenger RNA, which is a designed replicon; the four that bear most on the route were read. **None says that an RNA made by this route was copied again.** What they say of the route:

- two kinds of by-product, in the words of `pmid31900329`, "one arising from 3' extension of the run-off product and one formed by the production of antisense RNAs", the second by a promoter-independent initiation at a DNA end (`pmid29534222`);
- of the RNA-dependent activity, in `pmid40029004` (2025), "The terminal transferase activity adds several nucleotides to the terminus of RNAs, while the RDRP activity extends the complementary region formed by self-pairing", and engineered polymerases that lower both;
- of how much, in `pmid38785136`, "Levels of dsRNA are typically 0.1%-0.5% of total transcribed RNA", and **"the sizes of dsRNA byproducts are largely unknown"**.

**What it adds.** The thing Q-027 looks for is named, measured as a fraction of product, and engineered away, in a literature of dozens of papers written to get rid of it; and the one fact about it that the question needs, how long those products are, is what the 2024 paper says is largely unknown. This does not show that none can be copied again. It shows where the measurement would be taken, and that the people who handle the material have not taken it.

**What this pass is not.** All of it is read at the level of abstracts, and only four of the 26 were read through; the rest were scanned for words. It is one query of one service, and the product that an event filed as an artefact leaves behind is the product that is discarded.

### Q-028 · Are the three reports of RNA appearing without an added template one mechanism, namely elongation of a folded-back 3' end on an intramolecular template?

**Status:** answered · **Needs:** data · **Threads:** T-02, T-11

#### The question

Three papers, three enzymes, one described mechanism:

| Paper | Enzyme | What the authors say |
| --- | --- | --- |
| Wettich and Biebricher, 2001 | *E. coli* holo RNA polymerase | evidence of 3'-terminal elongation **on an intramolecular template** |
| Gholamalipour and colleagues, 2018 | T7 | 3' additions match the sequence of **the existing RNA**; self-templated, not untemplated |
| Galls and colleagues, 2025 | *E. coli* RNA polymerase | the 3' end **folds back and pairs with upstream bases in the template**, an intramolecular primer:template duplex of 1 to 2 base pairs, which the polymerase extends |

The third was read in full text in version 3.6 and the words are verbatim. The first was recorded in this repository in version 3.5 **from the abstract, as a point in favour of the project**, without noticing that it describes the same thing.

If these are one phenomenon, the dispute of Section 4.4 has a candidate resolution in which both sides were partly right and the contested word was wrong: RNA does appear in reactions where none was added, and it is not replication, because nothing is copied in trans.

#### Why it matters more than its cost

It is the cheapest question in the register that can stop the programme. It needs no laboratory: it needs the three papers read side by side for what each one actually demonstrates about *cis* and *trans*. If the answer is that all three are self-elongation, then the three strongest items in this paper's case for an observable transition are not transitions, and the track of Section 27 has one verified record left (L3) rather than five.

#### What would close it

- Each of the three read in full text, with the *cis* and *trans* evidence tabulated separately for each.
- For 2001 specifically: whether the autocatalytic amplification the abstract reports is compatible with the intramolecular mechanism the same abstract reports. These cannot both describe the whole reaction, and the full text should say which applies where.
- A statement either way about whether any of the three products templates synthesis of a **separate** molecule.

#### Steps

- [x] Read Galls 2025 for the cis/trans experiments specifically
- [x] Obtain Gholamalipour 2018 full text, with its supplement
- [ ] Obtain Wettich 2001 full text — see Q-021; not reachable from this machine
- [x] Tabulate and record the verdict against L4's level

#### Note

Raised in version 3.6. It exists because a record written in version 3.5 contained the sentence that refutes it and nobody read it twice.

#### Answered in version 3.9 — and written into this record only in version 4.1

The version 3.9 history row and commit both say this question was answered. The record itself went on saying *open*, because the script that should have written the answer stopped on an earlier line. `life stat` counted three answered questions where four were expected, which is how it was found.

**The three reports are not one mechanism.**

| System | Verdict | The sentence it rests on |
| --- | --- | --- |
| 2018, T7 | mostly ***cis*** where the data can decide: 783 of 993 and 478 of 630 extensions match the molecule's own sequence exactly; the remaining 21 to 24 percent fail the filter and may be *cis* as well | "Longer RNA products shown in panel (B) are formed through cis primer extension" |
| 2025, *E. coli* RNAP | ***cis*** for the main substrate, and **extension in *trans*** between two primers each inert alone; no replication of the product | "These results suggest that RNA-templated RNA extension can occur in trans" |
| 2001, *E. coli* holoenzyme | **unassignable** — autocatalytic profiles are attributed to both products and intramolecular elongation is reported separately, tied to neither a product nor a phase | "There was evidence for 3'-terminal elongation on an intramolecular template" |

**What the question was for, and what it found instead.** It was raised because version 3.5 wrote the refuting sentence into register record L4 and did not read it. That part holds: L4 stays at level 2, on the absence of a distinction rather than on *cis* being established. But the audit also examined L3, then the paper's one record at level 4, and found that its copying in *trans* and its identified precursor are in different reactions: the Y2 variant came from a reaction with no added template, and the DNA-seeded case shows both polarities at the endpoint without showing which molecule was the template. Section 4.3's part 2 requires them in one experiment, so L3 fell to level 3 and the paper has no record at level 4.

Two of this project's earlier statements were corrected by it. The claim of version 3.6 that the 2025 report shows no synthesis in *trans* was too strong: it shows extension in *trans*, which is not replication and is not nothing. And the reading of the 2001 abstract as self-contradictory was wrong in kind: it is unassignable, a weaker and more accurate complaint.

The audit is kept whole at `sources/audit/cis-trans-2026-11-30.md`, with every quotation, location and query.

#### Follow-up on L3 and the wider search

- [x] Check whether the published samples can trace the third product in Fig. S20C. S5 entry 4 denotes different RNA references on days 1 and 5. Both libraries are identified, but the records leave their physical vessel relationship unresolved and supply no individual template-to-product link. [Source tables and accessions](https://github.com/clickbytes/recurrent-abiogenesis/blob/master/analysis/jain-s20c-provenance.md)
- [ ] Reopen the trace for this product if new evidence connects an individual precursor, its first separate complementary strand and that strand's subsequent use as a template in one reaction.
- [ ] Finish the full-library check of SRR10059936 if a complete second-read file becomes available; the sampled result stands as its own measurement
- [ ] A wider query, not closed: any case of copying in *trans* on material that had no prior replicon architecture

### Q-029 · Does conditional replication make this paper's category of an origin event incoherent?

**Status:** open · **Needs:** data, author · **Threads:** T-11, T-13

#### The question

A large class of nucleic acids replicate in one setting and are inert in another, **with no change to the molecule.** Satellite RNAs and satellite viruses need a helper virus. Deltaviruses need a helper for transmission. Virophages need a giant virus co-infecting the same cell. A prophage replicates passively as part of a chromosome until induction makes it autonomous. An endogenous element replicates or does not according to whether the host silences it. A plasmid replicates in a permissive host and not in another.

This project asserted in version 3.4, as D-0016, that **replication is a relation between a molecule and a setting containing a polymerase, and not a property of the molecule.** It then built nothing on the cases that demonstrate it, and recorded none of them.

The question is what the class does to the paper's category of an origin event, because the answer is not obviously that it helps.

#### Why it was not asked until version 4.2

The record contained nothing on it: no mention of defective interfering genomes, lysogeny, prophages or virophages anywhere in the claims, conjectures, register, questions, threads or manuscript, and a single incidental use of the word *helper*. The register holds deltaviruses (P5), viroids (R1), retrozymes (R2), ambiviruses (P2) and two satellite-like records (R4, R5) — classes defined in part by conditional replication — and grades all 21 records on evidence about **their own ancestry**, with no field and no sentence anywhere recording what the other term of the relation is. D-0016 named the relation and the instrument that would have to record it never recorded it.

#### What is already known, and at what reading level

| Finding | Where | Level |
| --- | --- | --- |
| The minimal replicon of plasmid pSC101 has **conditional** boundaries: the sequence requirements for its replication are "conditional rather than absolute", which the authors say compels reassessment of the definition of a core replicon | Miller, Ingmer and Cohen, 1995 | search extract |
| In the same work, a **310-bp fragment carrying only the origin and its binding sites replicates autonomously** when the host's topoisomerase I gene is mutated, or RepA carries a missense mutation | the same | search extract |
| Defective viral genomes arise repeatedly during ordinary replication and cannot replicate without a helper; for one coronavirus, **70 percent or more of those present at an examined passage were generated de novo** | reviews and passage studies, 2024 | search extract |
| Indel generation rates in adapting poliovirus and dengue populations have been measured; deletions occur about **100 times more often than insertions**, and rates differ by host, higher in human cells | Aguilar Rangel and colleagues, 2023; Elena's commentary | search extract |
| Replication competence is routinely defined relationally in the adeno-associated virus literature: competent **in the presence of helper functions** | patent and vector literature | search extract |

The second row is the one that matters most. **The molecule did not change; the host did, and an inert 310-base-pair fragment became an autonomously replicating unit in the same vessel.**

#### What it costs this paper

Three things, and none of them helps the hypothesis.

**It takes D-0016's novelty and gives it evidence.** The claim was presented in version 3.4 as a reformulation following from a vocabulary audit. It was an experimental conclusion in 1995, in a paper whose title says it. That is the third priority claim this project has lost to earlier work, after the rate framing and the single tree. Unlike those two it is an improvement in substance: the decision moves from assertion to supported claim.

**It exposes a gap in the three-part test of Section 4.3.** Part 1 asks for material from before the replicator appeared containing a recognisable precursor, which presupposes that the transition is a change *in the molecule*. For the pSC101 fragment the transition is a mutation in the host. The test's three parts are then satisfiable by an event in which **nothing began**: the precursor and the propagated unit are the same molecule, linked within one experiment, with continuity of the new unit demonstrable. So parts 1 to 3 are necessary and not sufficient, and the paper has no fourth part that excludes the permitting of an old capacity.

**It threatens to make V12 vacuous.** V12 says competence is a state entered and left repeatedly wherever a polymerase and a template pool coexist. If the commonest way to enter that state is for a helper to arrive or a host allele to change, then V12 is true, abundant, and about nothing the hypothesis needs. D-0021 found that acquisitions are not origins because competence can be reassembled from parts that had it. This is the stronger version: competence can be conferred **with no change to the lineage at all.**

#### What would close it

- A statement of what distinguishes an acquisition of competence that is a beginning from one that is the permitting of an existing capacity — as a criterion that can be applied to a record, not as a definition in prose. This is a reformulation and therefore a decision.
- Either a fourth part added to the test of Section 4.3, or an explicit statement that the test does not exclude permitted capacity and that no record may be read as an origin on its strength alone.
- A field in the register recording, for each record, what its replication is conditional on, and whether that has been tested. For most records the honest entry will be that nobody looked.

#### Steps

- [ ] Obtain Miller, Ingmer and Cohen 1995 in full and record what the 310-bp result does and does not show (version 5.151.1: tried by six routes and not reached; its abstract, not held before, was read and bears out what Section 4.3 says of it)
- [x] The test of Section 4.3 gains a fourth part (D-0022)
- [x] Record, per register record, which of the four meanings of *new* it reaches (D-0022)
- [x] Record, per register record, what its replication is conditional on (version 5.134, as a table in this question and not as a field: stated for ten of the 21 in a record or an abstract held, not stated for eleven)
- [ ] Establish whether any measured rate of appearance of conditionally competent replicons exists, in units with a denominator
- [ ] State the consequence for V12 in Supplement F, as a decision if it changes the variant's standing

#### Note

Raised in version 4.2 because the author asked whether there are things that sometimes replicate and sometimes do not. There are, the project had recorded none of them, and the class makes its central category harder to state rather than easier.

#### Mostly answered in version 4.3, and the criterion was already written

This question was filed as needing the author to invent a criterion. It did not need inventing. **Section 1.4 has held it since an early version**, in four named meanings of the word *new*, and its third meaning covers both cases that prompted this question in a single sentence: "pre-existing material acquires a different way of transmitting its own variants, **or several partners form one reproducing organisation**." The first clause is conditional replication. The second is the composite case.

That section also says, in its own words, that the four evidence levels do not catch the difference between the meanings, and that conflating them is the commonest way a claim in this field is overstated. **And then the phrases naming the third and fourth meanings appeared in exactly one file in this repository: the section defining them.** Not in the three-part test, not in a claim, not in a register record, not in a decision. The paper wrote the warning and wired it to nothing, for longer than any other defect this project has found in itself.

D-0022 joins it up. Every record states which meaning it reaches, the test has a fourth part requiring it, and the validator refuses a record claiming the fourth meaning. The distribution is computed: **one new to science, one a new heritable state, five new units of propagation, fourteen undetermined, none in the strong sense.**

So the answer to the question as asked is: an event is the permitting of an old capacity when it reaches the third meaning and no further, and the paper now has a field that says so per record.

#### What is left, and it is the author's

One question, and it is about scope rather than evidence, which makes it answerable.

**Is this paper about the third meaning or the fourth?**

| | The fourth meaning | The third meaning |
| --- | --- | --- |
| The claim | hereditary systems arise from non-living chemistry, inheriting from no existing lineage | new units of propagation keep forming out of existing life, and competence is entered and left |
| What the title says | this one | — |
| What the evidence base is at | nothing | everything the paper has: five records, one measured rate, every laboratory result |
| What it would cost to say so | nothing; the paper keeps its question and admits it has no case, which is its present position stated plainly | the title, and the word *abiogenesis*; Section 26.3 already records the honest alternative |
| What it would gain | nothing new | a claim the paper can actually support, and a measurable programme (V12, Q-022) |

The paper currently claims the fourth and holds material at the second and third. That is not a contradiction while it is stated, and version 4.3 states it. Whether to leave it stated or to restate the paper is the decision, and nothing further in this question can be settled without it.

#### Steps added in version 4.3

- [ ] [decide] Third meaning or fourth: see the table above
- ~~Obtain Miller, Ingmer and Cohen 1995 in full~~ (the first step of the section above; counted once from version 5.4.5)
- ~~Record what each record's replication is conditional on~~ (the fourth step of the section above; counted once from version 5.4.5)
- [ ] Build the negative control set: things that pass parts 1 to 3 and are known not to be beginnings

#### Version 5.134: what each record's replication is conditional on, as far as anything held here says

A step of this question since version 4.1, and the article's Appendix A.12 names it among the cheaper things: *the register states one term of the relation for all 21 records and the other for none*. This is the other term, taken from the records themselves and from the abstracts held for them, and from nothing else. **A cell that says *not stated* reports this repository and not the literature.**

| Record | Entity | What its copying is conditional on | Where that is stated |
| --- | --- | --- | --- |
| K1 | RNA selected from supplied random pools | the RNA polymerase of *E. coli* in a medium with manganese and inosine triphosphate, or its core polymerase with inosine triphosphate; and a pool that was supplied | the record: "provided the medium contains" |
| L1 | RQ135 RNA | the replicase of phage Qβ, in a tube: "replicated in vitro at a rate equal to the most efficient of the known Q beta RNA variants" | the record, from the abstract of `munishkin1991` |
| L2 | Template derived from a transfer RNA | the same enzyme; the record does not name it and its source's abstract does: "Q beta replicase can produce replicatable RNA even in the absence of exogenously added template RNA" | the abstract of `moody1994`, held |
| L3 | Replicons from DNA seeds | "a transcription polymerase", in the record's title, in a reaction of which the record says: "The reaction did not include a system for copying the DNA." | the record |
| L4 | EcorpG | the whole RNA polymerase of *E. coli* with the four standard substrates and no template added: "obtained by template-free incubation of holo RNA polymerase" | the record, from the abstract of `wettich2001` |
| P1 | Obelisks | a bacterial cell, shown for one of them: "We establish Streptococcus sanguinis as a cellular host of a specific obelisk"; for the rest, not stated | the record, from the abstract of `zheludev2024` |
| P2 | Ambiviruses | a fungus, and a polymerase they encode themselves: "fungal ambiviruses are viroid-like elements that undergo rolling circle replication and encode their own viral RdRp" | the record, from the abstract of `forgia2023` |
| P5 | Deltaviruses | a host's machinery to copy, and a second virus to spread: "replicates using host machinery but exploits hepatitis B virus (HBV) to mobilize its spread" | the record, from the abstract of `bergner2021` |
| R2 | Retrozymes | a plant: "retrozyme RNA is capable of replication and systemic transport in plants"; and its RNA has a second source, transcription from the element in the genome | the record, from the abstract of `cervera2016` |
| X1 | Yeast prion | a yeast cell and the protein whose state it is; it has "no genome of its own" | the record |
| P3 | Zeta viruses | not stated: "data consistent with symmetric rolling-circle replication", and no host named | the record |
| P4 | Betaviroid-like RNAs | not stated: as for P3 | the record |
| G1 | Borgs | not stated: found "coexisting with Methanoperedens spp.", which is a host inferred, and copying not shown | the record |
| R1 | Viroids | not stated in the source held, a review of their origin of which the record says "it holds none of what this record states" | the record |
| R3, R4, R5 | The unassigned circular RNA set; DmlaVdlRNA1; CCAV | not stated: none of the three records cites a source | the records |
| M1, M2, M3 | Three families of self-cleaving ribozymes | not stated: each record is of a structure found in many genomes and says nothing of what copies it | the records |
| C1 | *Parakaryon myojinensis* | not stated: one specimen, and no copying shown | the record |

**The count.** Stated for ten of the 21, not stated for eleven. Of the ten, five are the laboratory records, and each of those is conditional on a polymerase put into a tube by an experimenter; five are natural, and each is conditional on a living cell, two of them on something further, a polymerase of their own or a second virus. **No record of the register replicates on conditions that do not already contain life or its enzymes.** That was known of each; it had not been set in one column.

**Whether a rate of entry into such a condition has been measured.** For one record: the yeast prion, whose appearance is measured in its source at "5.8 x 10(-7) per generation", a rate with a denominator, of a heritable state arising inside a lineage that exists. For no replicon of the register is such a rate held here; this question's next step asks whether one exists anywhere.

**What it does not do.** It adds no field to the register: a field changes the shape of 21 records and is a pass of its own. And eleven cells are empty because nothing held states the condition, which for the viroids in particular is a fact about what has been read here.

#### The full text of the plasmid paper, tried and not reached (version 5.151.1)

`miller1995` is the case Section 4.3 calls its sharpest, and it was held as a search extract. Its abstract was fetched from the Europe PMC open API on 2 December 2026 and is kept in `sources/abstracts/miller1995-2026-12-02.json`. It says what the section says: "Missense mutations in the plasmid-encoded RepA protein or mutation of the Escherichia coli topoisomerase I gene enable autonomous replication of a 310-bp pSC101 DNA fragment that contains only the actual replication origin plus binding sites for RepA and the host-encoded DnaA protein." And its conclusion: "the sequence requirements for replication of pSC101 are conditional rather than absolute, compel reassessment of the definition of a core replicon".

The full text is listed as free (PubMed Central, PMC177259) and was not reached. Six routes were tried on 2 December 2026 with an automated client:

| Route | What came back |
| --- | --- |
| Europe PMC, the file it lists as free | 403 |
| Europe PMC, the full text as XML | an error of the service, 500 |
| NCBI E-utilities, the article as XML | the abstract only: the article is a scan |
| PubMed Central, the file of the scan | a page that waits for a browser |
| The journal's own address | 403 |
| The open-access service of PubMed Central | 404: the article is free and not in the open-access set |

A person with a browser can open it. What the step still wants from it is what the abstract does not give: how replication of the fragment was shown, and what was done to exclude a copy of the whole plasmid.

### Q-030 · Should what was never done be a kind of record, and what else is the structure failing to hold?

**Status:** answered · **Needs:** author, data · **Threads:** T-13

#### The question

This repository records what it asserts (`claims/`), what it does not know (`questions/`), what it decided (`decisions/`), what it might think (`conjectures/`) and what it holds (`register/`). **It does not record what it tried.**

An attempt is a different object from a claim and from a question. It has an outcome that is neither a fact nor an uncertainty: never made, blocked, completed with insufficient data, completed. ~~The first paragraph of~~ The section "The rule that matters most" of `CLAUDE.md` (corrected in version 5.4.5) describes two occasions when this project lost work, and both were attempts that went unrecorded — a plan abandoned without a note, and two analyses that sat unperformed for three revisions while the register grew. Nothing in the structure prevents a third, and the rule written instead ("write the unresolved thing down") depends on remembering to apply it.

#### What the measurement found

Taken in version 4.6 by reading the fields and sections of every kind.

**The negative record exists, in at least five formats, in no kind.** Section 4.2 holds a table of rates never measured. Q-021 holds the retrieval routes that failed. Section 23 holds the analyses that were run and what they cost. `TODO.md` holds `[work]`, `[decide]` and `[blocked]`. Questions hold unchecked steps. Commit messages hold the rest. A dozen distinct items of effort not made or not completed are spread across those, and none can be counted, queried or checked.

**The 81 clues carry no falsifier.** Their sections are *What was observed*, *How it reads under the hypothesis*, *The standard explanation* and *Grade*. The 21 register records each carry a *Kill criterion*. So the entities whose descent is undemonstrated state what would retire them, and the clues that carry the argument state nothing — the paper's own discipline applied to its annex and not to its evidence.

**The 14 threads record what they argue and not what would end them.** ~~The first form of this finding said the threads have no bodies at all; that was wrong, and it was wrong because the measurement counted `##` sections and reported bodies.~~ Each thread has between 106 and 294 characters: a title, one line of what the line argues, and what it carries. What none has is a **falsifier or a rationale for its status** — a thread is defined in `CLAUDE.md` as a line of argument "able to die without taking the hypothesis with it", and of the two carrying a status other than open, both explain that status in a sentence while none of the twelve open ones records what would close or end it. The correction is kept here because a measurement that reported the wrong field is the same class of defect as the rest of this question.

#### What a kind would have to do to be worth adding

Not a to-do list. `TODO.md` is already that, and a second one would be the two-parsers defect in another form. An attempt record earns its place only if it does what `TODO.md` cannot:

- **Connect the gap to the argument.** Which claim, question or conclusion rests on an attempt that never completed. That makes it checkable: a clue at certainty A whose supporting attempt is incomplete is a defect the validator can refuse, exactly as it now refuses a level 4 record with no source.
- **Give the project a denominator for its own effort.** This paper demands effective exposure of everyone else — the detection probability required by published searches runs from 5.5 to 219 against a maximum of 1 — and has never stated its own. How many routes were tried, how much was read, how many queries. That is Line 13 turned on us again, which is where `life levels` and `life provenance` came from.
- **Serve as the preregistration ledger.** An attempt recorded *before* it runs, with its expected reading and its date, is a preregistration. That folds a standing `[decide]` item into the structure instead of adding one.

#### Where it stands

**Answered in version 5.137, and the answer cost the paper the grades of five of its clues.** The question had three parts. *Should what was never done be a kind of record?* No: decided in version 5.61, and since version 5.98 the scattered negative record is gathered in one generated view, `EVIDENCE_GAPS.md` (decision D-0036), which is a view and not a kind. *The fourteen threads* said what they argue and not what would end them; each says it since version 5.135 (D-0040). *The 81 clues* carried no falsifier; each carries one since version 5.136 (D-0041), and when the grades were set against them five clues went from partly discriminating to not at all, so that the count is 8, 39 and 34 where it was 8, 44 and 29.

What is left is work, and is in `TODO.md`. The sections are counted and are set in no table of the paper. The clues graded 1 have not been read against the grade's own condition, beyond the eight this question reached. And every ender was written by the party it binds, after the argument was made, which only a reader from outside can mend.

#### What would close it

A decision, because a new kind is a reformulation of the structure and not a piece of work. Three alternatives, with costs:

| | Do nothing | Fields on existing kinds | A new kind `attempts/` |
| --- | --- | --- | --- |
| Cost | none | small: a falsifier section on claims, bodies on threads | a seventh kind, its schema, its checks, its backfill of about a dozen known items |
| What it buys | nothing; the rule stays a habit | the two gaps inside existing kinds close | the negative record becomes countable, checkable and queryable, and preregistration comes free |
| What it risks | a third loss of the kind already suffered twice | leaves the scattered negative record scattered | a second to-do list that duplicates `TODO.md`, if the connection to the argument is not enforced |

#### Steps

- [x] [decide] Which of the three, and if the third, whether `attempts/` is the right name for it (version 5.61: the first, do nothing; the three obligations of `CLAUDE.md` stand in place of a kind)
- [x] A falsifier for each of the 81 clues, or a stated reason why a clue needs none (version 5.136, decision D-0041: a section *What would end it* in each clue; 15 of the 81 say they have no weight to lose)
- [x] A falsifier and a status rationale for each of the 14 threads; they already record what they argue (version 5.135, decision D-0040: a section *What would end it* in each thread, with where the records stand against it)
- [x] If a kind is added: the backfill, beginning with the dozen items already identifiable from the prose (no kind is added, by the decision of version 5.61 recorded two steps above, so this step has nothing to do; marked in version 5.136)
- [x] If a kind is added: the check that refuses a high-certainty claim resting on an incomplete attempt (no kind is added; marked in version 5.136)
- [ ] The grades of the clues set against what would end them: each clue whose section says it ends on its own standard explanation, or has no weight to lose, regraded or left as it is with the reason given (named in version 5.136; done in version 5.137: 24 such clues, 16 of them at 0 already, five regraded from 1 to 0, three left with the reason)

#### Caveat

The gap is real and the remedy is not obviously worth its cost. This project's surface area has grown faster than its evidence for ten versions: twenty-three decisions, thirty questions (counts as of version 4.6), nothing established. A seventh kind adds surface. The argument for it is that the two losses it would prevent have both already happened, and that neither was found by us.

#### Note

Raised in version 4.6, after the author asked what happens if the structure fails to record what was never done or what returned incomplete data. The measurement above was made in answer. Its first form overstated one finding — the threads were reported as having no bodies, because the measurement counted sections and reported bodies — and the correction is in place above rather than removed.

#### Decided in version 5.61: no kind of record for what was never done

The author decided on 1 December 2026 that what was never done does **not** become a kind of record. The three obligations of `CLAUDE.md` stand in its place: an attempt not made is recorded where the thing it would have established is claimed; an attempt that failed to complete records how it failed and what would complete it; a prediction is written down before it is looked at, with its date. The cost, which the question set out and the author accepted, is that nothing structural prevents a third loss of the kind already suffered twice. **The question stays open for its other half:** the 81 clues carry no falsifier and the twelve open threads record nothing about what would end them, and the steps for those two stand.

#### Version 5.98: what is lacking is now listed in one place, and is still not a kind

On 2 December 2026 the author asked for a file listing the evidence and the studies that are lacking and every way in which the studies that exist may have been inexact. It is `EVIDENCE_GAPS.md`, generated at every build (decision D-0036).

**What it does for this question.** The scattered negative record is gathered into one view: the open steps of every question by what each needs, the sources not read in full, the statements not found in their sources, and a count, computed and not typed, of which kinds of record say what would end them. The two gaps inside existing kinds that this question measured are now printed at every build: no clue and no thread says what would end it.

**What it does not do.** The decision of version 5.61 stands: what was never done is still not a kind of record. The file is a view. It does not tie a gap to the claim that rests on it, so the validator still cannot refuse a high grade on an attempt never completed. It gives no denominator for this project's own effort. It is no ledger of predictions. Those are the three things this question asked of a kind, and none is met.

**One list in it is kept by hand,** `manuscript/PRECISION.json`: 80 ways a result can be inexact, of which 25 were never looked for across the paper's sources. That is the risk this question named when it warned against a second list beside `TODO.md`. It is held to the records by one thing only: every case it says was met here quotes words that must stand in the file it names.

#### Version 5.137: the grades set against what would end the clues

The last step of this question. Version 5.136 wrote, for each clue, what would end it, and left every grade as it was. Twenty-four of the 81 sections say that the clue has no weight to lose (15), or that it has ended already: on its own standard explanation, by its own design, or because it cannot reach what it was entered for (9).

**The rule of this pass.** The paper's own table, in Section 1.5, gives the grade of 1 to a clue of which "Both views predict it, but they predict different further consequences, named in the clue.", and the grade of 0 to one that "establishes that something is possible, nothing more". A grade moved here only where two things hold: the clue names no further consequence on which the two views differ, and what settles its ender is a sentence of a source read or of the paper itself, now quoted in the clue. A standard explanation taken at its word moved nothing.

| Clues | Grade | Outcome |
| --- | --- | --- |
| 1.1, 2.5, 2.6, 3.7, 4.6, 4.8, 5.1, 5.5, 5.7, 7.4, 8.3, 8.4, 8.7, 8.8, 11.7, 12.6 | 0 already | Nothing to change: the grade and the section agree |
| 6.3 | A1 to A0 | The search it reports was for one gene, the polymerase of the RNA viruses, on its abstract; what it found could not have been anything that cannot be placed |
| 7.5 | A1 to A0 | Its source, read in full for this pass, takes every donor to be a branch of the same tree, and analyses gene families the group shares; a donor it can see is a relative on either view |
| 7.7 | B1 to B0 | A calculation of what is compatible, which Section 2.5 itself uses to say that one tree is "equally expected" |
| 8.1 | B1 to B0 | Both birds came of a population that survived, on the source's own account |
| 8.5 | A1 to A0 | The lineages are cancers, on the source's own count; that they form is not in dispute on either view |
| 4.1 | A1, left | It names the consequence: whether a realm's founding genes come from cells and older replicators. Nothing read settles that, and the clue's own statement that no ancestry is established between realms was not found in the list read |
| 4.4 | A1, left | That every variant derives from the standard code is the clue's standard explanation, and no sentence of a source read was set against it. It names a consequence, that leaving the code isolates, and whether the two views differ on it was not settled |
| 4.10 | A1, left | It names the consequence: whether the replicator is as young as its particle. The abstract read dates neither |

**The count.** By discriminating power the 81 clues stand at 8, 39 and 34, where they stood at 8, 44 and 29. Five clues held the grade of partly discriminating while naming no consequence on which the two views differ; the grades were the authors', and so is this correction of them.

**What the source of clue 7.5 holds that the clue does not.** It is open, and was read through except for its appendix. It calls its analysis of the 36 genomes "a preliminary analysis" and says that "the accuracy of our method to infer correct reconciliations and gene topologies has not been assessed". The clue stands at certainty A, which this pass did not look at.

**What this pass found and did not do.**

- The condition *named in the clue* was applied to eight clues. The other 36 graded 1, and the eight graded 2, have not been read against it.
- Nine more sections say that their clue bears on something other than a beginning whichever way its ender falls: 6.5, 8.2, 8.6, 8.9, 9.2, 11.2, 11.5, 11.6 and 12.3. Their grades were not touched, because the step named two kinds of section and these are a third. Clue 6.5 is one of the eight at the highest grade.
- Line 8 now has six of its nine clues at 0. Whether that meets the line's own ender is a decision of its own (D-0040).

All three are entered in `TODO.md`.

**The forecast of 1 December for this question** had two branches at one half each: that a falsifier *can be written for at least three quarters of the 81 clues*, and that *more than a quarter have none that present data could meet*. The sections as written, sorted by this project in the same sitting that wrote them:

| What the section names | Clues | Count |
| --- | --- | --- |
| No finding at all | 2.6, 5.5, 7.4, 7.5, 7.7, 8.2, 8.3, 8.4, 8.7, 8.8, 11.7, 12.6 | 12 |
| A finding the section says has been made | 2.5, 3.7, 4.4, 4.10, 6.3, 8.1, 8.5 | 7 |
| A finding that data or texts now public could give | 1.6, 3.1, 3.2, 3.3, 3.4, 3.5, 4.1, 4.2, 4.3, 4.5, 4.6, 4.7, 4.9, 5.1, 5.6, 5.7, 6.2, 6.5, 6.6, 7.1, 7.2, 7.3, 7.6, 8.6, 10.3, 10.4, 10.5, 11.1, 11.2, 11.5, 11.6, 12.1, 12.2, 12.3, 12.4, 12.7 | 36 |
| A finding that needs a new experiment, sample or measurement | 1.1, 1.2, 1.3, 1.4, 1.5, 2.1, 2.2, 2.3, 2.4, 3.6, 4.8, 5.2, 5.3, 5.4, 6.1, 6.4, 8.9, 9.1, 9.2, 10.1, 10.2, 10.6, 10.7, 11.3, 11.4, 12.5 | 26 |

A finding is named for 69 of the 81, which is more than three quarters. One that present data could give, or have given, is named for 43, which is not. **38 of the 81 have none that present data could meet**, which is more than a quarter: the second branch came. The first is scored as not having come, because the two were written as alternatives; under its looser reading it came too, and at one half each the score is the same either way.

#### Version 5.142: every clue graded above 0, read against the condition of its grade

Version 5.137 applied the condition to eight clues and entered the rest as work. This is the rest: the 39 clues graded 1 and the 8 graded 2, each read against the sentence the paper's own table gives for its grade. **This pass marks. No grade is moved by it.**

The marks are this project's, made in one sitting by the party that wrote the clues, after all of their texts had been seen. Each quotation is the clue's own words and was compared with the clue by script. *Named* means the clue's text holds words for something that would be found differently on the two views; it does not mean the thing has been looked for.

**Grade 1.** The table's sentence: "Both views predict it, but they predict different further consequences, named in the clue."

| Clue | Grade | Mark | The words that name it, or why none was found |
| --- | --- | --- | --- |
| 3.1 | A1 | named | "so the system depends on a cell" |
| 3.2 | A1 | **not named** | both readings are of where prions are found, and nothing is named that would be observed differently |
| 3.4 | B1 | named | "Reduced relatives of RNA bacteriophages." |
| 3.5 | A1 | named | "An old co-evolution of viruses and subviral elements." |
| 3.6 | B1 | named | "No clade has been dated" |
| 4.1 | A1 | named | "Viruses arose many times from genes of cells and of older replicators." |
| 4.2 | A1 | named | "The genes descend from replicators older than LUCA, not from recent origins." |
| 4.4 | A1 | named | "leaving it isolates" |
| 4.5 | A1 | named | "Mobile elements assembled from host genes." |
| 4.9 | A1 | named | "New genes born from the virus's own non-coding DNA" |
| 4.10 | A1 | named | "it dates the particle, not the replicator" |
| 5.2 | A1 | named | "hostile to any chemistry of this kind, not only to cells" |
| 5.4 | A1 | **not named** | its reading is a figure of speech, a well-stocked pond, and nothing is named that would follow from it |
| 6.2 | A1 | named | "Technical limits, now overcome." |
| 6.4 | B1 | named | "no harmless equivalent outside cells is known" |
| 6.6 | C1 | named | "objects outside the framework are deposited without its metadata or not deposited, so the archives under-represent them" |
| 7.2 | A1 | named | "Fast early evolution from a single origin." |
| 7.3 | B1 | named | "Viruses evolved from early cellular genes." |
| 7.6 | B1 | named | "shared protein sequences still point to common descent" |
| 8.2 | A1 | **not named** | the recurrence is inside one genealogy on both readings |
| 8.6 | B1 | **not named** | both readings say that form is not kinship |
| 8.9 | A1 | **not named** | the consequence it names, a ceiling, is not one the two views differ on |
| 9.2 | A1 | named | "no serious alternative placement exists for any of them" |
| 10.3 | B1 | named | "the figure is the age of the sampled diversity, not of the lineage" |
| 10.4 | A1 | named | "Purifying selection and saturation slow the apparent rate over long times" |
| 10.5 | A1 | named | "Viral sequences preserved in host genomes confirm great age for some families independently." |
| 10.6 | B1 | named | "The same data fit a young lineage that spread recently." |
| 10.7 | B1 | named | "may be persistence, or it may be return" |
| 11.1 | A1 | named | "components and parasites of cells, not separate origins" |
| 11.2 | A1 | named | "simple by necessity rather than by youth or by reduction" |
| 11.3 | C1 | named | "Further types may yet be found" |
| 11.4 | B1 | named | "real networks with covalent chemistry may do better" |
| 11.5 | A1 | **not named** | its standard explanation grants the observation and adds only that it says nothing about origins |
| 11.6 | A1 | **not named** | both readings accept that slow life changes little |
| 12.1 | A1 | **not named** | both readings say the motif is found repeatedly |
| 12.2 | A1 | named | "inheritance from a shared subviral ancestor too distant to detect" |
| 12.3 | A1 | **not named** | its standard explanation says the property applies equally within one lineage |
| 12.4 | A1 | **not named** | the two readings differ on an inference and not on anything to be observed |
| 12.5 | C1 | **not named** | its standard explanation disputes the observation, which is a matter of certainty and not of power |

**Grade 2.** The table's sentence: "The standard view does not predict this observation, or predicts it only with an added assumption." The words quoted are the added assumption, as the clue states it.

| Clue | Grade | Mark | The assumption, or why the condition is not met |
| --- | --- | --- | --- |
| 3.3 | A2 | met | "ancestry lost to divergence" |
| 4.3 | A2 | met | "a common ancestor with an RNA or mixed genome" |
| 6.1 | A2 | **not met** | the observation is a fact about an instrument, which both views expect, and its standard explanation adds no assumption |
| 6.5 | A2 | **not met** | the observation is the result of a design, which both views expect, and its standard explanation adds no assumption |
| 7.1 | A2 | met | "This is an assumption the data do not test." |
| 9.1 | C2 | met | "An unusual prokaryote or a degenerate eukaryote." |
| 10.1 | A2 | met | "Structure is conserved by selection even when sequence is not" |
| 10.2 | A2 | met | "Rates were assumed from eukaryotes or from geological events" |

**The count.** Of the 39 clues graded 1, 28 name a further consequence and 11 do not. Of the 8 graded 2, 6 state the assumption the standard view has to add and 2 do not: both of those are facts about a method or a design, which the standard view expects as much as this paper does.

**What it does not settle.** For clue 4.4 the consequence is named and whether the two views differ on it was left unsettled in version 5.137. For clue 10.2 the assumption is in the observation and not in the standard explanation. And a clue marked *not named* could be cured by a rewording that names what it has in mind, which would be a reformulation and not a regrading; so a mark here is a debt, and which way it is paid is for the next pass, clue by clue.

#### Version 5.143: seven grades moved on the marks of version 5.142

**The rule of this pass.** A grade is moved only where two things already stood in the record before the pass: the clue was marked in version 5.142 as not meeting the condition of its grade, and its own section on what would end it, written in version 5.136, says that it bears on something other than a beginning. Where only the first holds the clue is left, because a rewording that names what it has in mind could cure it, and that is a reformulation.

| Clue | Grade | What its own section says |
| --- | --- | --- |
| 6.5 | A2 to A1 | "It is an engineered case and bears on invisibility only." |
| 8.2 | A1 to A0 | "It ends as a clue for beginnings unless a recurrence of a hereditary system, and not of a trait inside one genealogy, is shown." |
| 8.6 | B1 to B0 | "Either way it shows that form is not kinship inside one tree, and nothing about beginnings." |
| 8.9 | A1 to A0 | "It bears on the last rung only." |
| 11.5 | A1 to A0 | "It says nothing about origins, as its standard explanation notes." |
| 11.6 | A1 to A0 | "It says only that stillness does not date." |
| 12.3 | A1 to A0 | "It is a property of folding that holds inside one lineage as well." |

**Left, with the mark standing:** clues 3.2, 5.4, 12.1, 12.4 and 12.5 at grade 1, and clue 6.1 at grade 2. None of their sections says the clue bears on something other than a beginning. They hold grades whose condition their text does not meet, and that is owed either to a rewording or to the second reader.

**The count.** By discriminating power the 81 clues stand at 7, 34 and 40, where they stood at 8, 39 and 34. Of the seven at the highest grade six are of certainty A and one of C.

**Line 8.** With clues 8.2, 8.6 and 8.9 at 0, all nine clues of Line 8 stand at 0. Decision D-0042 takes what follows from the line's own ender: it is kept as an analogy and is no longer counted as evidence.

#### Version 5.146: the six that version 5.143 had left

Version 5.143 moved seven grades and left six clues marked, giving as its reason that *a rewording that names what it has in mind could cure it, and that is a reformulation*. **That reason was wrong for this repository.** Its conventions say that a claim changes status and grade, not statement: a clue is not reworded to earn a grade its text does not carry. So the mark of version 5.142 is paid by the grade, and the six are moved.

| Clue | Grade | Why, from the mark of version 5.142 |
| --- | --- | --- |
| 3.2 | A1 to A0 | Both of its readings are of where prions are found, inside organisms on either, and it names nothing that would be observed differently on the two views |
| 5.4 | A1 to A0 | Its reading is a figure of speech, a well-stocked pond, and it names nothing that would follow from it and be observed |
| 6.1 | A2 to A1 | The observation is a fact about a method, which the standard view expects as much as this paper does, and the clue's standard explanation adds no assumption. What the two views do differ on is named in the clue, whether kinds that the method cannot see exist |
| 12.1 | A1 to A0 | Both of its readings say that the motif is found repeatedly; it establishes that a short motif can be found again from random sequence, and by the paper's own table a clue that "establishes that something is possible, nothing more" is of this grade |
| 12.4 | A1 to A0 | Its two readings differ on an inference, whether a shared start gives a shared outcome, and not on anything to be observed; the making of these compounds without life is expected on either view, as it is for clue 1.1 |
| 12.5 | C1 to C0 | Its standard explanation disputes the observation, which is a matter of certainty and is in its certainty of C; no further consequence on which the two views differ is named |

**The count.** By discriminating power the 81 clues stand at 6, 30 and 45, where they stood at 7, 34 and 40. Of the six at the highest grade five are of certainty A and one of C. No clue marked in version 5.142 now holds the grade it was marked at.

**What it does to the list of Section 19.1.** Three of *the seven clues that carry most weight* no longer hold the grade they held when that list was written: 6.5 and 6.1 are now partly discriminating and 12.1 not at all. The list is kept as written, with a note under it.

**What this is not.** A second grading. Eighteen grades have been moved, in versions 5.137, 5.143 and 5.146, by the party that wrote them, each against a sentence of the paper's own table or of its own records. A reader from outside, grading blind, has still not been asked.

### Q-031 · On a soda lake shore watched through one re-flooding, does a boundary form around matter that was already there?

**Status:** proposed · **Needs:** field, author · **Threads:** T-01, T-02

#### The question

Watch one fixed patch of the shore of Last Chance Lake, British Columbia, beginning **before** it is re-wetted, through the re-flooding of the salt crust, and through the subsequent re-concentration of the water. Site LC4 first, LC2 in parallel, neighbouring Goodenough Lake as a reference with a well-described active biosphere.

The first thing to decide is not whether a structure is present. It is **whether a boundary formed around matter that was already dispersed there, or whether a ready-made object drifted into the field of view or was released from the sediment.**

#### Why this site, and what is already measured

The swing has been captured geochemically. From the depositors' own sheets, re-read with cell references and checksums recorded in the analysis:

| Site, samples | September 2022 | Salinity, g/l | Phosphate, mmol/l | Chloride, mmol/l |
| --- | --- | ---: | ---: | ---: |
| LC4 · C039 → C044 | 15 → 16 | 321.54 → 163.23 | 21.11 → 5.11 | 879.69 → 249.06 |
| LC2 · C028 → C046 | 12 → 16 | 458.88 → 97.87 | 20.16 → 3.16 | 1747.14 → 134.95 |

**Simple dilution does not explain it.** The phosphate-to-chloride ratio rose about 2.03 times at LC2 and fell to 0.86 of its starting value at LC4; diluting one parcel with water free of both ions would preserve the ratio. So fresh inflow, exchange with sediment and crust, and brine inhomogeneity all have to be accounted for, and two samples cannot apportion them. Even the post-rain readings, about 98 and 163 g/l, are strongly saline.

**And the moment of change is missing from the archive.** The public sensor sheet holds 2,942 readings, but from only 13 series over nine days across both lakes, and **every September reading in it is from Goodenough.** For Last Chance we have the change between samplings and no image of one structure before, during and after its formation. Daily sampling can miss the whole transition.

#### What would be concluded at each level, and what the next step decides

| What is recorded, same place and time | The furthest justified conclusion | What the next stage settles |
| --- | --- | --- |
| A boundary forming around previously dispersed matter, with chemistry and inflow measured | local self-organisation | organic or mineral? an aggregate, or a vesicle already present that became visible again on dilution? |
| Material turns over, the system recovers a measurable property, and its earlier state predicts the outcome under shared conditions | a candidate for chemical memory | adsorption, release from sediment, slowed decay, or an ordinary bistable system? |
| Physically separate units appear, and differences between two parental variants predict differences in their offspring under similar surroundings despite material turnover | a candidate for transmitted organisation | did the units arise in the system? could an existing cell, a fragment of one, a shed vesicle or an older lineage have supplied ready-made organisation? |
| One documented history holds a precursor, a first acquisition of transmissibility, and further units, with positive evidence of where the mechanism came from and the risks of prior presence and import estimated | a candidate for a contemporary natural beginning in a stated setting | independent verification and repetition; the stronger claim about matter independent of the biosphere needs separate data on sources |

#### The pilot, and the first decision

1. **Calibrate before travelling.** A blinded set of recordings of known phenomena: mixing and mineral precipitation, decay and reappearance of vesicles, passive transport of material, and a positive pattern for a membrane forming. Raw FTIR and mineral diffraction data from this lake are published and serve as local comparison material. **A positive membrane pattern does not calibrate the detection of an independent beginning.**
2. **Start recording before re-flooding.** The same fixed fields at LC4 and LC2, with rainfall or groundwater inflow, sediment, crust and nearby water outside the changing zone documented in parallel. Record movement of objects across the field boundary, the image, the spatial composition and the water chemistry. **Leave the natural arm unamended**; calibration with known components goes on separate material.
3. **Account for the sources of the signal before anything else.** Compare against inflow, sediment and local biological material, including particles released from the crust and cells returning to activity on wetting. Labelling fresh material would also label the metabolism of an existing cell. Goodenough gives a reference with a described active biosphere, but the lakes differ in hydrology and chemistry too, so a difference between them cannot be attributed to biology alone.
4. **Raise a candidacy only after the alternatives have been tested on new events.** How well do mixing, sediment, vesicles of known biology and bistable kinetics predict the outcome on a held-out episode? And **a pre-chosen run of high readings of any length can precede the collapse of a state** (`sources/audit/pamiec-chemiczna-prog-transferu-2026-11-30.md`), so the rate of recovery and the provenance of variants matter and the length of the run does not.

**The decision after the pilot.** If local compounds form no detectable boundary even at the largest dilution recorded, and the sensitivity of the measurement has been demonstrated, the next site for this mechanism is the cyclically wetted spring shore at Tikitere, New Zealand. **If structures appear but their provenance is lost, a new lake repeats the same problem** and improving the tracking at Last Chance is worth more.

#### The denominator, which this project has never had for a field search

The natural denominator is the **number of independent re-flooding episodes watched from before they began**, with the area and the time stated. Image fields from one rainfall are nested inside one event and are not independent.

If a transition occurs with probability *p* per episode and the chance of recognising it is *q*, the probability of zero in *n* independent episodes is (1 − *pq*)^*n*. At a conservative *q* = 0.5, **59 episodes without a hit are needed for the one-sided 95 percent bound on *p* to fall below 0.10**; at 30 episodes it is still 0.19. Reproduced independently in version 4.7.

For a class whose detectability is unknown, those numbers set no bound at all — which is the same limitation Q-026 records for every published search.

#### Steps

- [ ] [decide] Whether a field observation is in this project's scope at all; it needs travel, equipment and a season
- [ ] The blinded calibration set assembled, and the sensitivity of each read-out attributed to the phenomenon it detects
- [ ] The calibration set to hold, as the negative for shape, mineral assemblies of living form made from natural alkaline silica-rich water with nothing living in the making (`garciaruiz2017`, named by the assessment of 1 December 2026 and read here as an abstract; added in version 5.23)
- [ ] Local boundary-forming compounds and their concentration on the observed surface measured — **both quantities together**, before the site is credited with any particular capacity
- [ ] One re-flooding episode recorded from before it began
- [ ] The held-out episode, with the simple-process models fitted on independent data

#### Caveat

This question concerns **boundaries, not heredity.** A boundary forming around dispersed matter is not a hereditary system, and the ladder above says so at every rung: only the transmission of a difference between separate units makes a candidate, and even then where the capacity to transmit came from is a further question. Under the four meanings of *new* in Section 1.4, nothing in this question reaches the fourth without that further evidence.

Nor is there any ground to call this site the likeliest place on Earth for a beginning. What distinguishes it is that the **start of a process can be caught there**, the water chemistry before the event is known, and the alternatives can be checked.

#### Note

Raised in version 4.7 from a commissioned analysis kept at `analysis/gdzie-szukac-poczatku-2026-11-30.md`, which searched 260 research files, the bibliography and the chemical-memory branch, and **found no documented natural history from a precursor to the transmission of a new trait** — consistent with Section 19.2 and reached independently.

### Q-032 · Has any single particle or microgel been watched keeping an activity while its active material was replaced?

**Status:** proposed · **Needs:** data · **Threads:** T-02, T-11

#### The question

Find published measurements of **one** mineral particle, one microgel or one surface layer whose catalytic or other activity was followed **while the material carrying that activity was exchanged.** Not an ensemble average, and not a composition measured before and after: a single object, tracked.

The case this project needs is narrower than that and should be stated first, because it is what would make the answer interesting: **new active material enters the object, and its later activity still depends on the object's earlier history even after the conditions have been equalised.**

#### Why it is worth asking

It arose from ~~the closure of Q-028~~ the end of the Q-028 trace (Q-028 is answered with steps open, not closed; corrected in version 5.4.5). With the public archive unable to supply the ancestry of an individual strand, the next place to look for *organisation surviving the turnover of its material* is not a nucleic acid at all.

There is a concrete precedent, and it is why this is a question rather than a hope. In a cobalt catalyst, the active layer **lost its labelled cobalt and, when the voltage was restored, recovered its own atoms** — the object's composition turned over while something about the object persisted and determined what came back.

That is the shape of the thing the project has been calling chemical memory, in a system with no heredity in it and no biology to confound the reading. The functional-memory branch supplies the formal model: a bistable state can survive the replacement of almost all its material, and a pre-chosen run of high readings of any length can precede its collapse (`sources/audit/pamiec-chemiczna-prog-transferu-2026-11-30.md`).

#### What an answer would and would not establish

| If found | The furthest justified conclusion | What it would not reach |
| --- | --- | --- |
| One object's activity tracked through partial material exchange | the activity is a property of the organisation rather than of the particular atoms | nothing about heredity: there is one object and no offspring |
| The object's earlier history predicts its later activity under conditions equalised with a control | **a candidate for chemical memory, before and independent of any hereditary system** | still no transmission: a memory is not an inheritance until a second object gets it |
| Two objects with different histories give rise to separate objects whose differences follow their parents' | transmitted organisation in a non-biological system | where the capacity to transmit came from, which is the same further question as everywhere else in this paper |

So the honest statement of what this question is for: it looks for the **rung below heredity**, in a place where biology cannot be the explanation. The main paper's hypothesis needs a rung above.

#### What would close it

- A published single-object time series with activity and composition measured together, and the exchange of material demonstrated rather than assumed.
- Or the recorded absence of one, with the queries used to look for it.

Either answer bears on Q-029, which asks what distinguishes a beginning from the permitting of a capacity that already existed. A non-biological object that keeps an organisation through material turnover is the cleanest test case that question could have, because nothing in it can be a lineage.

#### Steps

- [ ] A literature pass for single-particle and single-microgel activity tracked across material exchange, with the queries recorded
- [ ] The cobalt-catalyst result obtained in full and its claim stated in the authors' words rather than at second hand
- [ ] For any candidate: whether the earlier history predicts later activity under equalised conditions, or only under the conditions that produced it
- [ ] The outcome written into Q-029's criterion, or the absence recorded with its queries

#### Caveat

Both findings quoted above are **at second hand**: the cobalt result from another agent's report, and the model from a branch audit that this repository has still not integrated. Nothing in this question has been read in full here, and the first step is to fix that rather than to build on it.

And an object that keeps an activity through material exchange is a long way from the paper's claim. Adsorption, slow release, a sustained gradient and an ordinary bistable system all produce the same appearance, which is what the second rung of the table above has to exclude.

#### Note

Raised in version 4.9 from the direction proposed when the Q-028 trace was closed. It is the first question in this project to look **below** heredity rather than at it, which is a change of level and not of subject.

#### Added in version 5.48: the definition bridge, and the quantity that separates maintenance from lineage

An outside conversation of 1 December 2026 (`sources/audit/outside-chat-2026-12-01-prereproductive.md`) put to this repository an idea of the author's: that there may be systems at a stage the classification files as non-living because it presumes reproduction, an intermediate stage whose members did not manage to reproduce. **In the axis of D-0030 that is steps one and two documented and step three not**, and the working hypothesis of FM-005 already says it of a chemical organisation, that it "might function for a time without observed multiplication of whole units". What the conversation adds to this question is three things.

1. **A definitional bridge, narrowed.** The autopoiesis tradition takes self-production, and not reproduction, as the mark of minimal life, which would let a maintained object with no lineage be called alive. The abstracts held say of that tradition that it is "not a theory about the origin of life" (`luisi2003`) and that autopoiesis "alone is only a necessary, but not sufficient, condition for life" (`bitbol2004`); the papers of 2016 and 2022 the conversation names were not found. So the bridge is an argument to be made, and a measurement here does not depend on it: this question asks whether an object keeps an activity while its material is replaced, and does not need to decide what to call it.
2. **An observable.** What separates an object that maintains itself from one that is a lineage is how long it lasts. **The time for which an object keeps its organisation under turnover, as a distribution that includes the objects that did not keep it,** is the one quantity that serves for both, and it is the same quantity that the first of Q-022's two inputs names ("a first lineage persisting a stated time"). A candidate found here with no such time recorded cannot be told from a transient.
3. **A design target.** The abstract of `ivan2026` names "a concrete dynamical signature to seek in experimental systems chemistry": compartmentalized autocatalytic networks that retain memory of past states while remaining able to switch under selection. That is the third step of this question, whether earlier history predicts later activity under equalised conditions, stated for a model and not yet looked for in an object.

**What this does not do.** It records no object and no result. It names a quantity and a target, and the pass that finds a gap does not fill it.

- [ ] For any candidate this question finds: the time for which it keeps its organisation under turnover, recorded as a distribution that includes the objects that did not keep it

### Q-033 · Is Line 11's mechanism incapacity or removal: do beginnings stall, or are they eaten before capacity is tested?

**Status:** open · **Needs:** data, author · **Threads:** T-11, T-08

#### The question

Line 11 says **most beginnings cannot evolve without limit**, and supports it with a mechanism: the error threshold, limited heredity, and the two known ways across the gap. That is a claim about **capacity** — a simple system is simple by necessity.

There is an alternative with the same prediction about what we see and a different prediction about what is there. **Most beginnings may be removed before their capacity is ever tested.** On that reading nothing about them is necessarily simple; they are eaten, degraded or recycled on a timescale shorter than the one evolution needs, and we observe the survivors.

The paper has never separated the two. Seven clues hang on Line 11 and none of them distinguishes a system that could not have become complex from one that did not get the chance.

#### Why it is not already answered by *C*

The rate model has the consumption term: *p = p₀(1 + S)(1 − C)*, where *C* is the probability that a product is consumed, outcompeted or diluted **before it propagates**. Darwin said as much in 1871, V2 is the variant built on it, and Section 24 item 16 records that the supply-and-predation effect has no established sign.

That term suppresses the rate at which a beginning would ever be **observed**. This question is about the term acting **afterwards**: a lineage that did propagate, and was then removed before it could go further. Those are different quantities with different consequences, and only the second is an alternative to Line 11's mechanism.

#### What it would cost if removal is the answer

**H0b changes.** The paper explains the single tree by saying only one beginning crossed the threshold of unlimited evolution. The alternative says only one **survived long enough to try.** On the second reading, Section 3's ladder and the error-load calculation of Section 3.3 — fifty published mutation-rate estimates for twenty-eight entities, the paper's most laborious piece of original compilation — explain something that does not need explaining. That is why this question needs the author as well as data: it bears on which half of the paper is load-bearing.

**And removal is the more testable of the two.** Loss rates can be measured. Capacity, in a system that no longer exists, cannot.

#### What the project already held and had not used

The audit of version 2.6 recorded three measured half-lives for a free RNA fraction — ribosomal RNA against microbial density, **5.72 hours in natural water, 18.71 diluted, 30.70 artificial** — and used them for the loss side of a curve in Section 25.2 and for nothing else. The same audit recorded that no half-life has ever been found for a free RNA fraction in natural sediment, and that absence still stands.

Those numbers answer a second question immediately, and `analysis/exposure.py` computes it: **they put a ceiling on the detection probability *q*** for any product that is not maintained, which is exactly what a newly competent molecule is before it propagates.

| Half-life | 1 hour | 24 hours | 7 days | 30 days |
| --- | ---: | ---: | ---: | ---: |
| 5.72 h, natural water | 0.886 | 0.0546 | 1.44 × 10⁻⁹ | 1.28 × 10⁻³⁸ |
| 18.71 h, diluted | 0.964 | 0.411 | 0.00198 | 2.6 × 10⁻¹² |
| 30.70 h, artificial | 0.978 | 0.582 | 0.0225 | 8.71 × 10⁻⁸ |

The required *q* for published searches ran from **5.5 to 219**, where 1 is the largest a probability can be. The **achievable** *q* in natural water is 0.055 at daily sampling and 1.4 × 10⁻⁹ at weekly. So the shortfall for an unmaintained product is about **4 × 10⁹**, not a factor of a few hundred — and this paper has already recorded that where *q* is zero for a class of systems, a search yields **no finite bound for that class at all.**

That is a sharper form of Q-026's result. The published searches do not fail because their volumes are small. For a transient product they could not have worked.

**The scope, stated before anyone over-reads it.** A replicating lineage is maintained against decay and is not bounded this way; the ceiling applies to a product that is not yet propagating. Which is the window the hypothesis most needs to see into, so the limitation is in the worst possible place rather than a technicality.

#### A second thing it explains, which the sequence horizon does not

The absence of precursors in the record is currently explained by Section 14.1: divergence erases the signal, with a horizon short enough that one old origin produces young-looking clades. That is a problem of **statistics**, and more or better sequencing is the remedy in principle.

Removal is a different mechanism for the same absence, and **no amount of sequencing fixes it.** A precursor that was eaten leaves no sequence to diverge. The two should not be argued as one, and the paper has.

#### What would close it

- A loss rate for an unmaintained nucleic acid in a setting where a beginning is proposed — sediment above all, where the project has recorded that no figure exists.
- A test that separates the two readings. The most promising: under incapacity, simple hereditary systems should be **abundant and persistent** wherever they can exist, because nothing removes them faster than they are made; under removal, their abundance should track the local loss rate rather than their own error load. Viroids and satellites are the available material.
- A statement of which reading Line 11 asserts, since at present it asserts the first and the evidence is compatible with both. That is the author's.

#### Steps

- [ ] A literature pass for loss rates of free nucleic acids in sediment and in biologically active water, with the queries recorded
- [ ] The three half-lives obtained at full-text level; they are currently held from an audit
- [ ] Abundance of the simplest replicons tested against local loss rate and against their own error load, as competing predictors
- [ ] [decide] Which reading Line 11 asserts, and what Section 3 is for if it is the second
- [ ] The *q* ceiling written into Q-026's statement of what a search can bound
- [ ] The slowest copying a setting allows, computed from its loss rate by `analysis/exposure.py` for the three half-lives held and for any the literature pass finds (added in version 5.23; the section of that version below)

#### Caveat

Both readings are probably true in part, and a result that only says so is worth little. What would be worth something is their relative size in one named setting, which is why the first step is a loss rate rather than an argument.

And the *q* ceiling is computed from three half-lives for **ribosomal** RNA, which is not the molecule of interest and sits inside a biologically active matrix that may not resemble the setting a beginning would occur in. They are the only measured figures this project has, which is the point, and also the reason not to build much on them.

#### Added in version 5.23: the same loss rate limits how rarely a thing can copy itself

From the assessment of seven claims kept as `sources/audit/assessment-2026-12-01-seven-claims.md`, which puts it in one sentence: the longer a system takes to reproduce, the longer it must preserve the organisation that reproduction needs.

The author's claim that some systems reproduce very rarely is therefore not free. A unit that is not maintained is lost at the rate of its setting, and a line of such units grows only if each leaves more than one copy before it is lost. If a unit waits a time *T* and then leaves *b* copies, and the half-life of an unmaintained unit there is *h*, the line persists only when *b* · 2^(−*T*/*h*) is greater than 1: the wait cannot be longer than *h* · log₂ *b*, which for a doubling is the half-life itself. Nothing has been computed from this yet; it is the step above.

**What it does to the claim.** Rare reproduction is open only in a setting whose loss is slower still, or for a unit that is maintained, which is to say already on the step of the axis after formation (D-0030). The three half-lives this project holds are 5.72 to 30.70 hours, for ribosomal RNA in water, and it holds none for sediment, for a mineral surface or for any other setting where slow copying could be proposed. So the gap is the one this question already names, a loss rate where a beginning is proposed, and it now carries a second consequence beside the ceiling on *q*.

**What it does not do.** It is no evidence that anything copies itself slowly anywhere. It says where such a thing could last long enough to be looked for.

#### Note

Raised in version 5.0 from the author's observation that something recorded as extinct may have been eaten before it could evolve further. Consumption was already in the rate model and in a variant; what was missing was the same term acting after propagation, and what it does to detectability.

#### Left open to the measurement, version 5.64

The author decided on 1 December 2026 to leave open whether Line 11 asserts incapacity or removal until it is measured. The paper says so already (Section 3, version 5.61): it does not choose between the two readings and says which depends on this question. The first measurement is a loss rate for sediment, for which no figure exists.

### Q-034 · Are prokaryotes and eukaryotes two rungs, and in which sense: a step of integration, or a different limit on heredity?

**Status:** open · **Needs:** data · **Threads:** T-07, T-08

#### The question

Raised by the author on 1 December 2026: prokaryotes and eukaryotes may be two different rungs of evolution. The word *rung* has two readings in this paper, and they give opposite answers.

**As a limit on heredity**, the ladder of Section 3: a system with a closed set of states, a system bounded by copying error, and a system whose set of states is open. On that ladder both kinds of cell stand on the same top rung, because both evolve without limit. The difference between them is not a rung.

**As a step of integration**, the third meaning of *new* in Section 1.4, "several partners form one reproducing organisation". On the standard account the eukaryotic cell is exactly that: an archaeal host and a bacterial partner that became the mitochondrion. In this sense it is a different rung, reached once and inside one lineage. It is a new unit and not a new beginning: the partners share genes and an ancestor with everything else.

#### What would close it

The author saying which reading is meant. If the first, the answer is already in Section 3 and the question closes as answered. If the second, it becomes a conjecture: that the transition to the eukaryotic cell is a case of the third meaning that this paper can study, because it is the best-documented instance of partners becoming one unit of reproduction.

#### Where it stands

Proposed, with no literature pass of its own. What the records already hold that bears on it, none of it read for this question:

- clue 8.3: organelles arising a second time (Paulinella's chromatophore, the nitrogen-fixing UCYN-A), which is the integration step observed again in living lineages;
- clue 9.1: Parakaryon myojinensis, one cell that fits neither plan;
- the atlas's case 19, Lokiarchaeum, "innovation within old lineage", and its control cases of obligate partnership, TM7x and Nanoarchaeum, all placed at `lineage` in the index of objects;
- clues 7.1 and 7.5 on what the common ancestor was and on transfers from lineages that left no other trace.

#### The author's answer, version 5.15

The author means integration: two lines that developed apart and became one unit, and not once only. That is the reading the records can work with. Clue 8.3 already holds two later cases of the same step, an organelle arising a second time and a nitrogen-fixing one arising in a marine alga, so *more such examples* is not a guess.

One limit has to be stated beside it. The two partners were separate lineages, not separate beginnings: both use the same genetic code and the same machinery to read it. So the question is now how often separately evolved lines merge into one reproducing unit, which is the third meaning of *new*, and no longer whether the two kinds of cell began apart.

#### Steps

- [x] [decide] The author states which reading of *rung* is meant. Answered on 1 December 2026: the second, integration, and wider than the one case. In the author's words, perhaps these were two separate beings that developed separately, or, as the better hypothesis, perhaps there were more such examples
- [x] If integration: state what an observation of the step would look like under the test of Section 4.3, and which of its four parts the organelle cases of clue 8.3 meet (version 5.148, from the abstracts: both reach the third meaning, both meet continuity best, neither meets the order of events)
- [ ] If integration: read the sources of clue 8.3 in full; they are held at abstract level only (tried in version 5.148 and not reached: one answers 403 to an automated client and is free to a browser, the other is by subscription)
- [ ] A literature pass for an integration followed through its taking-in within one series: a partnership from two free-living lines to a unit that divides as one, with the queries recorded (named in version 5.148)

#### Caveat

Under either reading this question concerns the second or third meaning of *new* and not the fourth. An integration of two existing lineages is a transition inside life; it cannot count toward the claim that life arises again from matter that was never alive.

#### The step of integration under the test of Section 4.3 (version 5.148)

A step of this question since the author's answer of version 5.15. It is done from Section 4.3 and from the abstracts of the two sources of clue 8.3, which is all of them that is held; their full texts were tried for this pass and not reached, and the routes are at the end.

**What an observation of the step would have to be.** The test asks four things of any claimed origin. For two lineages becoming one reproducing unit they read as follows.

1. *A trace of origin.* Material from before the unit existed holds a recognisable precursor of each partner: the partner that was taken in, living free, and the host line without it.
2. *The order of events.* The free-living partner and the later unit are linked within one experiment or one series of samples: the taking-in is watched, or a dated series runs across it. Two living relatives set side by side give an inferred order and not that link.
3. *Continuity of the new unit.* The two reproduce as one: the partner divides with the host and passes to its daughters, which is told apart from being taken up anew in each generation.
4. *Which kind of novelty.* The third meaning of Section 1.4, several partners forming one reproducing organisation. Section 4.3 says so in its own words, of "Two partners forming one reproducing organisation". It is not the fourth.

**Which parts the two organelle cases meet, on their abstracts.**

| Part | The chromatophore of *Paulinella* (`nowack2008`) | UCYN-A in a marine alga (`coale2024`) |
| --- | --- | --- |
| 1. A trace of origin | In part. A free-living relative is named: "Compared to Synechococcus WH5701, a free-living relative of the chromatophore, only 26% of the genes were retained". A living relative is not material from before the event | In part. The partner is "a metabolically streamlined N2-fixing cyanobacterium previously reported to be an endosymbiont of a marine unicellular alga"; no free-living relative is named in the abstract |
| 2. The order of events | Not met. The event is inferred: the chromatophores "originated from an independent, more recent primary endosymbiotic event". There is no series across it | Not met. The abstract reports a state, that UCYN-A "functions as an early evolutionary stage N2-fixing organelle", and no transition |
| 3. Continuity of the new unit | Met as dependence: "absolutely dependent on its host for growth and survival". That the chromatophore is passed to daughter cells is not in the abstract | Met: "tightly integrated into algal cell architecture and organellar division and that it imports proteins encoded by the algal genome" |
| 4. Which kind of novelty | The third meaning | The third meaning |

**What it comes to.** Part 4 places both cases, and part 3 is the part they meet best. Part 2 is met by neither: in both, the step is read off its result. So the best-documented cases of this kind of novelty in living lineages stand where every record of the paper stands, short of the order of events, and for the same reason: nobody watched. What would meet part 2 is a partnership followed from two free-living lines to a unit that divides as one, in one series. Whether such a series exists in the literature has not been looked for, and is entered as a step.

**What it does not touch.** An integration is of two lineages that already existed. Under any outcome of this test it reaches the third meaning and says nothing about a beginning.

**The full texts, tried and not reached.** For `nowack2008` the open literature index holds no full text and lists the publisher's file as free; three addresses of the publisher (two at cell.com, one at sciencedirect.com) each answered 403 to an automated client on 2 December 2026. A person with a browser can open it. For `coale2024` the index lists only the journal's own address, by subscription. The step that asks for both stays open.

### Q-035 · Is the formation of new genes inside existing genomes common, and which meaning of new does it reach?

**Status:** answered · **Needs:** data · **Threads:** T-08, T-10

#### The question

Raised by the author on 1 December 2026, in two parts that have to be separated.

**The part the records already answer, against the idea.** The author's first thought was that today's species may come from different lineages, each formed separately from DNA and RNA, and that the small share of DNA we have in common with, say, fungi points that way. It does not. A small share of *recognisably similar* sequence is what a billion years of divergence leaves; Section 14 and Section 19 already record that genes with no detectable relative are, in a large part, relatives that have diverged beyond what a search can detect. And what fungi and animals share is not only some genes but the genetic code and the machinery that reads it, which is the evidence for one tree of cells. The share of similar DNA is not evidence of separate beginnings.

**The part that is a real lead.** The author's second thought was that the formation of genes may be something natural and common. That is a recognised phenomenon: new genes arising from sequence that was not a gene before, inside an existing genome. If it is common and its rate is measured, it is the best-documented case of new hereditary information appearing from material that carried none, and it belongs beside the measured rates of Section 4. It is not a new beginning of life: the new gene is copied by a cell that already existed.

#### What would close it

- A statement, from sources read at least as abstracts, of whether a rate of gene birth has been measured in any lineage, with its denominator.
- A decision on where it enters the paper: as a clue under Line 8, as a fourth measured rate in Section 4, or not at all.
- Which of the four meanings of *new* it reaches. On its face the second, a new heritable variant inside an existing lineage.

#### Where it stands

**Answered in version 5.151, from abstracts.** A rate at which new genes arise from sequence that was not a gene has been measured in three lineages: 51.5 per million years in rice and its relatives, about 12 in mouse, and in fruit flies five to 11 new genes per million years by all routes, of which about one in eight from non-coding sequence. Each is a count of genes that arose and were kept, over a time taken from a tree, and one abstract calls such estimates contentious. It reaches the second meaning of *new*, a new heritable variant inside a lineage that exists, and is not a beginning. It is named in Section 4 beside the three rates and not counted with them.

What is left: the four papers read past their abstracts, and a rate per genome per generation, which was not looked for.

*The standing before version 5.151, kept as it was written:* Proposed, with no literature pass of its own. The records hold the *control* side of it already, the null model for genes without detectable relatives used in Section 14 and Section 19, and nothing on the rate of gene birth itself.

#### Steps

- [x] Find and read the primary reports on genes arising from non-genic sequence, and record whether any gives a rate (version 5.151, from abstracts: three do, in rice, mouse and fruit flies, each per million years of a lineage's divergence)
- [x] Decide where it enters: Line 8, Section 4, or nowhere (version 5.151: named in Section 4 in one paragraph and not counted among its rates; no clue, while decision D-0011 stands)
- [x] State which meaning of *new* it reaches, and say so wherever it is cited (version 5.151: the second, said in Section 4 where it is named)

#### Caveat

This lead is attractive because it sounds like the hypothesis. It is evidence about how much novelty arises *inside* life, which the standard view also expects. It cannot count toward the claim that life arises again from matter that was never alive.

#### The literature pass: a rate has been measured, in three lineages (version 5.151)

The forecast for this question, written on 1 December 2026, gave 0.80 to a rate of gene birth with its denominator having been measured in some lineage.

**The queries.** Five, fixed before any was run, sent to the Europe PMC open API on 2 December 2026, the first twelve records of each kept as received in `sources/abstracts/q035-2026-12-02.json`:

| Query | Records it finds |
| --- | --- |
| `"de novo gene birth" AND rate` | 181 |
| `"de novo genes" AND "per million years"` | 26 |
| `"de novo gene origination" AND rate` | 79 |
| `"de novo originated genes" AND "million years"` | 13 |
| `"proto-genes" AND "de novo gene birth"` | 42 |

Fifty-three different records came back. Their abstracts were searched for a rate, and four were read whole. No full text was read.

**What the abstracts say.**

| Lineage | The rate, in the abstract's words | What is counted | Source |
| --- | --- | --- | --- |
| Rice and its wild relatives | "In recent divergence of Oryza, an average of 51.5 de novo genes per million years were generated and retained." | genes arising from non-coding sequence and kept, in one focal species, with "at least 175 de novo open reading frames" found | `zhang2019`, abstract |
| Mouse | "an estimated rate of ∼12 de novo genes per million years in mouse" | what is left of earlier claims after a recount, in which about "60% of the remaining 381 putative de novo genes share homology with genes from other vertebrates, originated through gene duplication, and/or share no synteny information with nonrodent mammals" | `casola2018`, abstract |
| Fruit flies | "the rate of the origin of new functional genes is estimated to be five to 11 genes per million years in the D. melanogaster subgroup" | new genes by every route; origin from non-coding sequence "is responsible for 11.9% of the new genes" | `zhou2008`, abstract |

A fourth abstract, of a paper of 2023 that models the process, says that "estimated rates of de novo gene birth remain contentious" (`mani2023`).

**So the first step is answered: yes.** A rate has been measured, in three lineages, and each has a denominator: per million years of the divergence of a lineage.

**What the time in these rates is.** Not a time of watching. It is the age of a split between species, taken from a tree, and the count is of genes that arose **and were kept**. What arose and was lost is in none of the three. They are rates of survival into the present divided by a time inferred from descent, which is a different quantity from the rate of the yeast prion in Section 4, a count of appearances per cell per generation in a culture that was watched.

**Which meaning of *new* it reaches.** The second: a new heritable variant inside a lineage that exists. The new gene is copied by a cell that was already copying itself. It is the same meaning the prion rate reaches, and Section 4.1 already says of that meaning that it is not the beginning of a living system.

**Where it enters the paper.** Not as a clue: decision D-0011 holds new records back, and Line 8, where it would have gone, is kept as an analogy since version 5.143. Not as a fourth row of the table of Section 4 either, because that table is of rates of appearance and these are counts of survivors. It is named in Section 4 in one dated paragraph under the table, with its meaning of *new* beside it, so that a reader of the rates learns that it exists and why it is not counted with them.

**What the pass did not do.** Read any of the four papers beyond its abstract; two of them are open. Look for a rate per genome per generation, which is what would stand beside the prion rate. Or weigh the dispute the fourth abstract names: one of the three rates here is itself a correction of earlier counts downward by more than half.

### Q-036 · What stands next to each not-yet-living structure on the living side, and has any crossing between them been measured?

**Status:** proposed · **Needs:** data, laboratory · **Threads:** T-03, T-05

#### The question

Raised by the author on 1 December 2026, about the functional-memory track: are there kinds of this matter that are related to one another; can the links between not-yet-life and life be joined up and common observations drawn; and what, in today's world, would be the *successor* of such a gel, the thing a gel becomes when it goes one step further.

The index of objects (Supplement K) already holds the pieces, placed on the four steps of D-0030, and nobody has laid them side by side as pairs:

| Step | Not made by a lineage of its own | Its nearest living counterpart in the records |
| --- | --- | --- |
| formation | marine microgels that assemble from dissolved polymers; mineral-organic particles; vesicles | gels secreted by living algae; vesicles shed by living bacteria |
| maintenance | fed droplets that persist and regrow | the droplet inside an algal chloroplast, which the cell line keeps the ability to make |
| heredity | none | a protein state in yeast that is passed to descendants without any change in DNA |
| lineage | none | every cell |

The track's report `research/functional-memory/reports/links-to-living-systems.md` compares several of these pairs one at a time. The question is whether the pairs form a chain, and where the chain breaks.

#### What would close it

- The table above completed from the records, each cell citing the entry of the index it rests on, and marked where a cell is empty.
- For each pair of neighbouring steps, a statement of whether any single study follows one object across, under the criterion of D-0031 (turnover measured, histories compared under common conditions, interval varied). The expected answer is none.
- The author's word *successor* answered plainly: the nearest thing the records hold to a gel that went one step further is a self-propagating protein state inside a living cell, and it lives inside life, not before it.

#### Where it stands

Proposed. On the present records the chain breaks between maintenance and heredity: nothing that is not already alive is documented to pass a state on. FM-007 looked for the step before that, a natural gel keeping a measured function after its active material had been replaced, and found no case.

**After five passes and a reading of the two sources (versions 5.81 to 5.99).** The table as it stands is the last section of this record. Formation is measured for most of the natural objects and nothing beyond it for any. One model outlasts its material, as the droplets of a vial and not as a droplet that was followed; another carries a difference for one transfer, as wells of vesicles; and no difference is made again in new material anywhere outside a cell.

#### Steps

- [x] Complete the table from the index of objects, cell by cell, with the empty cells marked (version 5.99: the table as it stands, in the last section; ~~five~~ six rows rest on the author's second manuscript and say so, a count corrected in version 5.100)
- [ ] For each neighbouring pair, search for one study that follows a single object across the step
- [x] Say what measurement on a natural gel would fill the first empty cell, in the terms of D-0031 (said in the article since version 5.100, Sections 3.4 and 7.1: one gel followed through the replacement of its material, by a label, with a property measured before and after, under the four conditions of D-0031; this line stood unticked until version 5.131)
- [x] (version 5.131, as this project's proposal, in the section of that version below) For each object placed at formation or maintenance, the transition named before the object is called a precursor: the capacity it lacks, what would supply it, the observation that would show a state passed on under D-0031, and the result that ends the reading. Q-016 has this for one RNA and nothing has it for the rest (added in version 5.23 from the assessment of 1 December 2026, `sources/audit/assessment-2026-12-01-seven-claims.md`)
- [ ] For each object that copies itself slowly or is not seen to, what would tell three kinds of slowness apart, stated before the object is examined: a way of copying not yet efficient, an adaptation to scarcity, and a missing partner. A first proposal, made in version 5.23 and unchecked: copying that resumes when the partner or what it supplies is given back shows the third; the common machinery of translation in an object that stays slow under every supply shows the second; only an object with neither is left for the first

#### Caveat

A table of counterparts invites the reading that the left column *becomes* the right one. Nothing in the records shows that. A living counterpart can be the producer of the non-living structure, its user, or merely something that looks alike, and the report cited above keeps those three apart.

#### Version 5.81: the candidates of two repositories on one path, a first table

Raised by the author on 1 December 2026: there are candidates that would compete for a place in a classification of when organic matter is recognised as life, and the hypothesis could be made broader to hold them. A second repository of the author's, `clickbytes/lifeform-wannabies` (public; its manuscript `life.md`, version 0.6.0, read at commit `ebf1484`), holds fifteen cases of that kind and three reanalyses of deposited data. This is the two sets laid side by side, which is what this question asks for.

**How to read it.** Four steps across, the steps of D-0030, and one further column that is not a step. A cell says *measured*, *measured in a model* (a laboratory system and not a natural object), *reported* (stated by its discoverers and not confirmed), or *not measured*. A row taken from this repository's index gives the entry and its mark. **A row taken from the other manuscript is that manuscript's statement, with the line it stands on, and has not been compared with its source here** except where a figure is said to have been looked for; it is one finding and not two when both repositories hold it.

| Candidate | Recorded in | Forms with no parent of its kind | Keeps a function while its material is replaced | Passes a difference to descendants | Sustains a lineage | Built from the products of known life |
| --- | --- | --- | --- | --- | --- | --- |
| **Natural objects** | | | | | | |
| Marine microgels and transparent exopolymer particles | ENT-023, found; the other manuscript, case 02 | measured: polymers assemble into gels with no parent gel | not measured; the other manuscript calls it the missing link, and Q-032 asks it | not measured | none | yes: polymers of the biosphere; gel carbon was found in bacterial RNA (other manuscript, line 400) |
| Aster-like nanoparticles | ENT-022, found | measured: natural particles | not measured | not measured | none | not stated in the entry |
| Vesicles shed by cells (Prochlorococcus, other bacteria) | ENT-024, ENT-044, found; the other manuscript, case 12 | measured, as products of known cells | not measured: no self-sustaining vesicle cycle shown | not measured | none | yes |
| Mineral-organic particles in incubated natural water | ENT-041, found | measured | not measured; described by their authors as non-living | not measured | none | not stated in the entry |
| Nanobacteria, mineral and fetuin particles | ENT-038, found in part; the other manuscript, case 06 | measured: particles form and increase in number | propagation over successive transfers measured, as mineral precipitation and not as a function kept | not measured: more particles is not a new lineage | none | partly: a serum protein with a mineral |
| Nanobes of Australian sandstone | the other manuscript, case 01, lines 76 to 82; not in this repository's index | reported in 1998 on extracted specimens | not measured | not measured: no sequence accession, no specimen repository and no inheritance measurement was established | none | unknown |
| Structures of a biological soil crust across one rewetting | the other manuscript, abstract and lines 362 to 392; not in this repository's index | not the point of the observation | four labelled structures identified on both sides of rewetting: continuity of an object, not of a function | not measured | none | yes: a biological crust |
| Particles of lake water | the other manuscript, abstract; not in this repository's index; no text of its source is held | measured: they disassemble and reassemble with calcium and iron | not measured: the same structure returns because the conditions return | not measured | none | not stated |
| **Laboratory models** | | | | | | |
| Droplets protected during starvation | ENT-050, found | made by the experimenter | measured in a model: protection in starvation and growth on refeeding | not measured: the number of droplets did not rise | none | no |
| Droplets carrying supplied non-copying DNA | ENT-052, found | made by the experimenter | measured in a model: the DNA affects longevity and recovery | not measured: renewal of the carrier and heredity not established | none | no |
| Two-polymer droplets through five cycles of drying and wetting | the other manuscript, line 396; figures looked for and found in the source's full text | made by the experimenter | measured in a model: the mixture regains the capacity to concentrate fresh tracer; fresh mixtures of the same composition do as well (line 398), so composition explains it | not measured: one droplet cannot be matched to an earlier one | none | no |
| Droplets in rainwater | the other manuscript, line 394; figures looked for and found in the source's full text | made by the experimenter | measured in a model: a distinct composition kept for hours to a day | not measured | none | no |
| A droplet dividing in a heated pore | the other manuscript, line 406; **its 192 seconds were not found in the source text held** | made by the experimenter | not measured | one division filmed; whether parents pass on their own traits, and whether offspring divide again, not measured | none | no |
| Vesicle populations under selection for turbidity | the other manuscript, lines 304 to 318 and 410 to 422, with its own reanalysis of the deposited spreadsheets | made by the experimenter | not measured | measured in a model, **for populations in wells and not for vesicles**: selected plates differ from drift plates by 0.0004 to 0.0844 absorbance units at the tenth transfer | none | no |
| Carbon-sulphur structures; chemical gardens | ENT-042, ENT-043, found | measured in the laboratory, as controls for shape | not applicable | not applicable | none | no |
| **Heredity inside existing life, for comparison** | | | | | | |
| A prion-like state of yeast | ENT-026, found; the other manuscript, case 13 | arises in an existing cell | kept by the cell | **measured**: a state passed to descendants with no change in DNA | of the cell, not its own | it is a state of known life |

**Not placed.** The other manuscript's remaining cases are not candidates for a step: obelisks and Borgs are sequences, and are records P1 and G1 of this repository's register; ultrasmall bacteria of groundwater, *Nanoarchaeum*, an Asgard archaeon, the deep biosphere and the Lost City field are known life, held there as controls for what a method misses; serpentinite carbon and mineral biomorphs are controls for shape; and the fossil cases (*Aspidella*, Gunflint, Apex, Nuvvuagittuq) are structures in rock on which no step can be measured.

**What the table says.**

1. **Every natural candidate stops at the same place.** For none of the eight natural objects has a function been measured through the replacement of the object's own material. Formation is measured for most of them; the second step is measured for none.
2. **The second step is measured only in models, and in the best-controlled one it is explained by composition.** Droplets regain a function after drying, and a fresh mixture of the same composition does as well.
3. **The third step is measured once outside a cell, in a model, and for wells and not for objects.** One division of one droplet has been filmed, with nothing measured about what it passed on.
4. **Nothing in the table sustains a lineage.** The only heredity is inside a living cell.
5. **Independence is a separate column and mostly answers yes.** The natural objects are built from what known life makes. A place on the path says nothing about an origin apart from life, which is the distinction of Section 1.4 and of the other manuscript's four levels alike.

**What it does not say.** That any object is on its way anywhere: the steps are a classification of what has been measured, and Section 3 says that nothing shows they are climbed in order. That the cells are complete: five rows rest on the other manuscript's text and not on a source read here. And that the two repositories agree in vocabulary: the other manuscript's first level, persistence, is this repository's second step, and it has no column for formation.

**Whether the hypothesis is made broader is the author's decision** and is put in `TODO.md` with its options. This section lays out the table and decides nothing.

#### Version 5.84: the table iterated, first pass. The heredity column put to deposited data, and a prediction written before the data are opened

The author asked on 1 December 2026 that the table of version 5.81 be gone over carefully and more than once, to draw out what a single reading does not. This is the first pass, and it takes the one cell of the table where heredity outside a cell is *measured*: vesicle populations under selection for turbidity (Sokolskyi and Baum 2026; deposited spreadsheets at Dryad, doi 10.5061/dryad.fbg79cp99, version 422652). The second repository's manuscript reanalysed them for the means of plates and the number of founding families that survive. It also says what would matter most and did not compute it: whether a difference between families outlasts the material that first carried it. **That is computable from the same files,** because every transfer map is deposited.

**The question, made exact.** A well passes part of its contents to two wells. If what is passed is only material, a difference between two wells is diluted at every transfer, and relatives resemble each other less the further back their common ancestor lies. If something is passed that is made again in the recipient, the difference does not dilute, and distant relatives resemble each other about as much as close ones. So the quantity is **the resemblance of two wells of the same plate as a function of the number of transfers back to their common ancestor.** Two wells of one plate are read at the same time, which removes the differences between plates and days.

**What will be computed,** by `analysis/vesicle_memory.py`, on the three series and both arms (drift, where donors are taken at random, and selection):

1. In the drift arm, the slope of the recipients' mean reading on the donor's reading at each of the ten transfers.
2. For every pair of wells of a plate, the transfers back to their most recent common ancestor, *c*, and the correlation of readings among pairs of each *c*, on the plates of transfers five to ten of the drift arm. Pairs with no common ancestor in the record are the baseline.
3. The same baseline split by whether the two wells are neighbours on the plate, because a plate has edges and gradients and sibling wells may sit side by side: resemblance by position is not heredity.
4. The realised heritability of each series: the gain of the selected line over the drift line from the first plate to the last, divided by the summed selection differential.

**What has already been seen, said so that the prediction is not passed off as blind.** From the other manuscript: the donor-to-recipient correlation at the last transfer is positive in the drift arm of all three series (0.73, 0.34 and 0.35), and the selected plates end above the drift plates by 0.0844, 0.0004 and 0.0756 absorbance units, from differences of 0.0170, minus 0.0091 and 0.0192 at the start. Nothing else of these files has been looked at here; the archive was downloaded and not opened.

**The prediction, written on 1 December 2026 before the files are opened.**

- **P1.** The slope of part 1 is positive at most transfers: a well's reading is carried into its recipients.
- **P2. Resemblance falls with every transfer back, and is gone by the fourth.** The correlation among sister wells (*c* = 1) is clearly positive; among pairs with *c* of 4 or more it is not distinguishable from the baseline. That is the result of material carried and diluted. **The prediction fails, and the more interesting reading stands, if the correlation at *c* = 4 or more is still at least half of the correlation at *c* = 1** in at least two of the three series.
- **P3.** Part of the resemblance of sisters is position: neighbours with no common ancestor are positively correlated too.
- **P4.** The realised heritability lies between 0 and 0.2 in each series.

**What each outcome would do to the table.** If P2 holds, the one cell that reads *measured* for heredity outside a cell becomes *measured, and explained by carried material*, and the step no model has passed moves from the second to the third. If P2 fails, the wells hold a difference that survives the replacement of their material, which is the thing both repositories say has not been shown, and the next question is what carries it.

**What this cannot show, whichever way it comes out.** The unit is a population in a well and not a vesicle. A stable difference between wells could be a contaminant that grows, a difference in the plate, or a slow physical state, as readily as an inherited composition. And three series are three experiments.

#### Version 5.85: the result. A difference between wells is gone at the second transfer back

Computed on 1 December 2026 by `analysis/vesicle_memory.py` on the three FR series of the deposit (Dryad version 422652; the archive's SHA-256 begins `65ecd3bb63e98726`), after the prediction of version 5.84 was committed. The saved run is `analysis/vesicle-memory-results.txt`. Before it was run on data the program was run on constructed plates: where a recipient carries half of its donor's deviation, distant relatives resemble each other minus 0.05 times as much as sisters; where a family value is made again in every recipient, 0.83 times.

**The drift arm, plates of transfers five to ten: the correlation of two wells' readings, by the transfers back to their common ancestor.**

| Series | Sisters, one back | Two back | Three back | Four or more back (pairs) | No common ancestor | Four or more, over sisters |
| --- | --- | --- | --- | --- | --- | --- |
| FR1 | +0.448 | +0.128 | -0.102 | -0.113 (596) | -0.014 | -0.25 |
| FR2 | +0.368 | -0.097 | +0.024 | -0.021 (952) | -0.014 | -0.06 |
| FR3 | +0.362 | +0.047 | -0.025 | +0.029 (1,388) | -0.018 | 0.08 |

**The prediction, part by part.**

- **P1 held.** The recipients' mean reading rises with the donor's at 9, 9 and 10 of the ten transfers; the mean correlation is 0.41, 0.35 and 0.47.
- **P2 held, and more sharply than it was put.** It said resemblance would be gone by the fourth transfer back. **It is gone by the second.** Sisters resemble each other at 0.36 to 0.45; cousins at 0.13, minus 0.10 and 0.05; everything further is at the level of wells with no common ancestor. In the selection arm the same: sisters at 0.25 to 0.34, cousins at minus 0.03, 0.07 and minus 0.03.
- **P3 failed.** It said part of the resemblance of sisters would be position on the plate. Neighbouring wells with no common ancestor correlate at 0.02, minus 0.02 and 0.00, so there is no position effect to speak of, and sisters that are not neighbours resemble each other as much as the table shows (0.45, 0.35, 0.35). The resemblance of sisters is not the plate.
- **P4 held.** Realised heritability is 0.080, 0.011 and 0.065: the selected line gains 1 to 8 percent of the selection applied to it.

**One thing the prediction did not foresee.** Sisters resemble each other about as much as a recipient resembles its donor (0.36 to 0.45 against 0.35 to 0.47), where carriage of the donor's *measured* turbidity alone would make sisters resemble each other by about the square of that, 0.12 to 0.22. So sisters share something of the transfer that the donor's own reading does not capture: the unmeasured part of the donor's contents, or the handling of one transfer. Whatever it is, it does not reach the cousins.

**An exploratory comparison, added after the result was seen and so not a test of anything.** If a well passes on only what one transfer carries, the selected line should stand above the drift line by what that carriage gives and no more. With each transfer's own slope and selection differential, carriage alone gives a difference over transfers five to ten of 0.039, 0.040 and 0.066 absorbance units; the observed difference is 0.062, 0.041 and 0.071. The whole response to selection is of the size that one transfer's carriage produces, in one series two thirds of it.

**What this does to the table of version 5.81.** The one cell that read *measured* for heredity outside a cell now reads ~~**measured, and explained by material carried through one transfer**~~ **measured, and decaying at every transfer** (**corrected in version 5.86:** the analysis shows that the difference decays; it does not tell what is passed): the difference between two wells does not outlast the second replacement of their contents. No row of the table, natural or model, now passes the third step. That is a result against the reading in which these populations inherit, and it agrees with what the other manuscript said would follow from shared material: *loss of family differences*. **Corrected in version 5.86:** it is a result against a *stable* inherited difference and nothing more. The source argues that in this protocol old vesicles influence the formation of new ones, a transmission that reaches one transfer, and this analysis does not exclude it.

**What it does not show.** That vesicle populations cannot inherit: this is one treatment, fed and resuspended, in three series, and the unit is a well. And the measure is turbidity; a difference carried in something turbidity does not see would not appear here.

**The instrument, which is the part that can be used again.** Resemblance against transfers back to a common ancestor separates *carried* from *made again* in any experiment that deposits its genealogy, and `analysis/vesicle_memory.py` computes it from a transfer map and a reading per unit. It gives the third step a number: the number of transfers a difference survives. Here it is about one.

**A prediction for the rest of the deposit, written before any of it is opened.** The same archive holds thirteen further series: unfed and resuspended (UR1 to UR3), unfed and not resuspended (UU1 to UU3), fed and not resuspended (FU1 to FU3), and four with shorter generations (UU-30min, FR-30min, FR-90min, FR-5hr). Predicted on 1 December 2026: (a) in none of the thirteen is the resemblance four or more transfers back at least half of the sisters'; (b) where nothing fresh is fed (UR, UU), more of the old material persists, so the resemblance two transfers back is higher than in the FR series, above 0.10 on the mean of the three series of each kind; (c) sisters resemble each other in every series. If (a) fails in any treatment, that treatment holds a difference that outlasts its material, and it is the place to look.

#### Version 5.86: the second pass. Sixteen series, a prediction that failed in all three parts, a correction, and a ceiling

Run on 1 December 2026 on every series of the same deposit (`analysis/vesicle_memory.py --all`, saved in `analysis/vesicle-memory-all-series.txt`), after the prediction at the end of the section of version 5.85 was committed.

**A reading error, caught by the first pass.** The files of the deposit are not labelled alike: some sheets have no header, and some carry extra columns between the plates. A first reader that took the columns in order gave series FR2 and FR3 a resemblance of sisters near zero, where the report of version 5.85, read by label, gives 0.37 and 0.36. The extra columns had shifted every plate. Labels are now used wherever a sheet has them, and each line of the output says when a series was read by position. **Five of the sixteen series are read by position alone** (FR-30min, FR-5hr, FR-90min, FU2, FU3), on the deposit's statement that the columns run from transfer 0 in order; their figures rest on that.

**The drift arm of each kind of series: correlation of two wells by transfers back to their common ancestor.** *Fed* means fresh amphiphile is added as monomers; *unfed*, in the source's use, that it is added as vesicles made beforehand; *resuspended*, that a well is mixed by pipette before part of it is moved.

| Kind | Series | Donor to recipients | Sisters | Two back | Four or more back |
| --- | --- | --- | --- | --- | --- |
| Fed, resuspended (FR) | 3 | 0.35 to 0.47 | +0.377 | +0.001 | -0.022 |
| Unfed, resuspended (UR) | 3 | 0.29 to 0.38 | +0.258 | +0.090 | -0.020 |
| Fed, not resuspended (FU) | 3 | 0.21 to 0.25 | -0.047 | -0.042 | -0.006 |
| Unfed, not resuspended (UU) | 3 | 0.26 to 0.39 | +0.038 | -0.026 | +0.004 |
| FR at 5 hours, 90 and 30 minutes | 1 each | 0.26, 0.00, 0.15 | +0.352, +0.260, +0.142 | +0.037, +0.037, -0.128 | few pairs |
| UU at 30 minutes | 1 | 0.59 | +0.133 | +0.096 | +0.137 (256 pairs) |

**The prediction, part by part. All three failed.**

- **(a) failed in one series of thirteen.** In the unfed, unresuspended series run at 30 minutes a transfer, resemblance does not fall with depth: 0.13 among sisters, 0.10 and 0.11 two and three back, 0.14 four or more back. The correlations are small and rest on five transfers of one series. The source says of this protocol that turbidity does not change during incubation, and this series omits the day between transfers: the readings may be of the same vesicles, moved and diluted five times in an afternoon, in which case the difference has not outlasted its material because the material has not been replaced. ~~It is the place to look, as the prediction said, and it is not a finding.~~ **Withdrawn in version 5.99:** the source says this series omitted the day of incubation, so its material was not replaced and it is no place to look.
- **(b) failed, and rested on a misreading.** It expected more resemblance two transfers back where nothing fresh is fed. The unfed series give 0.09 (resuspended) and minus 0.03 (not), neither above 0.10. And *unfed* does not mean that nothing is supplied: the source supplies the new amphiphile as vesicles made beforehand. The premise was this repository's and was wrong.
- **(c) failed.** It expected sisters to resemble each other in every series. **They do only where the wells are resuspended** (0.38 and 0.26 against minus 0.05 and 0.04), though a donor's reading is carried into its recipients in all four kinds.

**What the failure of (c) explains.** Version 5.85 could not say why sisters resemble each other more than carriage of the donor's measured reading allows. It is the resuspension. Where a well is mixed before it is divided, its two recipients share whatever the mixing brought into suspension, which the donor's reading, taken before, does not see; where it is not mixed, they share only the weak carriage of the measured reading, and their resemblance is nil. This is an inference from four kinds of series and is this repository's, not the source's.

**A correction to version 5.85.** It said the difference between wells is *explained by material carried through one transfer*. The analysis does not show that. It shows a difference that decays at every transfer and is not detectable two transfers back; it does not tell material that is carried from an influence of old vesicles on the making of new ones, which is what the source argues for the fed and resuspended protocol and which would decay in the same way. The phrase is struck in the section above. What stands is the smaller statement: **no difference between wells is stable**, in any of the twelve series of a day's generation.

**What a transmission below one does to selection (exploratory, derived after the results were seen).** Let a recipient keep a fraction *b* of its donor's deviation, the rest being new at every transfer, and let a line be selected at every transfer by a differential *S*. Its lead over an unselected line then obeys *D(t+1) = b (D(t) + S)*, and settles at

*D\* = S b / (1 - b)*.

With *b* = 1 the lead grows by *S* at every transfer and has no ceiling; with any *b* below one it has. For the three FR series, *b* (the slope in the drift arm) is 0.35, 0.32 and 0.53 and *S* is 0.083, 0.088 and 0.087 absorbance units, so the ceiling is **0.045, 0.041 and 0.099**; the observed lead from the third transfer on is **0.049, 0.031 and 0.070**, with no trend over the transfers (in the series with 21 plates, plus 0.004 a transfer with a standard error of 0.002). The formula does less well elsewhere: it over-predicts the unfed and resuspended series (0.02 to 0.03 against a lead near zero) and both figures are small where wells are not resuspended (`analysis/vesicle-memory-ceiling.txt`).

**Why this matters beyond the vesicles.** It gives the third step of the table a number and a consequence. A population can respond to selection, as the source's title says these do, and still be unable to accumulate: its response has a ceiling fixed by how much of a difference survives one transfer. That is a quantitative form of a system that begins and stays where it is. It is **not** the limited heredity of Section 3.1, which is a limit on the number of possible types; it is a second sense, a limit on fidelity for a trait that varies continuously, and the two should not be run together.

**The rule this suggests for the third column of the table,** for the author to accept or not: an object is not entered as *passing a difference to descendants* on a resemblance between parent and offspring. It is entered with two numbers, the fraction of a difference that survives one generation and the number of generations back at which relatives still resemble each other; and it passes the step only if that resemblance does not fall with depth. The program is run first on plates constructed with each kind of inheritance, where the ratio of distant to sister resemblance is minus 0.05 and 0.83.

**What no natural candidate offers.** The instrument needs a genealogy: which object came from which. None of the eight natural objects of the table has one recorded. That, and not a better image, is the measurement missing for them, which is also where the other manuscript ends.

#### Version 5.87: the third pass. Each step in a weak and a strong form, what passes each alone, and an entry rule

The second pass gave the third step a number. This pass asks the same of the second step, and asks of every step what passes it without being a candidate for anything. It is reasoning over the records and three texts; nothing is measured in it.

**The second step, made exact.** *Keeps a function while its material is replaced* has a number: the time over which an object keeps the measured property, over the time its material stays in it. If the number is about one, the object keeps the property because it keeps the material, and that is **retention**. Only where it is well above one, with the property measured before and after the replacement in the same object, is it **maintenance**. Read with that distinction, the rows of the table that said *measured in a model* for the second step say less than they seemed to:

- **Droplets in rainwater.** Their source says that without the treatment exchange and fusion within minutes mean that "individual droplets would be unable to maintain their separate genetic identities", and that the treatment can "allow the spatiotemporal compartmentalization of RNA on a timescale of days depending on the length and structure of RNA". The identity lasts as long as the RNA stays. That is retention, and the number is one by construction.
- **Droplets through five cycles of drying.** A fresh mixture of the same composition does as well, and no droplet is followed from one cycle to the next: the property belongs to the composition, and the number is not defined for an object.
- **Droplets protected during starvation.** The open full text (doi 10.1038/s41467-018-04488-y, held in `sources/fulltext/tenasolsona2018-PMC5966463.xml`) gives the mechanism in its own words: "the key mechanism of product selection is the protection by the product-specific formation of a droplet population, which survives the starvation periods", and "Refueling the experiment did not increase the number of droplets". The droplet persists because its material is protected from hydrolysis. Whether a droplet outlives its own molecules over many refuellings follows from the paper's kinetic model and ~~**is not computed here.**~~ **was computed in version 5.88, below: it does, about two to three and a half times in the three hours it was watched.**
- **Marine gels.** Their polymers "remain in reversible assembled↔dissolved equilibrium forming hydrated networks of marine gels": the material does exchange, by the nature of the gel. Whether any property of one gel persists through that exchange is the thing nobody has measured (Q-032).

**So each of the two middle steps has a weak form and a strong form,** and the table had been reading the weak one as if it were the strong.

| Step | Weak form | Strong form | The number that tells them apart |
| --- | --- | --- | --- |
| Second | **retention:** the object keeps its material | **maintenance:** the object keeps a property while its material is replaced | time the property lasts, over the time the material stays: about one, or well above |
| Third | **carriage:** a difference is passed and fades | **heredity:** a difference is made again in new material | resemblance of relatives against generations back: falling, or flat |

**What passes each form alone, without being a candidate.** A stoppered bottle retains. A dye diluted from tube to tube carries a difference for a few transfers. A flame or a convection cell keeps its form while its matter passes through it. A prion strain is made again in new protein, and has evolved in cell culture (Section 3.1), with no upkeep of its own. **The first three examples are this section's own and cite no source; the fourth is the paper's.** The weak forms are passed by anything. Each strong form alone is passed by something that is not on the way to life. What no control here passes is **the two strong forms in the same object**: something that keeps itself going through the replacement of its material and makes its differences again in its descendants. That conjunction is what a working definition in common use in astrobiology asks for, a self-sustaining chemical system capable of Darwinian evolution; **that definition is not sourced in this repository** and is named only to say where the two numbers lead.

**The table of version 5.81, read again after three passes.**

| | Retention | Maintenance | Carriage | Heredity |
| --- | --- | --- | --- | --- |
| Natural objects (eight) | not the mode of a gel, whose material exchanges; not measured for the rest | **measured for none** | not measured: none has a genealogy recorded | not measured |
| Droplet models (four rows) | measured | not shown: one is retention by construction, one belongs to the composition, one is not computed | one division filmed, nothing measured of what it passed | not measured |
| Vesicle populations in wells | not at issue | not measured | **measured:** a recipient keeps roughly a third to a half of its donor's deviation | **measured and absent** in twelve series of a day's generation: resemblance falls with every transfer |
| A prion-like state of yeast | kept by the cell | by the cell, not its own | measured | **measured**, inside a living cell |

**What the three passes together say.** No object in either repository, natural or made, holds a strong form of either step outside a living cell. The natural ones have not been asked: nobody has followed one gel through the replacement of its polymers, and none has a genealogy. The models have been asked, and what they show is the weak form, which a bottle and a dye would show too.

**The entry rule this suggests, for the author to accept, change or refuse.** If the hypothesis is made broader (the decision of version 5.81), it needs a rule for what counts, or anything organised counts:

1. An object is **listed** when it forms with no parent of its kind. That is the first step and says nothing more.
2. It is a **candidate** when one strong form is measured in it, with its number: maintenance, by the time a property lasts over the time the material stays; or heredity, by resemblance that does not fall with the generations back.
3. It is a candidate **for a beginning** only when both strong forms are measured in the same object in one experiment, which is the rule this paper already applies to copying and precursor (Section 4.3).
4. Whether it is built from the products of known life is reported beside it and decides nothing about its place.

On this rule the classification today has listed objects and no candidate. That is a statement about measurements not made, and it names the two that would make one.

**What this pass does not do.** It measures nothing. Its controls are examples and three of them have no source. And it does not show that the two strong forms are the right pair: it shows only that each of the others is passed by things nobody would count.

#### Version 5.88: the fourth pass. One model does outlast its material, about two to three and a half times

The third pass left one number uncomputed: for the droplets fed with fuel (Tena-Solsona and others 2018), does a droplet outlive its own molecules? `analysis/droplet_turnover.py` computes it from the paper's own constants (saved run in `analysis/droplet-turnover-results.txt`).

**The inputs.** In the paper's model the anhydride inside a droplet is out of reach of water, and hydrolysis acts only on the part in solution, which sits at the solubility. For the anhydride that wins the competition its Supplementary Table 3 gives a hydrolysis constant of 1.8 x 10^-3 per second and a solubility of 0.8 mM (the lines of that table, as the PDF gives them, are in `sources/fulltext/tenasolsona2018-supplementary-table-3.txt`; the supplement was fetched from Europe PMC, after two addresses of the PubMed Central service returned HTTP 404). The main text gives the pool: the anhydrides "both peaked at close to 7 mM" at the first addition of fuel, and the winner "now peaked at around 10 mM" at the next. Fuel was added every hour for three hours; "some droplets persisted before addition of new fuel", and "Refueling the experiment did not increase the number of droplets".

**The arithmetic.** While droplets exist the anhydride is lost at a constant 1.8 x 10^-3 per second times 0.8 mM, which is **5.2 mM an hour**, whatever the size of the pool. From a peak of 7 mM that leaves 1.8 mM after an hour, where the text says "more than 2 mM": the constants and the text agree to within what *close to 7* allows. A molecule in solution with no droplet lasts 9 minutes on average. In the droplet phase it stays **51 to 86 minutes**, the pool over the loss. In the three hours watched, 15.6 mM was lost from a pool that peaked at 7 to 10 mM: **the material was replaced about two to three and a half times while the droplets stayed and did not grow in number.**

**What it says.** This is the first row of the table that holds the strong form of the second step, with its number: at least two to three and a half, a lower bound because the experiment ended with the droplets still there. It is a model made by an experimenter and fed by hand every hour.

**What it does not say.** It rests on one assumption that the paper does not test: that a molecule in a droplet is as likely to leave as any other. A droplet with a core that never exchanges would keep part of its first material throughout, and the number would be lower for that part. And the property that persists is the droplet's being there. A flame does as much.

**The two halves are in two different objects.** After four passes the table holds one strong form and one weak one, and they are not in the same thing:

| | Second step | Third step |
| --- | --- | --- |
| Fuel-fed droplets | **maintenance, number at least 2 to 3.5** | nothing: their number does not rise and none divides |
| Vesicle populations in wells | not measured | **carriage:** a third to a half of a difference survives one transfer, and none survives two |
| Any natural object of the table | not measured | not measured |

This is the paper's own rule turned on the candidates (*one experiment, not two*, Section 4.3): what would be a candidate for a beginning needs both in one object, and the two best-studied models each have one half and lack the other. **The experiment the table asks for is therefore specific:** droplets that are maintained through the replacement of their material, as these are, and that also divide, with what a daughter keeps of its parent's difference followed for more than two divisions.

#### Version 5.89: the fifth pass, predicted before the data are read. What is carried, and whether a second property behaves like the first

Version 5.86 had to withdraw a claim: the analysis shows that a difference between wells fades at every transfer, and does not show *what* is passed. The same deposit holds two kinds of reading that were not used and that bear on exactly that. Their column labels have been looked at and their values have not.

**Series FR2 has a reading of every well after it receives its share and before it is fed** (columns ending PM). That reading is the carried material itself, measured. So the path from a donor to its recipient can be cut in two: what the donor's final reading puts into the recipient before feeding, and what that carried reading does to the recipient's own final reading a day later. If the resemblance of recipient to donor runs wholly through the carried reading, carriage of turbid material explains it. If a recipient still follows its donor once the carried reading is held fixed, the donor passes something that turbidity before feeding does not see, which is what the source argues.

**Series FR3 has a second property of every well,** the emission of a dye, Nile Red, at three wavelengths. The ratio of two of them does not depend on how much material is there. Version 5.85 said that a difference carried in something turbidity does not see would not appear in its analysis; this is such a something.

**What will be computed,** by `analysis/vesicle_memory.py`, in the drift arm:

1. FR2, each transfer: the correlation of the donor's final reading with the mean reading of its two recipients before feeding.
2. FR2, each plate: the correlation of a well's reading before feeding with its own final reading.
3. FR2, each transfer, over the 96 recipients: the correlation of the donor's final reading with the recipient's final reading, raw, and the same with the recipient's reading before feeding held fixed (a partial correlation).
4. FR2: the resemblance of sisters in the reading before feeding, beside their resemblance in the final reading.
5. FR3: resemblance of two wells by transfers back to their common ancestor, as in version 5.85, for the ratio of the dye's emission at 610 and 660 nanometres.

**The prediction, written on 1 December 2026 before any of these values is read.**

- **Q1.** The donor's final reading is carried into what its recipients hold before feeding: mean correlation above 0.3.
- **Q2.** What a well holds before feeding sets part of its final reading: mean correlation above 0.3.
- **Q3. The resemblance of recipient to donor runs mostly through the carried reading:** with the reading before feeding held fixed, the correlation falls to less than half of its raw value, on the mean over the transfers. **If it does not fall by half, the donor passes something that the carried turbidity does not see,** and the correction of version 5.86 was right to withdraw the claim of carried material.
- **Q4.** Sisters resemble each other more in the reading before feeding than in the final reading.
- **Q5.** The dye ratio behaves as turbidity did: sisters resemble each other, above 0.1, and wells whose common ancestor lies two transfers back do not, below 0.1. **If resemblance in the dye ratio does not fall with depth, a property other than turbidity is inherited stably** and the result of version 5.85 was a result about turbidity only.

**What this cannot show.** A partial correlation holds fixed a *reading*, not the material: a noisy reading before feeding leaves part of the carried material uncontrolled, and a residual resemblance could be that noise. One series each.

#### Version 5.90: the result of the fifth pass. What passes from donor to recipient is the material moved

Computed on 1 December 2026 by `analysis/vesicle_memory.py --fifth`, after the prediction of version 5.89 was committed; the saved run is `analysis/vesicle-memory-fifth.txt`.

**Series FR2, where every well is read after it receives its share and before it is fed.** Nine transfers; the means over them:

| | Correlation |
| --- | --- |
| Donor's final reading, with its recipients' mean reading before feeding | +0.404 |
| A well's reading before feeding, with its own final reading a day later | +0.702 |
| Donor's final reading, with a recipient's final reading | +0.288 |
| The same, with the recipient's reading before feeding held fixed | **+0.032** |
| Sisters, in the reading before feeding | +0.700 |
| Sisters, in the final reading | +0.362 |

**The prediction, part by part.**

- **Q1 held:** 0.40. A donor's reading is carried into what its recipients hold.
- **Q2 held:** 0.70. What a well holds before it is fed sets about half of the variation of its reading a day later.
- **Q3 held, and nearly completely.** Once the reading before feeding is held fixed, the resemblance of recipient to donor falls from 0.29 to 0.03, to a ninth of its raw value. **Nothing passes from a donor to its recipient that the reading of the material moved does not already hold.**
- **Q4 held:** sisters are twice as alike before feeding as after it, 0.70 against 0.36. They are two shares of one mixed well, and the day's incubation adds what they do not share.
- **Q5 held on its letter, on fewer plates than it assumed.** The dye was read only at transfers 0 to 4, which the prediction did not know; the plates of transfers 2 to 4 are used. The ratio of the dye's emission at two wavelengths is barely shared even by sisters, 0.12, where turbidity on the same plates gives 0.66; two transfers back it is 0.01; three and four back, 0.11 and 0.04, on 100 and 72 pairs. It is a different property from turbidity (its correlation with it, well by well, is minus 0.21, minus 0.11 and plus 0.27 on the three plates) and it is not inherited stably either.

**What this does to the claim withdrawn in version 5.86.** That version was right to withdraw *explained by material carried through one transfer*: nothing then showed it. This pass shows the part of it that can be shown. **The channel is the material moved:** hold fixed what a recipient was handed, and its donor tells nothing more about it. What the material then does in the recipient, whether the old vesicles simply remain or shape the vesicles formed from the fresh amphiphile, as the source argues, is not told apart by this either: both run through the same carried material. The claim stands in that narrower form, for one series.

**One thing seen on the way and not predicted.** On the first plates of series FR3, transfers 2 to 4, wells whose common ancestor lies two, three and four transfers back still resemble each other at 0.23, 0.19 and 0.19 in turbidity (124, 100 and 72 pairs), where on its later plates and on the early plates of the other two series they do not. It is one series of three and few pairs. It may be differences among the founding wells that take longer to fade than the differences that arise later; it is recorded and not explained.

**Where five passes leave the table.** In the best-studied model of heredity outside a cell, a population is given its parent's difference as material, and holds it only as long as that material has not been replaced. That is the weak form of the third step and it is now measured from both ends: by how the resemblance fades with the transfers back, and by its vanishing when the material handed over is held fixed. The strong form, a difference made again in new material, is not in these data.

#### Version 5.99: the two sources behind the measured rows, read through

The two rows of the table that carry a measurement each rest on one paper. Until this version neither was in `references.bib`: one was held and quoted in part, and the other was known here through the author's second manuscript, the notes of the functional-memory track and its deposited spreadsheets. Both are open, and on 2 December 2026 the main text of each was read from beginning to end: `sources/fulltext/sokolskyi2026-PMC13325874.xml`, fetched that day from NCBI E-utilities, and `sources/fulltext/tenasolsona2018-PMC5966463.xml`. Neither supplement was read, beyond the one table of the second that version 5.88 uses. Every quotation below was compared by script with the text held.

**The vesicle paper (Sokolskyi and Baum 2026). What it says of its own result.**

- Its conclusion is the ceiling of version 5.86 in its own words: "However, the response to selection seen was immediate and short-lived." and "There is no evidence, even after 20 generations, that new heritable variation emerges, suggesting a lack of the open-endedness that characterizes biological evolution." Its introduction gives the reason this repository computed: the response "was associated with a loss of heritability, which may explain why the divergence between selected and unselected lines was limited to the first few generations."
- Its claim is the one version 5.86 said this analysis does not exclude: "it is striking that the FR experiments demonstrate nontrivial heritability, where information passes from parental to offspring generations by means other than simple carryover".
- **Its word *heritability* is this repository's weak form.** It is defined as "the slope of the linear regression between parent and offspring traits", which is the fraction of a difference that survives one transfer, the *b* of version 5.86. Whether a difference is still there two transfers on, which is what tells carriage from heredity here, is not something the paper computes.

**What the full text settles in the earlier passes.**

- **Why P3 failed** (version 5.85: no resemblance by position). The design removes it: "wells were randomized to control for position effects". The prediction was written without knowing that.
- **The one series in which resemblance did not fall with depth** (version 5.86, the unfed and unresuspended series at 30 minutes) is, by its name in the deposit and its five transfers, the paper's fourth experiment of that kind, which "omitted the usual 24 h incubation; instead, transfers were conducted sequentially using food vesicles prepared the day before". Version 5.86 guessed that its readings were of the same vesicles moved five times in an afternoon. The source says as much, and says of that protocol that "turbidity does not change during incubation in the UU setup". **That series is not a place to look for a difference that outlasts its material: its material was not replaced.** Version 5.86 called it the place to look, and that is withdrawn.
- **One pair of hands.** "Since different pipetting styles can affect the turbidity of vesicle populations, all transfers were done by the same person, the lead author." Version 5.85 found that sisters share something the donor's reading does not hold, and named the handling of one transfer as one thing it could be. The source confirms that handling moves the reading; it does not say by how much. Neither text uses the word *blind*.

**A thing noticed on reading, after every result was in, and so exploratory.** A recipient well holds 200 microlitres, of which 80 come from its donor: "80 μL was transferred into 108 μL of PB", and the paper speaks of offspring being more turbid "simply because 40% of their volume came from the parental well". The slope of a recipient's reading on its donor's, in the drift arm of the three fed and resuspended series, is 0.35, 0.32 and 0.53 (version 5.86), a mean of 0.40. **The fraction of a difference that survives one transfer is of the size of the fraction of the volume that is moved.** If turbidity simply added, dilution alone would give 0.4, and the ceiling of version 5.86 would be two thirds of the selection differential: 0.057 absorbance units for a differential of 0.086, against an observed lead of 0.049, 0.031 and 0.070.

**What that does not show, and where the source disagrees.** Turbidity does not simply add in this system: the paper shows it rising on resuspension and moving through the first hours of an incubation. And the paper's argument against carryover is a comparison that this analysis cannot make from inside one protocol. Where the fresh material is supplied as vesicles made beforehand, the same 40 percent is carried and "60% of the solutions contained vesicles that were prepared independently every generation"; there the selected lines are significantly above the drift lines in 9 generations and below them in 5, against 19 and none in the fed and resuspended protocol. Version 5.86 met the same thing from the other side: its formula over-predicts the unfed and resuspended series. **So the dilution of what is carried gives the size of the effect in the fed protocol and does not give its absence in the unfed one.** Something in the feeding with dissolved amphiphile is needed, which is the paper's point; and what passes still passes through the material moved and is gone by the second transfer, which is this repository's. The two are not in conflict, and neither is a difference made again in new material.

**The droplet paper (Tena-Solsona and others 2018). Three things about the number of version 5.88 that were not said there.**

- **The solubility is fitted, not measured.** "The solubilities of the anhydrides could not be determined empirically due to their short half-life. Instead, we determined them by fitting the kinetic model to the HPLC data." The loss of 5.2 mM an hour is a rate constant times that solubility, and the model that fits it is the one in which hydrolysis acts only on what is in solution. The number of the second step is computed inside the model whose assumption it would need to test.
- **No droplet was followed.** The micrographs are of fresh portions of the reaction: "We replaced the solutions every 5 min." What the paper reports, that "Refueling the experiment did not increase the number of droplets, but increased the radius of the existing droplets", is a statement about the number and the size of droplets in successive portions, beside the samples having "remained turbid throughout the entire experiment". **What outlasts its material is the droplet phase of a vial. Whether any one droplet does was not observed.**
- Its data are "available from the corresponding author upon reasonable request" and are not deposited, so the calculation here uses constants from the supplement and cannot be redone from measurements.

**What this does to the table and to the entry rule.** Both measured rows are measurements on a population in a vessel: wells of vesicles, and a vial of droplets sampled in portions. Version 5.81 said so of the first, and it is now said of the second. The rule adopted in D-0035 asks for a strong form measured in an object, and its consequence names the fuel-fed droplets as the one candidate among models. **On the letter of that rule the droplets are a candidate as a population and not as an object.** Whether a population in a vessel is an object for the purposes of the rule is not decided here: that is a reformulation and goes to `TODO.md` as one. The row is worded accordingly in the table below, and nothing else is changed.

**A definition that had no text.** Version 5.87 named a working definition, *a self-sustaining chemical system capable of Darwinian evolution*, and said it was not sourced in this repository. The vesicle paper opens with it: "If one defines life as a self-sustaining chemical system capable of Darwinian evolution". That is a text held that uses the definition, and not the place it comes from.

#### Version 5.109: four of the six rows that rested on the second manuscript, compared with their own sources

Six rows of the table as it stands rested on the author's second manuscript alone. The sources of four are open, and their full texts were fetched in the pass over that manuscript (`sources/audit/lifeform-wannabies-2026-12-01/`); they are now kept in `sources/fulltext/`. On 2 December 2026 each was searched for what its row says, the passages found were read, and its abstract was read whole. **None was read through.** (All four were, in version 5.120.) Every quotation below was compared by script with the text held.

| Row | Source | What the row says, and what the source's own words are |
| --- | --- | --- |
| Two-polymer droplets through five cycles of drying and wetting | Fares and others 2020 (`fares2020`) | Found. The tracer "was around 10 µM after five cycles"; and for mixtures made directly at the compositions that drying passes through, "these partitioning and FRAP results were very similar between the dried samples and the mimics". "Repeated wet-dry cycles did not seem to impact the integrity and dynamic response of the coacervate." That no droplet is followed from one cycle to the next is the second manuscript's remark and not a statement of the source |
| Droplets in rainwater | Agrawal and others 2024 (`agrawal2024`) | Found, and the two sentences quoted in version 5.87 are in its abstract: without the treatment "individual droplets would be unable to maintain their separate genetic identities", and with it the droplets "allow the spatiotemporal compartmentalization of RNA on a timescale of days depending on the length and structure of RNA". ~~One figure differs: the second manuscript has the longer RNA crossing after two days, and the legend has "no (5 hours) or some (2.5 days) transfer"~~ **Corrected in version 5.120:** the paper's text has the transfer appreciable "only after 2 days" and its legend has two and a half, so the second manuscript's figure is the source's own; this record had read the legend and not the text |
| A droplet dividing in a heated pore | Ianeselli and others 2022 (`ianeselli2022`) | Found in part, and the row said too little. Division is reported in two ways: "droplets were progressively stretched along the interface until the droplet divided to produce two daughter protocells of a similar size", and "Rehydration of coacervates stuck to the surface can induce fission by fragmentation". The 192 seconds of the second manuscript are read off a figure and are not in the text held (looked for: 192 followed by a unit of seconds). No word of inheritance occurs in the text held (looked for: *inherit*, *heritab*), so that nothing was measured of what a daughter keeps stands as an absence in this text |
| Structures of a biological soil crust across one rewetting | Li and others 2025 (`li2025`) | Found in part. The legend of the figure says it shows "the same sample scanned in dry (P) and wet (Q) states", and that "yellow arrowheads with the same number indicate the same filament/EPS features in both images". That the features are four, and that the sample had been fixed and stained, are the second manuscript's reading of the figure and of the methods, and were not checked here |

~~**Two rows stay on the second manuscript alone.**~~ **Both were reached and read through in version 5.116, in the section of that version below.** As it was written: The nanobes of Australian sandstone (Uwins and others 1998) and the particles of lake water (Reche and others 2025): Europe PMC returned no record for either DOI on 1 December 2026, and no text of either is held.

**What this changes in the table.** The row of the dividing droplet said *one division filmed*; the source reports division by stretching and by breaking up on rewetting, and the cell is corrected. The other three rows keep their cells. The column *Rests on* now names the source for all four, with how far it was read.

**What it does not do.** None of the four was read through, so a sentence elsewhere in a paper that qualifies what is quoted here would not have been seen. And the two rows of this table that carry a measurement were read in full in version 5.99; these four were not.

#### The table as it stands

As of version 5.99, after five passes and the reading of the two sources. It replaces no earlier table: the tables of versions 5.81, 5.87 and 5.88 are the record of how each cell came to read as it does. *Listed* and *candidate* are the words of the entry rule (version 5.87, adopted in D-0035). A row that rests on the author's second manuscript is that manuscript's statement and has not been compared with its source here. A cell changed after this version is struck where it stands, with the version that changed it.

| Candidate | Forms with no parent of its kind | Keeps a property while its material is replaced | Passes a difference to descendants | Built from the products of known life | By the entry rule | Rests on |
| --- | --- | --- | --- | --- | --- | --- |
| **Natural objects** | | | | | | |
| Marine microgels and transparent exopolymer particles | measured: polymers assemble into gels with no parent gel | not measured: the material of a gel exchanges, and no property of one gel has been followed through the exchange | not measured: no genealogy is recorded | yes: polymers of the biosphere | listed | ENT-023, found; the second manuscript, case 02 |
| Aster-like nanoparticles | measured | not measured | not measured | not stated | listed | ENT-022, found |
| Vesicles shed by cells | measured, as products of known cells | not measured: no self-sustaining cycle of vesicles is shown | not measured | yes | listed | ENT-024 and ENT-044, found; the second manuscript, case 12 |
| Mineral-organic particles in incubated natural water | measured | not measured; their authors describe them as non-living | not measured | not stated | listed | ENT-041, found |
| Nanobacteria, mineral and fetuin particles | measured: particles form and increase in number | not measured: the increase over transfers is mineral precipitation, not a property kept | not measured: more particles is not a line of descent | partly: a serum protein with a mineral | listed | ENT-038, found in part; the second manuscript, case 06 |
| Nanobes of Australian sandstone | ~~reported in 1998 and not confirmed~~ not what its source reports (version 5.116): colonies that grow from spores and pass to other surfaces by inoculation, which is growth from a parent of its kind | not measured; its authors present no conclusive evidence of reproduction or metabolism | not measured: no sequence is given | unknown: its authors take them for organisms that hold DNA, by three stains, and had not placed them | not listed | ~~the second manuscript, case 01~~ `uwins1998`, read through (version 5.116); that the report was not confirmed afterwards is the second manuscript's statement |
| Structures of a biological soil crust across one rewetting | not what was observed | not measured: four labelled structures are found again after rewetting, which is an object continuing and not a property kept through replaced material; the sample had been fixed and stained before either image, so what swells is dead material (version 5.120) | not measured | yes: a biological crust | not listed | ~~the second manuscript~~ `li2025`, ~~the legend of its figure read (version 5.109); that the structures are four, and that the sample was fixed, are the second manuscript's reading~~ read through (version 5.120): that the sample was fixed is the paper's own statement, and that the structures are four is read off its figure; its supplement in version 5.126 |
| Particles of lake water | measured: ~~they come apart and form again with calcium and iron~~ particles form in lake water that was filtered and treated against biology, come apart when calcium or iron is bound, and form again with added calcium; ~~with added iron no more than the control did (version 5.116)~~ with added iron a rise that the paper's test does not tell from the control, to 4.0 against 3.0 micrometres at the dose it reports and none at a lower dose that is in its data (version 5.130); the sizes are means of readings spread over an order of magnitude, and by the medians of the supplement three of the four groups stood at about half a micrometre before anything was bound (version 5.126); a reading is one vial at one of nine settings of the instrument (version 5.130) | not measured: ~~the same structure returns because the conditions return~~ what returns with the calcium is the mean size of the particles of a vial, and no particle is followed (version 5.116) | not measured | ~~not stated~~ yes: the dissolved organic matter of two lakes, humic matter from land and what phytoplankton release (version 5.116) | listed | ~~the second manuscript; no text of its source is held~~ `reche2025`, read through (version 5.116); ~~its supplement, where its data are, was not fetched~~ the document of its supplement in version 5.126, and its three spreadsheets of data ~~fetched and not opened~~ opened and recomputed in version 5.130 (`analysis/lake_particles.py`) |
| **Laboratory models** | | | | | | |
| Fuel-fed droplets | made by the experimenter | **measured in a model, for the droplets of a vial and not for a droplet:** their material is replaced at least 2 to 3.5 times in the three hours watched while droplets remain. On a solubility its source fitted and did not measure, and on the assumption that every molecule in a droplet is as likely to leave | none: their number does not rise and none divides | no | a candidate as a population, by maintenance; not as an object | ENT-050, found; `tenasolsona2018`, main text read in full; `analysis/droplet_turnover.py` |
| Droplets carrying supplied DNA that does not copy | made by the experimenter | a property measured in a model: the DNA changes how long a droplet lasts and how it recovers. Whether it outlasts the material is not computed | not measured | no | not a candidate | ENT-052, found |
| Two-polymer droplets through five cycles of drying and wetting | made by the experimenter | belongs to the composition: a fresh mixture does as well, and no droplet is followed from one cycle to the next; the RNA was added afresh after every step, so nothing carried went through a cycle (version 5.120); dried on a slide in a buffer like the study's, no sign of the droplets was left (version 5.126) | not measured | no | not a candidate | ~~the second manuscript~~ `fares2020`, ~~its abstract and the passages on cycles and on mixtures of the same composition read (version 5.109)~~ read through (version 5.120), the prose of its supplement in version 5.126 |
| Droplets in rainwater | made by the experimenter | retention: a droplet keeps its identity as long as it keeps its RNA; followed in distilled water, rainwater being used for the test of merging alone, and its authors say that exchange has to fall further for a droplet to keep its identity (version 5.120) | not measured: growth and division were not studied (version 5.120) | no | not a candidate | ~~the second manuscript~~ `agrawal2024`, ~~its abstract and one legend read (version 5.109)~~ read through (version 5.120), its supplement in version 5.126 |
| A droplet dividing in a heated pore | made by the experimenter | not measured: what its authors call maintenance is a steady size of the droplets at an interface, as the mean of about five (version 5.120); their composition changes over the same time (version 5.126) | ~~one division filmed~~ division filmed, by stretching at an interface and by breaking up on rewetting (version 5.109); nothing measured of what a daughter keeps; 12 divisions in 53 experiments of about two hours, two of them by stretching (version 5.120); one by stretching took about 200 seconds (version 5.126) | no | not a candidate | ~~the second manuscript; one of its figures was not found in the source text held~~ `ianeselli2022`, ~~its abstract and the passages on division read (version 5.109)~~ read through (version 5.120), its supplement in version 5.126 |
| Vesicle populations in wells, under selection | made by the experimenter | not measured | **carriage, measured, for wells and not for vesicles:** a recipient keeps a third to a half of its donor's deviation, about the fraction of the volume moved; none is left two transfers back, in twelve series of a day's generation; with what was handed over held fixed, nothing more passes (one series) | no | not a candidate: the weak form | `sokolskyi2026`, main text read in full; its deposited data, `analysis/vesicle_memory.py` |
| Carbon-sulphur structures; chemical gardens | measured in the laboratory, as controls for shape | not applicable | not applicable | no | controls | ENT-042 and ENT-043, found |
| **Inside known life, for comparison** | | | | | | |
| A prion-like state of yeast | arises in an existing cell | by the cell, not its own | **heredity, measured:** a state made again in new protein and passed to descendants with no change in DNA | it is a state of known life | not a candidate: it has no upkeep of its own | ENT-026, found; the second manuscript, case 13 |

**Read by the rule.** Of the eight natural objects six are listed and none is a candidate: for none has either strong form been measured, and none has a genealogy recorded. Of the models, one is a candidate, as a population in a vial and on two things its source did not measure; one shows the weak form of the third step, measured from three sides; the rest show retention, or a property of a composition, or one event. **No row holds both strong forms, and no row holds either in a single object that was followed.**

#### Version 5.113: what the rule takes for an object, by decision D-0039

Version 5.99 left open whether a population in a vessel is an object for the entry rule. It is settled: the rule is applied to whatever unit a measurement followed, and the table names it. A population in a vessel may be a candidate under the second part of the rule, *as a population*, and cannot be a candidate for a beginning under the third, which is for a unit whose boundary and division are its own. A vessel that is stirred and fed passes the second part too, and is added to the things that pass one strong form alone.

The table as it stands needs no change: it has said *a candidate as a population* of the droplets since version 5.99.

#### Version 5.116: the last two rows that rested on the second manuscript, read through in their sources

Version 5.109 left two rows on the author's second manuscript alone, because Europe PMC held no record of either source, and `TODO.md` called them blocked. **One route had been tried, and the rows were written down as blocked.** On 2 December 2026 both were reached by a second route: the paper of 1998 in the free archive of the society that publishes its journal, and the paper of 2025 at its publisher, under an open licence. Both were read from beginning to end. Every quotation below was compared by script with the text extracted from the file fetched, after its ligatures were spelled out.

| Row | Source | What the row says, and what the source's own words are |
| --- | --- | --- |
| Nanobes of Australian sandstone | Uwins, Webb and Taylor 1998 (`uwins1998`) | **Differs in its first cell.** The row had the nanobes under *forms with no parent of its kind*, as *reported in 1998*. The paper reports no such thing. Its colonies grow from something: "nanobe spores may be endogenous to the sandstones", and of the dishes the rock was stored in, "it is likely that the source of the nanobes on the fingerprints was by inoculation from spores in the sandstones". "Nanobes are communicable and grow in aerobic conditions". What it claims is organisms: "our thesis is that nanobes are biological organisms", on their form, their elements and three stains for DNA. The rest of the row is found: "We do not present conclusive evidence for reproduction and metabolism, nor have we established the phylogeny of these organisms to date", and no accession or repository is named (looked for: *accession*, *GenBank*, *repositor*; *sequenc* occurs only of what a stain binds). Two reservations are the paper's own: "the samples were not axenic cultures", and of the growths on the rock, "we cannot exclude the possibility of contamination". The second manuscript's figures are found: 20 nm to 1.0 µm, Triassic and Jurassic sandstones, three stains. That nothing confirmed the report afterwards is the second manuscript's statement and cannot be read in a paper of 1998 |
| Particles of lake water | Reche and others 2025 (`reche2025`) | **Found in part, and one cell said more than its source.** Formation is measured, and with more care than the row said: the water was passed through a filter "to remove all particles and microorganisms", and "to inhibit any potential biotic processes, we added sodium azide". Coming apart is measured for both ions, by binding each. Forming again is measured for one. With calcium the size rose against the control; with iron "we did not detect differences compared to the control treatment", and "the iron treatment differed only marginally from the control". The paper says "This self-assembly process is reversible." in its conclusions and "Calcium and iron cations mediated this partially reversible process." in its discussion. What is measured is a size by scattered light, "the apparent average size of a collection of dynamic, hydrated particles in the solution": the particles of a vial, and no particle followed. The material is the product of life, which the row had as *not stated*: "Dissolved organic matter released by phytoplankton (i.e., acidic polysaccharides) or of terrestrial origin (humic and fulvic acids)". No word of inheritance occurs (looked for: *inherit*, *heredit*, *descend*, *offspring*, *daughter*). The water was taken "on August 29th and September 1st of 2006", and the paper was received in 2025 |

**What this changes in the table.** Four cells, each struck where it stands. The nanobes leave the first column: what their source reports is growth from a parent. The particles of lake water form again with calcium, and with iron no more than the control did; what returns is the mean size of the particles of a vial; and their material is the product of life. Neither row changes under the entry rule: the nanobes are not listed, and the particles are listed, by formation alone. **No row of the table now rests on a manuscript alone.** Four still rest on passages of a source that was not read through.

**What the second manuscript says that its source does not.** One statement, at its line 19 as read at commit `ebf1484`: that in lake water "particle disassembly and reassembly depended on the availability of calcium and iron ions". Reassembly with iron was not told from the control. Nothing was written to that repository.

**What it does not do.** The supplement of the paper of 2025, where its data are said to be, was not fetched, so its figures are the paper's and were not recomputed. The text of the paper of 1998 is not kept here, because it is given to be read and not to be copied; its address, size and checksum are in `sources/fulltext/README.md`. And two papers read by one reader in one sitting are read, not audited.

#### Version 5.120: the four sources that had been read in passages, read through

Version 5.109 compared four rows with passages of their sources and said that none was read through, so that a sentence elsewhere that qualifies what was quoted would not have been seen. On 2 December 2026 all four were read from beginning to end: abstract, text, legends and methods, from the copies held in `sources/fulltext/`. Their supplements were not read. Every quotation below was compared by script with the text held.

| Row | Source | What reading the whole of it added, in the source's own words |
| --- | --- | --- |
| Droplets in rainwater | `agrawal2024` | **This record was wrong, and the second manuscript right.** Version 5.109 said that one figure differs, the second manuscript having the longer RNA cross after two days where a legend has two and a half. The text of the paper has "We could see an appreciable transfer of this long-chain RNA across droplets only after 2 days". The source holds both figures, and the comparison had read the legend and not the text. Two things the row did not say: the RNA was followed in distilled water, and rainwater, collected "in the city of Houston during a recent rain in March 2024", was used for the test of merging alone, where the droplets "did not coalesce and remained stable for days". And the authors set their own limit: "To allow for the long-term maintenance of the genetic identity of individual droplets, a further reduction in RNA exchange is likely to be required." Nothing divides: "While we have not yet studied the growth and division of stabilized coacervate droplets" |
| Two-polymer droplets through five cycles of drying and wetting | `fares2020` | **The RNA never went through a cycle.** It "was added after each drying step was complete and the solutions returned to room temperature", and after five cycles it was "added at the same concentration after rehydrating all samples". The samples "were fully dried and rehydrated for five consecutive cycles" and resuspended by shaking, and "different samples were prepared for each time point". So what the five cycles show is that the polymers, dried and wetted, take up fresh RNA as before; the paper's phrase is that "the coacervate phase essentially buffers the local RNA concentration during large environmental changes". The row's cell, that the property belongs to the composition, stands and is stronger than it read |
| A droplet dividing in a heated pore | `ianeselli2022` | **Division is counted, and it is rare.** "Out of a total of 53 experiments" of about two hours each, "we observed 12 division events"; "10 of them consisted of division by fragmentation" and "Two of them were of the type shown in Fig. 4a", by stretching. The paper says "fission events were rarely observed", and gives a reason they may be more: "we only image one of the many gas bubbles that were present in the chamber". What it calls maintenance is a size: "Droplets will grow until they reach a steady-state size which is then maintained over time", each point "the mean and standard deviation of approximately five different larger droplets". That is a population at an interface held against sinking and merging, with no replacement of material measured. The 192 seconds of the second manuscript are not in the text read through |
| Structures of a biological soil crust across one rewetting | `li2025` | **That the sample was fixed is the paper's own statement,** which version 5.109 left as the second manuscript's reading: the pieces were "kept submerged for 1 h to fix the sample", then stained, and of the two images of one sample dry and wet, "All raw data were acquired from field samples before wet incubation". The paper says what fixing does: "Besides stopping all biological activity in the samples". So what is found again after rewetting is dead, stained material swelling. Nothing living was followed as one object either: "X-ray irradiation deactivated the cyanobacteria, and subsampling has to be employed to create time series of responses". That the labelled structures are four is read off the figure and is in no sentence. "The raw image data and the segmentation models are available upon request." |

**What this changes in the table.** No row changes under the entry rule. Five cells are added to, each with its version: the droplets in rainwater twice, and the other three rows once or twice, as the table shows. The column *Rests on* now says *read through* for all four, and the sentence of version 5.109 that one figure differs is struck where it stands.

**What it cuts.** One error of this record against the author's second manuscript is withdrawn. Two rows are weaker than they read: nothing was carried through the five cycles, and what was wetted again in the soil crust was dead. One has a number it lacked: twelve divisions in 53 experiments.

**What it does not do.** No supplement of the four was read, and three of them hold the figures and videos their texts point to. The six rows taken from the second manuscript are now each read through in a source; the other ten rows of the table rest on entries of the index of objects, whose marks say how far each source was read.

#### Version 5.126: the supplements of the five sources that have one

Version 5.120 said that no supplement had been read, and the report of that pass listed them among what could not be done from here. **They are open.** Europe PMC serves the supplementary files of an open article as one archive, and the publisher of the fifth serves them beside the paper. On 2 December 2026 they were fetched and read. Not read: the cells of the fifteen tables of fitted values in one supplement, which are two thirds of its words; five films; and three spreadsheets of data in an old binary format, fetched and not opened. The paper of 1998 has no supplement. None of the files is kept here; the address, size and checksum of each are in `sources/fulltext/README.md`. Every quotation below was compared by script with the text extracted.

| Row | Source | What its supplement adds, in the supplement's own words |
| --- | --- | --- |
| Particles of lake water | `reche2025` | **The sizes the paper gives are means of readings spread over an order of magnitude.** Its supplementary table has, for the four groups before a binder of the ion was added, means of 3,960, 3,513, 2,903 and 2,347 nm beside medians of 4,402, 526, 562 and 481; and after it, means of 2,148, 921, 387 and 501 beside medians of 611, 296, 369 and 492. So in three of the four groups half of the readings stood at about half a micrometre before anything was bound, and in one, the smaller lake with the binder of iron, the median does not fall. The paper's test is made on ranks and finds a fall over all groups together, so the cell stands, with this beside it |
| Two-polymer droplets through five cycles of drying and wetting | `fares2020` | It says again that the RNA never went through a step: "The addition of U15 was performed after each drying step was completed and the solutions returned to room temperature". Two things are new. Dried on a slide in a buffer like the study's, "no sign of the coacervate was observed in Supplementary Figure 10a", so the droplets of the next cycle are made anew. And its own statistics do not say that nothing changed over the cycles: for the RNA inside, "difference is not significant between cycles 1-4. Cycles 0 and 5 are different" |
| A droplet dividing in a heated pore | `ianeselli2022` | One division by stretching "occurred in a time window of approximately 200 seconds", which is the nearest thing in either text to the 192 seconds of the second manuscript. What is kept at the interface is kept from sinking: such droplets "do not undergo sedimentation for at least 30 hours". And their composition is not kept: "The analysis shows that the ratio of the components in the droplets changes over time." |
| Droplets in rainwater | `agrawal2024` | Nothing that changes the row. Its legends have the later images "between 5 h (top) and 2.5 d (bottom)", where the text has two days |
| Structures of a biological soil crust across one rewetting | `li2025` | Nothing that changes the row. The samples scanned were fixed, with "glutaraldehyde aqueous solution for 1h, then stained with the procedure as described in A" |

**What this changes in the table.** Four cells are added to, each with its version: the particles of lake water, the droplets through five cycles, and the dividing droplet twice. No row changes under the entry rule.

**What it does not do.** The three spreadsheets are where the data of the lake paper are, and they were not opened: the format is the old binary one, and what would open them is a reader for it, which this repository's tools do not have. The films of two papers show the events their texts describe and were not viewed. And the cells of fifteen tables of fitted values were passed over.

#### Version 5.129: the data of the lake paper, and what is expected of them before they are opened

Version 5.126 recorded three spreadsheets, the data of the paper on particles of lake water, as fetched and not opened, for want of a reader of their format. **The reader is written** (`analysis/xls_cells.py`): it finds the workbook inside the file and reads the cells that hold a number or a text. It has been run on constructed bytes, seven cases, and on no file. The three spreadsheets are open under the article's licence and are kept in `analysis/lake-particles/` with their checksums.

**What they are for.** Version 5.126 read the paper's supplementary table and found that the sizes the paper quotes are means of readings whose medians are far lower. That was read from a table of eight lines. The readings themselves would say how the eight groups are spread, and whether the second experiment, on which the row's cell *forms again with added calcium, and with added iron no more than the control* rests, holds what the paper says of it.

**What is expected,** written on 2 December 2026 before any of the three is opened.

- **L1. The reader reads them, and the supplementary table can be recomputed.** One of the three holds the readings of the first experiment, by lake, by time and by binder, and the means and medians computed from it agree with the paper's table for all eight groups to within two in a hundred. If they do not, the first thing to doubt is the reader.
- **L2. The readings before a binder was added are of two kinds.** In the three groups whose median stood at about half a micrometre, fewer than a fifth of the readings lie between one and two micrometres: there are small ones and large ones and little between.
- **L3. In the second experiment the last readings with added calcium are above those of the control, and those with added iron are within the control's spread,** as the paper says.

**What it cannot show.** The readings are of a light-scattering instrument, each a mean size of what was in the beam, and no particle is followed in them any more than in the paper. And how the files are laid out is not known; the program that computes these things is written after the first look, and that is said now.

#### Version 5.130: the data of the lake paper, opened. The correction of version 5.116 was too strong, and a reading is not a sample

Opened on 2 December 2026 after the reader and the expectations of version 5.129 were committed and pushed. The program is `analysis/lake_particles.py` and its saved run is `analysis/lake-particles/results.txt`.

| Expectation | Result | |
| --- | --- | --- |
| L1. The supplementary table can be recomputed: means and medians of all eight groups to within two in a hundred | seven of the eight agree to the last figure; for the larger lake after the binder of calcium the readings give a mean of 1,969 and a median of 601 nm where the table has 2,148 and 611 | failed for one group; the reader is not the cause, since the sheet's own cell of the average holds 1,969 |
| L2. In the three groups whose median stood at about half a micrometre, fewer than a fifth of the readings before a binder lie between one and two micrometres | none of the 54 does: 33 lie under one micrometre and 21 above two | held |
| L3. At the last time, the readings with added calcium are above the control's, and those with added iron are within the control's spread | calcium: all ten above the control's largest. Iron: a mean of 3,998 nm against the control's 3,033, and five of ten readings above the control's largest | held for calcium, failed for iron |

**The correction of version 5.116 was too strong.** It had the particles form again with added calcium and *with added iron no more than the control did*, which is what the paper's sentence says: "we did not detect differences compared to the control treatment". The readings show a rise with iron at the dose the paper reports, from 2,174 to 3,998 nm over six days while the control went from 3,301 to 3,033, ending a micrometre above it. The paper's test does not tell the two apart, and gives 0.061. So the cell now says a rise that the paper's test does not tell from the control, and the note of version 5.116 on the author's second manuscript is narrowed: its line, that reassembly depended on calcium and iron, is nearer the paper's data than that note allowed and further than the paper's own test goes.

**A reading is not a sample.** In the first experiment each vial has nine values, one for each of nine settings of the instrument that the sheets label *First Delay*, from 5 to 2000. The eighteen readings of a group are two vials at nine settings, and the spread over an order of magnitude that version 5.126 read from the supplementary table is the spread of one vial's analysis from setting to setting: under one micrometre at some settings and above two at others, with nothing between. The paper does not say this of its readings.

**Three series are in the data and not in the paper.** The paper describes three treatments in its second experiment: the binder alone, calcium added back and iron added back, each ion at one dose. The sheet of final data holds six: both ions at a lower dose as well, and the two together. With the lower dose of iron the last mean is below the control's, 2,762 nm; with the lower dose of calcium it is 5,303, nine readings of ten above the control's largest; with the two together 4,601.

**What this changes in the table.** The cell of the lake particles, a third time: the words of version 5.116 on iron are struck and replaced, and what a reading is is added. The row does not change under the entry rule.

**What it does not show.** Why one group of the supplementary table differs from the readings; the paper's analysis was made in another program on data that may have been assembled otherwise. What the unit of *First Delay* is. And none of this follows a particle.

#### Version 5.131: the transition named for each object, before any of them is called a precursor

A step of this question, added in version 5.23 from the assessment of 1 December 2026, asks for each object placed at formation or maintenance: the capacity it lacks, what would supply it, the observation that would show a state passed on under D-0031, and the result that ends the reading. Q-016 has this for one RNA. **What follows is this project's proposal for the ten, written before any of them is examined here, and it cites nothing beyond the entries of the index and the table of this question.** Where the record names nothing that would supply the capacity, the cell says so.

The observation is the same in kind for every row, because D-0031 fixes it: the replacement of the material measured by a label; units of different histories brought to the same conditions and still differing; the interval varied on either side of the time the unit takes to relax; and the criterion written down first. The table gives what it would be an observation *of*.

| Object | The capacity it lacks | What would supply it | What the observation would be of | The result that ends the reading |
| --- | --- | --- | --- | --- |
| Marine microgels (ENT-023) | a property of one gel kept while its polymers exchange | a property set by the gel's own history and restored as polymers enter; the record names none | one gel, labelled, with a property measured before and after its polymers have been replaced | gels of different histories do not differ once the water is the same, or the property is lost in the time the label is lost |
| Aster-like nanoparticles (ENT-022) | the same | the record names none | one particle, as for a gel | the same; and before it, a maker found for them, which the entry leaves open: "autonomous life has not been demonstrated" |
| Vesicles shed by cells (ENT-024, ENT-044) | a cycle of their own: they are "Products of known cells" | a route by which a vesicle takes up material and keeps a composition with no cell present, which is the track's own open question | vesicles kept apart from cells, their lipid labelled, a property followed | no property outlasts the lipid without cells, which is what the entry expects: "no self-sustaining vesicle life cycle demonstrated" |
| Mineral-organic particles in incubated water (ENT-041) | as for a gel | the record names none, and their authors call them non-living | particles through the cycles of filtering and incubating that made them, with history varied | the particles come back the same from any water of that composition, whatever its history; the track already keeps them as an "ordinary-chemistry control and test substrate" |
| Nanobacteria (ENT-038) | nothing is looked for: their increase is the precipitation of a mineral | not applicable | not applicable | already ended, by measuring what they are made of |
| Carbon-sulphur structures and chemical gardens (ENT-042, ENT-043) | not read as precursors: kept as controls for shape | not applicable | not applicable | not applicable |
| Droplets fed with a fuel (ENT-050) | maintenance shown for one droplet and not only for the droplets of a vial; then a difference between droplets made again after one divides | a droplet that divides while it is fed, with something that differs from droplet to droplet and is rebuilt | single droplets followed through the replacement of their material and through a division, the daughters' difference set against the parents' for more than two divisions | the droplets do not divide, which is what their source reports of the regime it studied; or daughters resemble one another no more than strangers by the second division, as the wells of vesicles did |
| Droplets carrying supplied DNA (ENT-052) | a replacement of material that has been computed; and copying, absent by construction | DNA that is copied inside the droplet, which the entry rules out for this system: "carrier renewal and heredity not established" | first the number of times the material is replaced while the DNA's effect lasts; then as for the fed droplets | the effect on how long a droplet lasts is the same wherever the DNA came from, which makes it a property of what the droplet holds and not of its history |

**What the table shows about the question.** For the natural objects the record names nothing that would supply the missing capacity, in any row. That is the content of the article's statement that the classification has listed objects and no candidate, set out object by object: none of them is called a precursor here, and this table is what would have to be filled before one could be.

**What it is not.** It is a proposal by the party that argues the hypothesis and was not made with anyone who works on these objects. A column that says *the record names none* reports this repository and not the literature.

### Q-037 · When the catalogue of viruses and small replicators is revised, does it divide what it had joined, or join what it had divided, and at which rank?

**Status:** open · **Needs:** data · **Threads:** T-13, T-04

#### The question

Raised by the author on 1 December 2026 in this form: perhaps new organisms look like the ones we know, we file them wrongly, and give them a wrong age. That is three links, and this question tests the second: that a catalogue built by likeness over-joins, so that something which began separately is filed inside a group it does not descend from.

The catalogue can be asked directly, because it is revised in public and every revision is kept. If grouping by likeness over-joins, later revisions should mostly **divide**: members of one taxon placed into two or more. If it over-divides, they should mostly **join**. Step 12 of the programme asks only how often placements are reopened, and Q-002 records that nobody appears to report even that. Neither asks the direction.

#### What a division does and does not show

At most ranks a division shows that an earlier grouping held together things a later analysis keeps apart, by sequence and structure, inside a descent nobody doubts. It says nothing about separate origins. **One rank is different.** The realm, the highest rank of virus taxonomy since 2018, is defined so that no common ancestry is established between realms. A taxon moved out of a realm into a new one, or a realm divided, is the catalogue stating that a group it had joined has no shown common origin with the rest. That is the one kind of revision that bears on this paper's question, and it is counted apart.

#### What would close it

For every pair of consecutive master species lists of the International Committee on Taxonomy of Viruses from 2015 to 2025, the species present in both whose placement at each rank above the genus changed, and for each change whether it was a division, a union, a first assignment to a rank that did not exist before, or a move between existing taxa; per release, overall, and for the groups this paper relies on. The same counted at the realm. Then the same question asked of the prokaryotes, where the comparison of a classification by phenotype with one by genome has been made at scale.

#### Prediction, written on 1 December 2026 before any list was opened

1. At the ranks above the genus, divisions will outnumber unions by at least three to one, taken over all releases.
2. Most changes of placement will be first assignments to ranks introduced from 2018 (realm, kingdom, phylum, class and their sub-ranks), and these are counted apart from moves.
3. At the realm: at least one taxon has been moved out of a realm into a new one since 2018, and no realm has been joined to another.
4. The deltaviruses stand in a realm of their own, outside the realm of the RNA viruses that encode their own polymerase. No species has moved between the two families of viroids or out of them.
5. What would count against the second link: unions as common as divisions above the genus, or no taxon ever moved out of a realm.

The first prediction would not support the hypothesis if it held, for the reason given above: a division inside an accepted descent is not a separate origin. Only the third and fourth bear on origins at all.

#### Steps

- [x] The master species lists of 2015 to 2025 obtained, with their checksums, and the change in placement of every species present in two consecutive lists counted by rank and by kind (version 5.29; the section of that version below)
- [x] The realm counted apart: every taxon that entered, left or divided a realm (version 5.29)
- [x] The reason the committee gave for each change at the realm, from the proposals the lists name; none was read (version 5.141: the five documents that made the other realms searched; version 5.140: the three proposals read through; the one movement out of a realm was the correction of a clerical error, and both divisions were made because the parts proved unrelated to one another)
- [x] The groups this paper relies on reported on their own: viroids, deltaviruses, ambiviruses, narnaviruses and mitoviruses (version 5.29)
- [x] The prediction scored, each part as held or failed (version 5.29: one failed, three held)
- [ ] The prokaryotes: whether the published comparison of the taxonomy by phenotype with the taxonomy by genome reports divisions and unions separately, and if not, whether its files allow them to be counted

#### Caveat

A revision of a catalogue measures the catalogue. A division may reflect a change of method or of committee as much as a change of knowledge, and the introduction of four new ranks in 2018 and 2019 will dominate any count that does not keep first assignments apart. And none of this reaches cells: the classification of prokaryotes is governed elsewhere, and the common descent of cells is not in question (Section 13.1).

#### Version 5.29: the count, and the prediction scored

`analysis/ictv_revisions.py` on the twelve lists, saved in `analysis/ictv-revisions/results.txt` with the checksums of its inputs. 87,469 species followed across eleven pairs of lists; the pair 2020 to 2021 follows 63 percent, because the list of 2021 renamed 3,572 species and carries no table of renames.

| Rank | Divisions | Unions | First assignments | Species moved |
| --- | ---: | ---: | ---: | ---: |
| realm | 2 | 0 | 5,072 | 112 |
| kingdom | 1 | 0 | 5,239 | 15 |
| phylum | 3 | 2 | 5,068 | 54 |
| class | 4 | 3 | 5,159 | 138 |
| order | 6 | 2 | 3,528 | 390 |
| family | 33 | 10 | 565 | 603 |
| all | 49 | 17 | 24,631 | 1,312 |

**Prediction 1 failed.** Divisions outnumber unions by 49 to 17, which is 2.9 to one and not the three to one written beforehand. The direction held; the size did not, by one union.

**Prediction 2 held.** First assignments to the four ranks used from 2018, realm, kingdom, phylum and class, are 20,538 species-events, against 1,312 species moved at any rank.

**Prediction 3 held.** Two realms were divided and none was joined to another. In the list of 2024 nine species of Varidnaviria were placed in a new realm, Singelaviria. In the list of 2025, ratified in February 2026, Monodnaviria was divided four ways: 2,301 species stayed under the new name Floreoviria, and three new realms were made, Efunaviria with 61 species and Pleomoviria and Volvereviria with 21 each. The list of 2025 holds ten realms.

**Prediction 4 held.** The deltaviruses have stood in a realm of their own, Ribozyviria, since the list of 2020. No species of the viroid families moved between them or out of them.

**Not predicted, and the most relevant line in the run.** In the list of 2018b the 32 species of viroids and the one species of the genus *Deltavirus* were placed in Riboviria, the realm of RNA viruses that encode their own polymerase. In the list of 2019 all 33 were taken out of it and given no realm. The deltaviruses received a realm of their own the year after; the viroids have had none since.

**Placements reopened, the figure Q-002 records that nobody reports.** Of the species followed, 1.27 percent changed placement above the genus in a release, other than by a first assignment or by the renaming of their taxon: from 0 to 2.53 percent a release, 1,107 of 87,469.

**What it does for the hypothesis.** At every rank revisions divide more often than they join. At the highest rank all three revisions that moved species between realms went one way: twice a realm was divided, and once a placement in a realm was withdrawn, and no two realms were ever joined. So when this catalogue has revised its top-level groupings, it has found it had joined too much, and never too little. That is the second link of the author's hypothesis seen at the scale of the catalogue.

It is narrow, in three ways. The divisions are of DNA viruses, whose separate lineages the standard view already traces to separate recruitments of cellular genes (`krupovic2017`): a separate realm is a separate origin of a virus lineage, not of life. For the small replicators this paper relies on, the catalogue does not over-join at all; it declines to join them. Viroids have had no realm since 2019, and deltaviruses a realm of their own. Where they are joined to something, it is in surveys outside the catalogue, which is where Q-013 and Q-038 look. And the framing above says that between realms no common ancestry is established. The list's own definition says only that a realm is "the highest taxonomic rank into which virus species can be classified" (`analysis/ictv-revisions/msl41-extract.txt`); the statement about ancestry is this paper's reading of the framework that introduced realms (clue 4.1), and it was not found in the list.

#### The reasons given for each change at the realm (version 5.140)

A step of this question since version 5.29: *the reason the committee gave for each change at the realm, from the proposals the lists name; none was read.* Three changes at the realm are in the lists, and the proposal named for each was fetched from the committee's site on 2 December 2026 and read through. A fourth document, for the realm made in 2020, was searched.

| Change | Proposal the list names | The reason, in its words |
| --- | --- | --- |
| 2019: 33 species, the viroids and the one deltavirus, leave Riboviria for no realm | 2019.009G | "This clerical error occurred as data from the original submission was transfered into a simplified format Excel spreadsheet"; their inclusion was at no time "proposed or intended by the authors, or discussed by the EC or its subcommittees" (question Q-043 has the passage whole) |
| 2024: Varidnaviria divided, nine species moving to the new realm Singelaviria | 2024.010D.Varidnaviria_reorg | "recent evidence suggests that fusion of the SJR domains to produce a DJR protein has occurred in cellular organisms and that viruses exapted cellular SJR (Helvetiaviriae) or DJR (Bamfordvirae) proteins for capsid formation on independent occasions"; and "Given the apparent independent origin of the MCPs encoded by viruses in Helvetiairiae and Bamfordvirae, it is proposed to move Helvetiaviriae from Varidnaviria into a separate realm" |
| 2025: Monodnaviria divided into four, three new realms and the rest renamed Floreoviria | 2025.002G.Monodnaviria_reorg_4nr | "recent comparative sequence and structural analyses showed that Reps encoded by viruses from these different kingdoms are not orthologous and, in some cases, not homologous"; the kingdoms are "four distinct assemblages of viruses that are monophyletic within-kingdom, but unrelated to viruses from the other kingdoms" |

**Where the documents say what a divided part came from, it is a plasmid or a cellular protein.** Of the kingdom that keeps the old realm of 2025: "the ancestor of shotokuviraens is believed to have an independent origin from a distinct group of RCRE plasmids". Of two of the kingdoms moved out, that their replication genes "have rather been acquired from plasmids on multiple independent occasions" and "have been exchanged with different plasmid families on several independent occasions". Of both kingdoms of Varidnaviria, that their capsid proteins were taken from cellular ones. Of the fourth kingdom of 2025, now the realm Volvereviria, the document names no source: neither of its two hallmark proteins is close to those of other known viruses, "suggesting an independent origin of this virus group".

**Which way this cuts.** The first prediction of this question that held, that realms are divided and never joined, holds for a reason that does not favour beginnings. In these documents *independent origin* is the origin of a group of viruses from an older replicator or from a protein of a cell, on a separate occasion from its neighbours. That is the standard explanation of clue 4.1, in the words of the people who divide the realms; it is set in that clue. And the one movement out of a realm was a slip in a spreadsheet.

**The realm of 2020.** The document that made Ribozyviria for the deltaviruses was searched and not read through. It gives as the reason for a realm of their own: "HDV is not related to any other classified negative-sense RNA virus (Riboviria: Negarnaviricota) or any other classified virus." One chair of a subcommittee supported the proposal "with the exception of the step to establish a novel realm".

**Not done.** The documents that made the other realms, from 2017 to 2020, were not fetched; the lists of those years name them.

#### The documents that made the other realms (version 5.141)

Version 5.140 read the proposals behind the three changes at the realm and left the documents that *made* the realms unread. The lists name them, and five were fetched on 2 December 2026. Each was searched for its sentences on origin and ancestry and none was read through, so what follows is what those sentences say and no more.

**The sentence the three documents of 2019 share.** The proposals that made Varidnaviria, Duplodnaviria and Monodnaviria open alike: hallmark genes are not shared by all viruses, and "it is therefore currently presumed that viruses have several distinct points of origin, i.e., that they cannot be united under a single highest taxon rank on evolutionary grounds"; and: "These analyses indicate that a substantial majority of currently classified viruses can be assigned to one of four, likely, evolutionarily independent virus realms." That is the half of clue 4.1 that no source read had held, *no established ancestry between them*, in the committee's proposers' own words, with *presumed* and *likely* in them.

| Realm, and the list in which it first stands | Proposal | What its sentences say of where the realm came from |
| --- | --- | --- |
| Riboviria, 2018b | 2017.006G.A.v3.Riboviria | of the viruses with RNA of positive sense: "there is no evidence for multiple origins of ssRNA+ viruses that have been isolated from both eukaryotic and prokaryotic hosts, implying that they are most likely monophyletic and ancient"; of those with double-stranded RNA, that they "might have emerged on several occasions, but most likely from different lineages of the more numerous ssRNA+ viruses". A source outside viruses is not named in the sentences found |
| Monodnaviria, 2019 | 2019.005G | "the replication machinery of CRESS-DNA viruses evolved from that of plasmids on at least three independent occasions"; their capsid proteins "appear to originate from a completely different source", that of RNA viruses; they "apparently evolved on multiple, independent occasions via the same route, namely, recombination between a bacterial plasmid and a cDNA copy of a (+)RNA virus" |
| Varidnaviria, 2019 | 2019.003G | not said in the sentences found; the document of 2024 that divided it says its capsid proteins were taken from cellular ones (version 5.140) |
| Duplodnaviria, 2019 | 2019.004G | not said in the sentences found |
| Adnaviria, 2020 | 2020.186B.R.Adnaviria | not said in the sentences found. On its two orders: "Based on the structural similarity between members of the Ligamenvirales and Tristromaviridae, we infer that they share a common origin" |

**What this adds.** With version 5.140, the documents name a source outside viruses for the founding genes of two of the realms as first made, Monodnaviria and Varidnaviria, and in both it is a plasmid or a protein of a cell. For Riboviria what is said is that its core is one group and ancient. For Duplodnaviria and Adnaviria nothing was found, in a search and not a reading. Nowhere in these documents is a realm said to have begun from anything that was not already a replicator or a gene.

**One sentence that bears on another line.** The document for Adnaviria opens: "Filamentous viruses infect hosts in all three domains of life but, despite overall similar morphology, virions of these viruses are built from unrelated capsid proteins with different structural folds". The same form, from proteins that are not related: Line 13's point about filing by form, again from the committee.

#### Four of the documents read through, and what the search had missed (version 5.144)

Versions 5.140 and 5.141 searched eight of the committee's documents and did not read them through. Four are now read: the two that made the realms for which the search had found nothing, Duplodnaviria and Adnaviria, the one that made the realm of the deltaviruses, and the one that abolished the order of tailed phages. *Read* here means every paragraph of 120 characters or more; the shorter lines are headings, form fields and list items, and no figure or spreadsheet was opened.

**The search had missed the sentence that matters most for clue 4.1, and it cuts the other way.** Of Adnaviria, version 5.141 recorded *not said in the sentences found*. Read through, the document says of the capsid protein that defines the realm that it has a fold "thus far, not observed in any other proteins", that the members of the realm "do not appear to be evolutionarily related to other known archaeal, bacterial, or eukaryotic viruses", and that the realm is proposed "given the lack of detectable relationship with other viruses". The search looked for words of origin and ancestry; this is a statement of an absence, and it used none of them. So for one realm of the ten the document does not name a source for the founding protein and says that none is known: no protein of a cell and no protein of another virus has that fold, as of 2020.

**Duplodnaviria.** Nothing is said of where its capsid protein came from, which is what the search found. The realm rests on "the absence of shared properties between these viruses and any other virus group", and the document calls itself "an operational move to formalize the obvious evolutionary relationship between Caudovirales and Herpesvirales based on a common VHG."

**The realm of the deltaviruses.** The document names no source either. It describes the genome as "reminiscent of those of viroids but encodes a protein that binds the genomic RNA forming a ribonucleoprotein complex", and gives as the ground for a realm that "HDV is not related to any other classified negative-sense RNA virus (Riboviria: Negarnaviricota) or any other classified virus."

**The abolition of the order of tailed phages.** It adds to what version 5.140 quoted that a tree built from whole proteomes "shows that neither the morphology-based families, nor the order Caudovirales, are monophyletic", and that viruses of archaea fall among the phages in it because "at the root of the tree, no groups of viruses share any protein orthologues".

**Where the ten realms now stand on the consequence clue 4.1 names,** which is where a realm's founding genes came from, by the documents that made or divided them:

| What the documents say | Realms |
| --- | --- |
| A source outside viruses is named: plasmids, or proteins of cells | Floreoviria, and Monodnaviria as first made; Varidnaviria and Singelaviria |
| Replication genes taken from plasmids more than once; the source of the genes that define the realm is not named | Efunaviria, Pleomoviria |
| No source named; the group is said to be unrelated to other viruses | Volvereviria, Duplodnaviria, Ribozyviria |
| No source named, and the fold of the defining protein is said to be seen in no other protein | Adnaviria |
| Said to be one group and ancient; no source outside viruses in the sentences found, in a document searched and not read through | Riboviria |

**Which way this cuts.** Version 5.141 wrote that the consequence had come out the standard way where the documents speak. That stands for three of the ten realms that now exist, and for Monodnaviria as it was first made. For five the documents trace no source for the genes that define the realm, of one they say it is a single ancient group, and for one they report an absence. A protein fold seen nowhere else is what the hypothesis would expect of a beginning; it is also what the standard view expects of a protein that has changed past recognition, or whose relatives have not been sampled, and the document claims neither. It is the first sentence in these documents that the standard explanation of clue 4.1 does not already hold.

**Still searched and not read through:** the documents that made Riboviria, Varidnaviria and Monodnaviria, and the one that promoted the family Autographiviridae.

#### Three more of the documents, read as far as a paragraph view allows (version 5.145)

The documents that made Riboviria, Varidnaviria and Monodnaviria were still only searched. Their paragraphs of 120 characters or more have now been read. **That is not the whole of each.** The text was taken out of the word-processor files by a short script, and it breaks a paragraph at each citation field, so that pieces shorter than 120 characters were not seen; for Riboviria the paragraphs that carry the argument for one origin were broken in that way and were read as sentences found by a second search. Their reading level stays where it was.

**The document that made Riboviria never mentions a viroid, and names the delta virus once, as an exception.** The word viroid does not occur in its text. The delta virus occurs once, set apart: "ssRNA- viruses using RdRp, (with the exception of hepatitis delta virus, Baltimore class V) are monophyletic in respect to the RdRp palm domain of L protein". Version 5.140 read the committee's correction of 2019, which says that the inclusion of the viroids and of the delta virus in that realm was at no time proposed. The document that proposed the realm bears that out: it proposes "a taxon including RNA viruses that use cognate RNA-dependent RNA polymerases (RdRps) for replication", and the one agent without such a polymerase that it names, it names as outside the group. (A first draft of this section said the delta virus was not mentioned either; the script that checks such statements against the text refused it.) On where the realm came from it says only that "The available data support, or are compatible with, the conclusion that all these viruses form a monophyletic lineage based on the RdRp palm domains".

**Monodnaviria, as first made.** Beside what version 5.141 quoted, that the replication genes of one of its groups came from plasmids three times and their capsid proteins from RNA viruses, the document says of that repeated assembly that it "appears to be one of the most striking examples of large-scale convergent evolution in the virus world and beyond". And of the capsid protein of the group that is now the realm Volvereviria: "The provenance of the divergent microvirid SJR-CPs remains uncertain". That is the committee's document saying, six years before the realm was made, what the document of 2025 says by naming no source.

**Varidnaviria, as first made.** Nothing on where its capsid protein came from. Like the document for Duplodnaviria it calls itself "an operational move to formalize an obvious relationship between the mentioned DNA viruses based on common VHGs."

**What this does to the table of version 5.144.** Nothing moves. For Volvereviria *no source named* is now also *provenance uncertain*, in a document's own words.

**Still only searched:** the document that promoted the family Autographiviridae, which bears on no realm.

#### The last four documents read whole, and what the realm of 2019 knew of itself (version 5.147)

Version 5.145 read three documents by a view that broke a paragraph at each citation and said so. The text has now been taken from the files by their text runs alone, which keeps a paragraph whole, and the bodies of all four documents not yet read through were read: those that made Riboviria, Varidnaviria and Monodnaviria, and the one that promoted the family Autographiviridae. The short paragraphs of the four documents read in version 5.144 were looked at in the same way and add nothing.

**The realm that was divided in 2025 was made in 2019 by a document that already called it polyphyletic.** The proposal that made Monodnaviria says: "Phylogenomic analysis of ssDNA viruses strongly supports their polyphyly. Nevertheless, the close similarity of the genome structure and length as well as the gene compositions of these viruses justify the creation of a realm to encompass them all." It says their genes "indicate multiple, chimeric origins of these viruses", and calls the realm, as its two sister documents call theirs, an operational move. So when the document of 2025 divides the realm because its kingdoms are unrelated, that is not something found between 2019 and 2025. It was written down when the realm was made, and the realm was made all the same, on likeness of genome structure, length and gene content.

**What that does to clue 4.1.** Its reading under the hypothesis says the count of realms *is rising as the data improve*. For the three realms added in 2025 the count rose because the committee stopped keeping together what its own founding document had called polyphyletic. That is a decision about a catalogue and not a discovery, and it is set in the clue. It is also Line 13's argument, that the catalogue files before it asks about ancestry, in the catalogue's own words at its highest rank.

**Varidnaviria as first made rested on a guess that its dividing document replaced.** In 2019 the likeness of the two kinds of capsid protein was read as "suggesting that a gene fusion event gave rise to vertical DJR-MCPs"; the document of 2024 says the fusion happened in cells and that the viruses took the two proteins separately (version 5.140). The same document of 2019 notes that some of these viruses "also gave rise to two groups of capsid-less elements, mitochondrial and cytoplasmic linear plasmids found in fungi, plants, and some protists": a virus becoming a plasmid, which is the direction opposite to the one clue 4.1's standard explanation runs in.

**Riboviria.** Read whole, it adds the sentence by which the realm was filled: "Accordingly, all established taxa of RNA viruses, from the ranks of species to order are assigned to the newly proposed taxon at the realm rank". Question Q-043 sets beside it what the proposal's spreadsheet holds.

**The promotion of Autographiviridae.** Nothing on origins: families are made where "The proposed families form monophyletic clusters in proteome-based analyses and each share a number of core orthologous genes." It does not say why 55 species are left in the new order without a family.

**All eleven proposals fetched have now been read in their bodies.** Of the 17 that the lists name for a movement out of a placement, three are among the eleven and 14 were not fetched. Version 5.140 wrote that eleven were not fetched: it subtracted the six it had fetched, and three of those are proposals about realms and are not among the 17.

### Q-038 · Inside a group joined by its form, is the members' likeness nested, as descent leaves it, or flat, as convergence would?

**Status:** proposed · **Needs:** data · **Threads:** T-12, T-13

#### The question

The first link of the hypothesis the author put on 1 December 2026: new beginnings come to look like what already exists, because few forms are possible (Line 12). If that happens, somewhere a group of small replicators is held together by a shared form, a rod-like fold or a self-cleaving motif, while its members do not descend from one another.

There is a way to tell the two apart that does not need a date. Descent leaves likeness **nested**: members share particular changes with some members more than with others, in a pattern a tree can carry. Convergence on one form leaves likeness **flat**: similar to the form, and no more similar to one member than to another. The same distinction decided a published exchange over the common ancestry of cells, where the author of the test replied to its critics that for real proteins "phylogenetic structure is much more important than sequence similarity" (`theobald2011`, read as an abstract). Nobody has asked it of a group joined by form.

#### Where the material is

- The 11,378 viroid-like circular RNAs of `lee2023`, in 4,409 clusters, with no tree joining the clusters (clue 11.7). They are called viroid-like by a pipeline that looks for circularity, self-complementarity and ribozymes, which is to say by form.
- The obelisks: 29,959 kinds held together by a fold and a protein, and a family in hot springs with no sequence similarity to the others but the same fold (`obeliskhotspring2026`).
- The hammerhead ribozyme across viroids, a newt, flatworms and crickets, which its discoverers read as several origins (clues 12.1 and 12.7).

#### What would close it

For one group joined by form, a statement of whether the likeness of its members carries nested structure beyond what the shared form and the shared composition alone would produce, with the comparison stated in advance:

- the members against each other, and
- the members against sequences that share the form and are known not to descend from them — products of independent selection from random pools where such sets exist, or sequences built to the same constraints of composition and self-complementarity.

A group whose members are no more nested among themselves than against that comparison set is a group joined by form. A group that is more nested is a group joined by descent, whatever its form.

**Either answer is a result.** Nested likeness would withdraw the reading of a recurring form as a recurring origin, which is this paper's own Line 12 and its clues 12.1, 12.2 and 12.7. Flat likeness would show that a group this literature treats as one family is not one, which is the second link of the hypothesis at a scale below the catalogue.

#### What it is not

It is not a test of whether anything is young, and not a test of origin. A group of several beginnings would be several beginnings inside the biosphere's own chemistry, which is the third meaning of *new* in Section 1.4 at best (D-0022). And it is not new as a method: nested structure against similarity is the standard question of molecular phylogenetics. What appears unasked is asking it of a group whose definition is a form rather than a sequence.

#### Steps

- [ ] One group chosen and the comparison set specified, before any computation
- [ ] The criterion for nested beyond form stated as a number, with what would count as flat, written down before looking
- [ ] The test run on the chosen group, and the result recorded whichever way it comes out
- [ ] The consequence stated for clues 12.1, 12.2 and 12.7 if the likeness proves nested
- [ ] Whether the published work on the group already reports it: `lee2023` built clusters and no tree, and whether it tested nestedness inside a cluster was not read

#### Caveat

Short sequences saturate. The mutation rate of a viroid rewrites unconstrained positions within about a thousand rounds of copying (clue 10.1, our estimate), so flat likeness is also what descent leaves after enough time, and a flat result is therefore not evidence of separate origins by itself. That is the same horizon Section 14.1 and Q-011 record, and it is why this question asks about nestedness against a stated comparison rather than about trees. Q-011's answer stands over this one: no count of clusters or of roots estimates the number of origins.

#### Version 5.95: the design, the power it must show, and a prediction, written before the alignments are opened

Written on 2 December 2026. The data are the seed alignments of Rfam, release 15.1 (`Rfam.seed.gz`, 5.9 MB, last modified 3 January 2026). The file has been found and not opened. The forecast of version 5.92 for this question was: nested 0.65, cannot be told 0.20, flat 0.15.

**The groups.** A group joined by form is taken to be an Rfam family: its members are gathered by a shared structure. **Every family whose type line contains the word *ribozyme* and whose seed alignment has at least 20 sequences is taken**, by that rule and no other; how many that is, is not known as this is written. They are the kind of object Line 12 and clue 12.7 speak of: small catalytic RNAs found here and there across distant organisms.

**The controls, where the answer is known.** Four families of RNAs that cells inherit with everything else, and whose likeness must therefore be nested: 5S ribosomal RNA (RF00001), bacterial RNase P of class A (RF00010), transfer-messenger RNA (RF00023), and the small bacterial signal-recognition-particle RNA (RF00169). **If the method does not call all four nested, it is not trusted and nothing else is read from it.**

**The statistic.** For every pair of sequences, count the columns of the alignment at which both have a residue and the residues differ. If each sequence had arrived at the form on its own, the columns would be independent of each other across pairs, and that count would vary from pair to pair only as a sum of independent chances. If the sequences share a history, some pairs are close at every column and others far at every column, and the count varies more. So the statistic is **the variance of the count over pairs**, and its size is read against what the form and the composition alone give:

- **The null, which is the flat case made concrete.** The residues of each column are shuffled among the sequences that have a residue there. Two columns that form a base pair in the family's consensus structure are shuffled together, as one, so that the pairing the form requires is kept. And the shuffling is done within three groups of sequences by their content of G and C, so that a difference of composition between sequences, which is not history, is kept too. Three hundred shuffles; the inflation is the observed variance over the mean of the shuffled ones, and the p-value is the share of shuffles that reach the observed value.
- **Without the close relatives.** Two copies of one thing sampled twice are nested and say nothing. The same is computed on all sequences, and after removing sequences until no two are more than 90, 80 and 70 percent identical. **The level that is read is 80 percent.** At most 150 sequences are used, drawn with seed 20261202; a level is read only with 12 sequences or more.

**The rule, fixed now.** A family is **nested** at a level if the p-value is below 0.01 and the inflation is at least 1.25. It is **flat within the power of the test** if the p-value is at least 0.05 and a simulated descent of the same size is detected at least eight times in ten. Otherwise it **cannot be told**.

**The power, which the design must show before a flat result means anything.** For each family at the level read, sequences are evolved down a random tree with as many tips, every column with its own observed composition as the composition it tends to, at tree heights of 0.1, 0.3, 1 and 3 expected substitutions per site from root to tip; twenty simulations at each, each read by the same rule. That gives, for each family, the depth of history the test would see and the depth beyond which it is blind. A family whose simulated descents are not detected cannot come out flat; it comes out *cannot be told*.

**The program is tried first on constructed alignments:** one evolved down a tree, which it must call nested; one of sequences drawn independently from column compositions, which it must not; and one of independent sequences of two different compositions, which it must not call nested either, and which the same program with the composition groups removed must wrongly call nested, so that the reason for the groups is seen to matter.

**The prediction.**

- **N1.** All four controls are nested at the 80 percent level.
- **N2.** Of the ribozyme families that can be read at the 80 percent level, more than half are nested.
- **N3.** In the hammerhead families, the inflation falls as close relatives are removed, and at the 70 percent level it is not significant (p at least 0.01): what likeness of history they hold is among near relatives.
- **N4.** At least one ribozyme family cannot be told, for want of power.

**What each outcome would mean.** Nested likeness among the distant members of a family scattered across unrelated hosts is descent, by inheritance or by transfer, and is against reading the scatter as repeated independent arrival at one form. Flat likeness, in a family where a simulated descent is detected, is what repeated arrival predicts, and would be the first result in this repository for the convergence that Line 12 argues. *Cannot be told* is the horizon of Section 14.1 met in a measurement.

**What this cannot show, whichever way it comes out.** Sequences that fall into two or three variants of a form, each arrived at independently, also vary more than chance from pair to pair: inflation shows structure shared across sites, which is common history or a common sub-form, and this design does not tell those apart. A seed alignment is a curated set of representatives and not a sample of nature. Transfer between hosts leaves nesting just as inheritance does, so *nested* says nothing about how a family came to be scattered. And a family that is one origin whose members have since diverged past the horizon is, to this test, flat.

#### Two amendments to the design of version 5.95, made on constructed alignments before the data were opened

Written on 2 December 2026, with the file of alignments downloaded (its SHA-256 begins `41f014f4ab562862`) and not opened. Both are departures from what version 5.95 says and are recorded as such.

1. **The composition groups are finer than three.** The design said that a residue is shuffled within three groups of sequences by their content of G and C. Tried on constructed alignments of independent sequences of two different compositions, that design called all five nested: the middle group holds sequences of both compositions, and shuffling between them destroys the difference that was to be kept. A residue now moves only within a block of six sequences that are neighbours in G+C content, the blocks cut at a random place for every column. On the same five alignments this calls none nested; with no composition control at all, five of five. `python analysis/nested_or_flat.py --self-test` shows the failure of the first design and the repair.
2. **The height of the simulated descent that a flat result needs is fixed at 1** substitution per site from root to tip, detected at least eight times in ten. Version 5.95 gave the four heights and the eight in ten, and did not say at which height.

Nothing else is changed. The four predictions stand as written.

#### A third amendment, made after the first run on the data had started: the power was overstated

Written on 2 December 2026. **This one is not from before the data.** The program had been running on the alignments for about half an hour, nine families had been written out, and one line of its output had been read: a verdict of *flat within power*, with a power of 1.00 at every one of the four tree heights. A power of one at every depth was not believable, and it was wrong.

The simulated family was being tested as it came off its tree. A random tree always holds pairs that parted recently, so it was called nested every time. The data, at the level read, hold no two sequences more than 80 percent identical: their close relatives have been removed, and the simulated family's had not. A family could therefore be called flat on a power that the data never had.

**The repair.** The simulated family is made four times as large, has its close relatives removed at the same limit as the data, and is cut to the size of the data; if fewer than twelve sequences are left, the simulation counts as not detected, since such a family could not have been read at all. On a constructed alignment of 300 columns the power at height 1 falls from one to about a half, and on one of 24 columns to nothing.

**Which way it cuts.** It can only turn *flat within power* into *cannot be told*; it cannot make anything flat or nested. A flat result would have favoured the reading this paper argues, so the repair works against it. The first run was stopped and its output discarded; nothing of it is used. The statistic, the rule, the levels and the four predictions are unchanged.

#### A fourth amendment, also after the data were opened: a second model of descent, exploratory, used for no verdict

Written on 2 December 2026, before the second run. The repair of the third amendment showed something about the registered power itself. A tree of the kind first chosen, in which lineages join at random going back, has its joins crowded towards the tips: at a height of one substitution per site it keeps only about eight lineages older than the 80 percent limit, however many tips it has. Once close relatives are removed it can seldom yield a family of the size of the data, and its power says as much about that tree as about the test. **Under the registered rule, then, *flat within power* will rarely if ever be reachable.** That is accepted and the rule is not changed: the verdicts are *nested* or *cannot be told* unless the registered power is met.

Beside it, and **for no verdict**, the program now prints one more figure for each family that is not called nested: on a tree whose splits are spread through its depth (every lineage splitting at the same rate), at the height at which the sequences left after the removal of close relatives differ from each other as the data's do, how often is a descent seen? It is exploratory: it was added after the data were opened, by the party that would like the answer, and it can only make a flat reading look better supported than the registered rule allows. It is printed so that a reader can see how much of *cannot be told* is the test and how much is the choice of tree.

#### Version 5.96: the result. The test fails its own gate, and nothing is read from it

Run on 2 December 2026 on the seed alignments of Rfam 15.1, after the design of version 5.95 and its four amendments; the saved run is `analysis/nested-or-flat-results.txt`.

**The controls, at the level read.**

| Family, inherited with the cell | Sequences left | Inflation | p | Called |
| --- | --- | --- | --- | --- |
| 5S ribosomal RNA | 150 | 2.21 | 0.0033 | nested |
| Bacterial RNase P, class A | 150 | 1.68 | 0.0033 | nested |
| Small bacterial SRP RNA | 58 | 1.17 | 0.0033 | not nested: below the inflation of 1.25 the rule asks |
| Transfer-messenger RNA | 150 | 1.03 | 0.12 | not nested |

**N1 failed: two of four.** The design said: *if the method does not call all four nested, it is not trusted and nothing else is read from it.* That holds. **No verdict is drawn here about any ribozyme family.**

**What the failure is.** The two controls are missed, not mistaken: these are RNAs whose descent is not in doubt, and the test does not see it once sequences more than 80 percent identical are removed. Transfer-messenger RNA is called nested with nothing removed (inflation 1.78), barely at 90 percent (1.10) and not at all at 80 (1.03) or 70 (0.98). The likeness that history leaves is carried by the close relatives; among the distant ones it is below what this statistic can find. Two things probably add to it and neither is shown: the composition that the null keeps is itself inherited in bacteria, so keeping it keeps part of the history; and sites that change fast are saturated between distant members.

**The other predictions, for the record and not as findings.**

- **N2 failed as a prediction:** 4 of the 14 ribozyme families readable at the level cross the threshold, not more than half. Twenty families were taken by the rule; six had fewer than twelve sequences left.
- **N3 could not be tested** as it was put: no hammerhead family has twelve sequences left at 70 percent. What can be seen is that the inflation falls as close relatives are removed in one of them (1.97, 1.41, 1.16) and not steadily in another (1.86, 2.09, 1.52).
- **N4 held:** ten families cannot be told.
- **No family was flat within power,** as the fourth amendment expected. The exploratory figure on the second kind of tree is zero for every family it was computed for: at the differences the distant members actually show, a simulated descent is not seen either.

**What this is worth, which is not nothing.** It is the horizon of Section 14.1 met in a measurement, on families whose descent is known. **The absence of nested likeness among the distant members of a family is not evidence that they arrived at the form independently**: the same absence is found where the members are known to share an ancestor. An argument from *they share nothing but the form* to *independent origins*, which is the direction Line 12 and conjecture W7 lean, gets no support from a test of this kind, and would have got none whichever way the ribozyme families came out. That cuts against this paper.

**What it does not say.** That the ribozyme families are nested, or flat. That no test could tell: this one uses one number, the variance of a count, and a null that may be too strict. And it says nothing of how any family came to be scattered among hosts.

**Seen and not read.** Four ribozyme families cross the threshold at the level, among them the hammerhead family of clue 12.7 (inflation 1.52 on 14 sequences). The gate forbids reading that, and the gate was written for exactly this case: a method that misses half of what it should find has not earned a positive either.

**The forecast of version 5.92** gave *cannot be told* 0.20 for this question. The question is not closed, so it is not scored; what has happened is that one method has returned that branch.

### Q-039 · Is there one object for which all four links of the invisibility route are documented at once?

**Status:** answered · **Needs:** data · **Threads:** T-13, T-12

#### The question

**The construct, and the route it is the keystone of.** The author put a route on 1 December 2026 by which a recent beginning could sit in data already held and be invisible as a beginning: it would be built of the same molecules as everything else, it would converge on a familiar form, it would be filed into a group by that form, and it would inherit that group's assumed age.

That is a **conjunction of four links**, and this project had been arguing them one at a time. Stated as a conjunction it becomes falsifiable in a way no single link is: each link is documented somewhere in known biology, and no object is known for which all four hold together. This question asks for one.

**The construct, as twenty questions in four branches and one check.** Thirteen were already here; seven were added in version 5.30 and each says why no existing question covers it.

| Link | Question | State |
| --- | --- | --- |
| **0. The conjunction** | Q-039 Is there one object with all four links at once? | this question |
| **1. The molecules are shared, the use of them may not be** | Q-040 Which of the shared features follow from chemistry and which are inherited? | new in 5.30 |
| | Q-041 How hard has anyone looked for a genetic code that does not derive from the standard one? | new in 5.30 |
| | Q-006 Would a polymer of the other handedness be detectable at all? | open since v2.2 |
| **2. The form would be familiar** | Q-042 What is the longest structure recoverable twice from independent random pools? | new in 5.30 |
| | Q-038 Inside a group joined by form, is the likeness nested or flat? | proposed in v5.29 |
| | Q-023 Do the laboratory products share a recognisable property? | open since v3.4 |
| | Q-015 Does the number of architectures saturate while families grow? | **closed against** in v3.4 |
| **3. The filing would be wrong** | Q-037 When the catalogue is revised, does it divide or join? | answered in v5.29 |
| | Q-043 Is being unplaced a property of the object or of the effort spent on it? | new in 5.30 |
| | Q-013 Are species boundaries set by data or by a threshold? | proposed since v3.2 |
| | Q-018 Which appearance events survive a change in the definition of a lineage? | proposed since v3.2 |
| | Q-019 Can the pipeline discover the object, or only recover it? | open since v3.2 |
| | Q-002 How much of the catalogue has never been tested by sequence? | answered, one step left |
| **4. The age would be inherited** | Q-044 For every lineage with both an assumed and a measured age, what is the ratio, and what does each assumed age rest on? | new in 5.30 |
| | Q-008 Has the rate ever been zero? | open since v2.1 |
| | Q-001 At what rate do replicon lineages appear and disappear in nature? | open, the paper's central quantity |
| **The check against ourselves** | Q-045 Of the candidates closed against a separate origin, could the closing method have erred the same way? | new in 5.30 |
| | Q-011 Is the number of origins recoverable from sequence at all? | **closed**: not the historical total, ever |
| | Q-029 Does conditional replication make the category incoherent? | open since v4.1 |

#### What would close it

A table of the objects in the register and the index, each against the four links, with the entry that documents each link or the word *none*:

1. **Molecules shared**: the object uses the common bases, backbone and handedness. For most of the register this is documented and trivially true, and that is itself the point: it is no evidence either way.
2. **Form shared with a group it is filed in**: a named structural feature it holds in common with that group, and the source that reports it.
3. **Filed by that form rather than by sequence or descent**: the placement, and the method behind it, from the publication or the catalogue that made it.
4. **An age inherited from the group rather than measured**: the age in circulation for the object, and the calibration chain behind it, or the absence of any age.

Then, for any object where all four are filled: the test that would separate a recent beginning from a diverged member, which under Section 2.1 is the precursor search and nothing else.

**What a complete row would and would not show.** It would show that the route exists, that an object can satisfy every condition of invisibility at once. It would not show that the object is recent, and it is not a candidate origin: the four links are conditions under which a beginning *would* be invisible, not evidence that one is there. An object with all four is an object worth the precursor search, and that is the whole of it.

**Either answer is a result.** If no object fills all four, the route is a composite of mechanisms that do not co-occur in anything this project holds, and the paper should say so where it argues them. If several do, the paper has a shortlist for step 2 of the programme that it has never had.

#### Where it stands

**Answered in version 5.127: no object of the register or of the index has the four links documented at once, 0 of 31, and the link missing in every row is the age.** The two tables and the answer are in the sections below. As this section was first written: ~~Proposed, with no pass of its own.~~ The pieces are in the records and have never been laid in one row: the register's 21 records with their levels and signatures, the index of objects with its placements on the axis of D-0030, the clue tables of Lines 10, 12 and 13, and the run of Q-037.

The obelisks are the obvious first row, and the run of Q-037 shows the second link does not hold for the viroids: the catalogue declines to place them at all rather than placing them wrongly. Whether that is true of obelisks, which have no rank in the catalogue either, is the first thing this question would find out.

#### Steps

- [x] The four columns defined so that each can be filled only from a record or a publication, never from inference (version 5.42)
- [x] The table filled for the 21 register records, with *none* where a link is undocumented (version 5.42, a first table made before its six blockers are closed)
- [x] The same for the candidates of the index of objects placed at formation or maintenance (version 5.127: the second table, ten objects, none complete)
- [x] Any complete row carried to step 2 of the programme as the precursor search it calls for, and nothing more (version 5.127: no row of either table is complete, so nothing is carried)
- [x] If no row is complete: the consequence stated in Sections 13, 15 and 21, each of which argues one link alone (version 5.127: a dated paragraph in each)

#### Caveat

This question adds surface, which Q-030 records as this project's standing defect: the records have grown faster than the evidence for ten versions. Its defence is that it adds no claim and removes one kind of argument, the kind that holds four separate mechanisms up as though their conjunction were documented.

And the conjunction can be satisfied by a diverged member of an old group as easily as by a beginning. Every link is a condition on **what we would see**, not on what is there. That is why the table ends at the precursor search rather than at a candidate.

#### First table, version 5.42 (1 December 2026): the 21 records against the four links

Made before the six questions that block this one are closed, and from what the repository holds for each link and nothing else, with *none* where it holds nothing. A link is documented only where a record or a publication held here says so; no cell is inferred. Link 1 is taken as true, as the question itself says ("documented and trivially true, and that is itself the point: it is no evidence either way"), and is not counted.

| Record | Object | 1. The molecules are shared | 2. A form shared with the group it is filed in | 3. Filed by that form | 4. An age inherited from the group | Links 2 to 4 documented |
| --- | --- | --- | --- | --- | --- | --- |
| record M1 | Hammerhead ribozyme | taken as true, as the question says; not separately documented here | the object is the structural family itself (register, `salehiashtiani2001`) | none | none | 1 |
| record M2 | HDV-like and CPEB3 ribozymes | taken as true, as the question says; not separately documented here | the object is the structural family itself (register) | none | none | 1 |
| record M3 | Twister, pistol, hatchet | taken as true, as the question says; not separately documented here | the object is the structural family itself (register) | none | none | 1 |
| record R1 | Viroids | taken as true, as the question says; not separately documented here | Avsunviroidae: hammerhead ribozymes in the family (the atlas, case 06); Pospiviroidae: none held | families Pospiviroidae and Avsunviroidae throughout; in Riboviria in 2018b only and with no realm in 2019-2025; ICTV master lists 2015-2025 (`analysis/ictv-revisions/results.txt`); the method behind the placement is in proposals not read | none | 2 |
| record R2 | Retrozymes, described in plants by Cervera et… | taken as true, as the question says; not separately documented here | none | none | none | 0 |
| record R3 | Unassigned circular RNA set | taken as true, as the question says; not separately documented here | none | none | none | 0 |
| record R4 | DmlaVdlRNA1, grapevine | taken as true, as the question says; not separately documented here | none | none | none | 0 |
| record R5 | CCAV (contested) | taken as true, as the question says; not separately documented here | none | none | none | 0 |
| record P1 | Obelisks | taken as true, as the question says; not separately documented here | none | no rank; Section 21.1 says filed as an enigmatic taxon; no entry in the ICTV lists | none | 1 |
| record P2 | Ambiviruses | taken as true, as the question says; not separately documented here | none | phylum Ambiviricota in the realm Riboviria since 2023, 20 species; ICTV master lists 2015-2025 (`analysis/ictv-revisions/results.txt`); the method behind the placement is in proposals not read | none | 1 |
| record P3 | Zeta viruses | taken as true, as the question says; not separately documented here | none | none | none | 0 |
| record P4 | Betaviroid-like RNAs | taken as true, as the question says; not separately documented here | none | none | none | 0 |
| record P5 | Deltaviruses | taken as true, as the question says; not separately documented here | none | family Kolmioviridae in the realm Ribozyviria since 2020; the one species of *Deltavirus* had no realm in 2019; ICTV master lists 2015-2025 (`analysis/ictv-revisions/results.txt`); the method behind the placement is in proposals not read | none | 1 |
| record C1 | Parakaryon myojinensis | taken as true, as the question says; not separately documented here | none | none | none | 0 |
| record X1 | Yeast prion \[PSI+\] | not applicable: a protein state with no nucleic acid | none | none | none | 0 |
| record G1 | Borgs, linear elements of Methanoperedens archaea | taken as true, as the question says; not separately documented here | none | none | none | 0 |
| record L1 | RQ135 RNA, from an untemplated reaction | taken as true, as the question says; not separately documented here | none | none | none | 0 |
| record L2 | Template derived from a transfer RNA of E. coli | taken as true, as the question says; not separately documented here | none | none | none | 0 |
| record L3 | Replicons generated from DNA seeds by a… | taken as true, as the question says; not separately documented here | none | none | none | 0 |
| record L4 | EcorpG, an RNA obtained by template-free… | taken as true, as the question says; not separately documented here | none | none | none | 0 |
| record K1 | Two products of the same line of work, grouped… | taken as true, as the question says; not separately documented here | none | none | none | 0 |

**The count.** Rows with links 2, 3 and 4 all documented, which with link 1 taken as true is the conjunction: **0 of 21.** Rows with link 4, an age inherited from a group, documented: **0 of 21.** Rows with two of the three documented: record R1.

**What it says.**

1. **No object of the register has the conjunction documented, and the missing link is the same for every one: the age.** No record has an age in circulation, with its calibration chain, held here. The first pass of Q-044 found that the paper's own record holds one pair of ages for one lineage, the tuberculosis bacterium, which is not an object of the register. The cell that would complete the nearest row, viroids, is the one Q-044 says cannot be built from this record.
2. **Link 3 is documented for 4 records, and for the viroids it documents an absence.** The catalogue files the viroids into two families of their own and, from 2019 on, into no realm (Q-037, Q-043). The route's third link needs a group whose age could be inherited; for the viroids the only group above their families is the absence of one. That is a result against this row: the filing that the viroids received is not the filing that would pass them an age.
3. **Link 2 is documented for 4 records, three of them because the object is the structural family.** For a ribozyme family the shared form is the definition, and the link is satisfied by construction and says nothing about invisibility.
4. **The route is documented link by link and not as a conjunction, as the question supposed.** What this table adds is that the conjunction fails first at link 4, which no question yet has the means to fill; and that the nearest row to completion, R1, documents link 3 as an absence of placement above its families.

**What it does not say.** That the conjunction cannot be satisfied, or that any object is recent. A diverged member of an old group satisfies every link as easily as a beginning. The table is empty where the repository is, and the repository was not searched for ages: Q-044 is what would fill the last column, and the candidates of the index at formation or maintenance have not been tabled.

#### Stated in the paper, version 5.61

The author decided on 1 December 2026 that the construct is stated in Section 24.7 beside the two questions that would do most, **as a conjunction of four links documented separately and not together, whose last link no question can yet fill, and without a conjecture of its own.** The paragraph is in the section. This question stays where it stands: the table for the candidates of the index and the carrying of any complete row to step 2 are still to do, and no row is complete.

#### Re-blocked in version 5.61, on the author's decision

Q-039 was blocked by six questions, Q-040, Q-042, Q-043, Q-044, Q-045 and Q-038, and four of them (Q-042, Q-043, Q-044, Q-045) have had a first pass and its table is made. The author decided on 1 December 2026 that it is blocked by **Q-040 and Q-038 only.** The other four stay what they were, questions whose results the table uses, and their edges to this question are cut. Q-042 still blocks Q-038, so that its result reaches this question through that one. **What this does not do:** it does not make the table complete or any of the four answered; it makes the graph say what the question actually waits for.

#### Second table, version 5.127 (2 December 2026): the ten objects of the index placed at formation or maintenance

Made as the first was, from what the repository holds for each link and nothing else, with *none* where it holds nothing. The ten are every entry of the index whose step is formation or maintenance.

| Entry | Object | 1. The molecules are shared | 2. A form shared with the group it is filed in | 3. Filed by that form | 4. An age inherited from the group | Links 2 to 4 documented |
| --- | --- | --- | --- | --- | --- | --- |
| ENT-022 | Aster-like nanoparticles | the entry names no nucleic acid | none: filed in no group | none | none | 0 |
| ENT-023 | Marine microgels and transparent exopolymer particles | not applicable: polymers, "biosphere-derived building blocks" | none: filed in no group | none | none | 0 |
| ENT-024 | Prochlorococcus extracellular vesicles | not stated in the entry: "Products of known cells" | none: filed in no group | none | none | 0 |
| ENT-038 | Nanobacteria, mineral and fetuin particles | not applicable: mineral and protein | a form taken for cells: the entry has them found to be mineral and protein complexes "rather than bacterial cells" | none: by the account of a paper read here (`uwins1998`) they were placed among bacteria by a sequence attributed to them, as "members of the alpha2 subgroup of the Proteobacteriaceae", and not by form; the placement did not last | none | 1 |
| ENT-041 | Mineral-organic particles in incubated natural water | not applicable: "The authors identify them as nonliving" | none: filed in no group | none | none | 0 |
| ENT-042 | Carbon-sulphur organic structures | not applicable | none: filed in no group | none | none | 0 |
| ENT-043 | Chemical gardens | not applicable: mineral | none: they "can resemble putative microfossils", which is a likeness to a group they are not filed in | none | none | 0 |
| ENT-044 | Bacterial extracellular vesicles and other particles | not stated in the entry | none: filed in no group | none | none | 0 |
| ENT-050 | Droplets fed with a fuel | not applicable: made in a laboratory | none | none | none | 0 |
| ENT-052 | Droplets carrying supplied DNA that does not copy | the DNA is supplied: "noncopying supplied DNA" | none | none | none | 0 |

**The count.** Rows with links 2, 3 and 4 all documented: **0 of 10.** Rows with link 4: **0 of 10.** Over both tables: **0 of 31.**

**What it says.**

1. **The route is a route for things that are filed, and nine of these ten are filed nowhere.** A particle, a gel or a droplet with no heredity shown has no group of descent to be placed in by its form and no age to take over from one. The rows are empty because the conjunction does not apply to them, which the question's own wording allowed for: the links are conditions on what would be seen of a replicator in a catalogue.
2. **The one object of the ten that was placed among organisms was placed by a sequence, and the placement did not last.** The nanobacteria were given a place among bacteria on a sequence attributed to them, and were then found to be mineral and protein. That is the opposite of the route: a thing that was not a lineage taken for one, and corrected by measuring what it is made of.
3. **Over the 31 objects the conjunction is documented for none, and it fails first at the same link.** No object of the register or of the index has an age in circulation, with what it rests on, held here.

#### Answered in version 5.127: no, in what this repository holds

**No object of the register or of the index has the four links documented at once.** Nothing is carried to step 2 of the programme as a precursor search on this ground, since no row is complete. The consequence is stated where the links are argued singly: in Section 13 for the age, Section 15 for the form and Section 21 for the filing, each in a dated paragraph, beside Section 24.7, which has stated the construct since version 5.61.

**What the answer is not.** It is an answer about the records. The fourth column is empty because no question here has yet found an age in circulation for an object of the register together with what that age rests on (Q-044), and an object could have all four links and not be in either table. And a full row would not have shown a beginning: every link is a condition on what would be seen.

**The forecast of 1 December 2026** gave 0.90 to this outcome, on the ground that the first table already had 0 of 21.

### Q-040 · Which features shared by all known life follow from chemistry, and which are inherited?

**Status:** answered · **Needs:** data · **Threads:** T-12, T-07

#### The question

Raised by the author on 1 December 2026: all organisms have the same RNA and DNA, so perhaps those arise under particular conditions.

The observation splits in two, and this project has never separated them. The **material** is shared: four bases, a sugar-phosphate backbone, one handedness. The **use** of the material is also shared: one genetic code, one ribosome, one direction of synthesis. For the hypothesis the two have opposite consequences. A shared material that chemistry forces is no evidence of common descent, and it is the reason a new beginning would not look alien (Section 16.5). A shared use that chemistry does not force is evidence of common descent, and it is the reason the tree holds together.

So the question is not whether the molecules are shared but **which of the shared features a second, independent beginning would have to arrive at anyway**, and which it would be free to do differently.

#### What the records already hold, by feature

Each row is what this project holds today, with how far its source was read. Nothing in this table was assembled for this question before version 5.30.

| Shared feature | Forced by chemistry, or inherited? | What the records hold |
| --- | --- | --- |
| The bases of DNA and RNA | Available without life | All five bases found in samples returned from an asteroid, kept from the Earth's biosphere (clue 12.4, in its source) |
| Polymers forming at all | Available without life | Chains averaging 100 to 300 nucleotides form on rock glasses (clue 1.6, in part) |
| One handedness | **Not forced** | The same asteroid samples: the chiral non-protein amino acids were "racemic or nearly so", and the source says the left-handedness of life "may not be due to bias in prebiotic molecules delivered by impacts" (clue 12.4). Mirror-image DNA is copied in the laboratory by a mirror-image polymerase (`mirrorimagepcr`, full text) |
| Short functional folds | Available without life | The commonest self-cleaving RNA structure is recovered from random sequence under near-physiological conditions (clue 12.1, in its source) |
| The genetic code | **Not forced, and the question of how hard anyone looked is Q-041** | Over 30 lineages use variants, and every variant examined derives from the standard code (Section 2.2). Chemical affinity accounts for about 21 percent of codon assignments at most, and numerous more error-robust codes exist (clue 12.5, certainty C, disputed) |
| The machinery that reads the code | **Inherited** | The components of translation are related in all cells, and that is the foundation of the tree (Section 10.3) |
| The machinery that copies DNA | **Inherited twice** | The replicative polymerases and primases of bacteria are "non-homologous" to those of archaea and eukaryotes, and the source proposes that double-stranded DNA replication "evolved independently in the bacterial and archaeal/eukaryotic lineages" (clue 4.3, A2, in its source) |

**The row that does most work is the last.** It is this project's own best case for the author's reading: one molecule, DNA, taken up twice with two unrelated machines, inside a descent nobody disputes. It shows that sharing a molecule is not sharing an ancestor for that molecule's use. It also shows the limit of the argument, because what the source infers is a common ancestor that had DNA and did not replicate it as cells do, not two origins of life.

#### Where it stands

**Answered in version 5.149, from the records alone, and the answer narrows one of the paper's own sentences.** Of seven features shared by all known life, none can be placed as forced by chemistry on anything held here. Three are shown to be available without life: the bases, polymers forming at all, and a short functional fold. Four are contingent: one handedness, the genetic code, the machinery that reads it and the machinery that copies DNA. So a second beginning would share the building blocks and short folds of known life, and would share its handedness, its code and its machinery only by taking them from the life around it. Section 16.5 said such a system would look like a poorly known relative; it would in its chemistry and not in its genes.

What is left: the row on the genetic code waits on Q-041, the row on the reading machinery rests on a sentence of the paper with no entry behind it, and six of the seven rows rest on a source read as an abstract.

#### What would close it

Each shared feature placed in one of three classes, with the source that places it:

- **forced**: a second beginning in this biosphere would arrive at it, and its presence is no evidence of descent
- **contingent**: alternatives exist or are demonstrated, so its presence is evidence of descent
- **unmeasured**: no experiment separates the two, with what would

And then the consequence stated where the paper argues from likeness: in Section 15.2's table of where convergence stops, which is this paper's own and carries no sources per row, and in Section 16.5.

#### Steps

- [x] The table above completed from the records, every cell citing an entry, and marked where the cell is this paper's inference (version 5.149: three features unmeasured, four contingent, none forced)
- [x] For each feature in the contingent class: what a second beginning doing it differently would look like in data already held, and which step of the programme would see it (version 5.149: steps 5, 6, 7 and 8 of Section 18.1, and Q-006, Q-041 and Q-048)
- [x] Section 15.2's table given a source per row, or marked as the authors' judgement (version 5.149; one row corrected, which had cited a clue withdrawn in version 5.77)
- [x] The handedness row carried into Q-006 as the measurement it needs: an enantiomeric measurement on an environmental polymer fraction, which Q-006 holds as a step and nobody has reported (version 5.149: named in that step of Q-006)

#### Caveat

**This question cannot support the paper's title claim and must not be read as doing so.** A feature forced by chemistry is shared by a second beginning *inside a biosphere that already supplies the material*, which is strength S2 at most and S1 in most readings. Abiogenesis in the strong sense is not reached by anything in the table, and clue 4.3 is about two lineages of cells, both of which descend from a common ancestor.

And *forced* is the hardest class to establish. That a structure is recoverable from a random pool at forty nucleotides says nothing about four hundred, which is the gap Q-042 measures. The honest default for every row is **unmeasured**.

#### The table completed and the classes placed, from the records (version 5.149)

All four steps of this question, done from what the repository holds and from nothing fetched. Every class below is this project's placing; the Caveat's rule was followed, that the default for a row is *unmeasured*.

| Shared feature | Class | The entry it rests on, and how far its source was read | Whose statement |
| --- | --- | --- | --- |
| The bases of DNA and RNA | **unmeasured.** Shown to form without life; not shown that others do not form as readily | clue 12.4, `glavin2025`, abstract; found | the finding is the source's, the class this paper's |
| Polymers forming at all | **unmeasured.** Shown once, on one kind of rock glass, and disputed | clue 1.6, `jerome2022`, abstract; found in part | the same |
| Short functional folds | **unmeasured.** One motif recovered from random sequence; a pool is counted to hold a run of 21 to 30 fixed positions, which is a computation | clue 12.1, `salehiashtiani2001`, abstract; found. `analysis/pool_arithmetic.py` | the finding is the source's; the count and the class are this paper's |
| One handedness | **contingent.** The other hand forms and is copied | clue 12.4: the chiral amino acids of the sample were "racemic or nearly so", and the handedness of life "may not be due to bias in prebiotic molecules delivered by impacts" (abstract). `mirrorimagepcr`, full text | the sources' |
| The genetic code | **contingent.** Variants exist in over 30 lineages | clue 4.4, `shulgina2021`, full text; found. That every variant derives from the standard code is that clue's standard explanation, and no sentence of a source read has been set against it (version 5.137). Clue 12.5, abstracts, certainty C | the count is the source's; the derivation is unverified here, and how hard anyone looked for another is Q-041 |
| The machinery that reads the code | **contingent** in this question's sense, that its presence is evidence of descent; no alternative is known | Section 10.3: "The universal genes of living cells are related to each other by descent." No clue is cited there | this paper's sentence, with no entry behind it |
| The machinery that copies DNA | **contingent.** Two unrelated versions exist | clue 4.3, `leipe1999`, abstract; found: the replication of double-stranded DNA "evolved independently in the bacterial and archaeal/eukaryotic lineages" | the source's |

**The count.** Of seven features none is placed as forced. Three are shown to be available without life and are unmeasured beyond that; four are contingent, of which one rests on a sentence of this paper with no entry behind it.

**For each contingent feature, what a second beginning doing it differently would look like, and what would see it.**

- *One handedness.* Polymers of the mirror-image units. Nothing in data already held would show them, because sequencing reads one hand only (clue 6.1). Step 8 of the programme, the calibration of the blind spot, and the chiral measurement that Q-006 holds as a step and nobody has reported.
- *The genetic code.* A genome whose genes make sense only under a code that cannot be reached from the standard one by reassigning codons. In data already held it would lie among the coherent sequence with no hallmark genes that step 7 screens for; step 5 maps departures from the standard code. Whether the methods that infer a code could see one in a genome with no recognisable protein is Q-041.
- *The machinery that reads the code.* A lineage with no ribosomal genes of the known family. Step 7, which asks for sequence "with no ribosomal, universal or viral hallmark genes and no structural relatives".
- *The machinery that copies DNA.* It already exists in two unrelated versions inside one descent. A third would be a replicative polymerase related to neither. Step 6, the census of core systems in two unrelated versions, which is Q-048.

**The consequence, where the paper argues from likeness.** Section 15.2's table now has a source for each row or is marked as the authors' judgement, and one of its rows is corrected: it cited clue 12.6 for two lineages reaching a small genome independently, which that clue withdrew in version 5.77. Section 16.5 says that a new system "looks like a poorly known relative". By this table that holds for its building blocks and its short folds and no further, and Section 16.5 now says so.

**Version 5.150:** question Q-041, on which the row on the genetic code waited, is answered. The surveys could not have seen a code that shares nothing with the standard one. So that row stays *contingent* on the variants that exist, and whether an unrelated code exists is unmeasured.

### Q-041 · How hard has anyone looked for a genetic code that does not derive from the standard one, and could the search have found it?

**Status:** answered · **Needs:** data · **Threads:** T-06, T-07

#### The question

Section 2.2 states, as the standard view's prediction and as the state of the evidence, that **every variant genetic code examined derives from the standard code by reassignment**. It is one of the strongest statements in the paper against its own hypothesis, and it is a statement about a search.

This question asks what the search was. A code is read from sequence by a method, and the methods in use infer the meaning of each codon by comparison with known proteins. A code that derives from the standard one is exactly what such a method can resolve. A code that does not share the standard assignments has no reference to be compared against, and whether the method would return it, return nothing, or return an artefact is not stated anywhere in this project's records.

It is Line 6's question applied to the one feature the paper concedes most completely. Clue 6.1 makes the same argument for the handedness of the polymer: the enzymes that sequence are specific to one handedness, so the survey of the biosphere is a survey of what those enzymes read. Nobody has asked it of the code.

#### What the records hold

- A computational method surveyed the codes of over 250,000 bacterial and archaeal genomes and reported five reassignments of arginine codons, the first sense-codon changes found in bacteria (`shulgina2021`, abstract, clue 4.4). Its own account of itself is that it predicts "the amino acid decoding of each codon from nucleotide sequence data".
- One protist has reassigned all three stop codons, and the mechanism was traced to a shortened transfer RNA (`kachale2023`, abstract).
- Some phages use codes "predicted to be incompatible with bacterial translation systems", and such recoding "has evolved several times in closely related lineages" (`borges2022`, abstract).
- An engineered bacterium with a swapped code resists viral infection and does not exchange genetic information (clue 6.5, A2, found in part). Section 16.6 reads the code as a standard that admits exchange, so a system outside it is cut off and stays small and unseen.

Every one of these is a departure **measured against** the standard code. None is a search for something with no such reference.

#### Where it stands

**Answered in version 5.150, from the full texts of the two methods, and it narrows a sentence the paper leaned on.** The surveys that found every variant genetic code to derive from the standard one read a code by first translating the sequence under the standard code and aligning known protein families to it. Their authors say that protein domains "could fail to align in organisms using radically different genetic codes", and that a code is found "provided that homologous domains are found". So the search could not have returned a code that shares nothing with the standard one in a genome with no recognisable protein. Section 2.2 is narrowed to what was examined, and step 5 of the programme, which hoped to recognise a second lineage by its code, is narrowed with it.

It shows nothing about whether such a code exists. What is left: a spike-in, which needs tools that are not on this machine, and a search for a third method.

#### What would close it

For the methods that have surveyed codes at scale, taken from their own publications:

1. **What the method takes as given.** Whether it assumes the standard assignment of any codon, the standard set of twenty amino acids, the standard start and stop, or homology to known proteins.
2. **What it does with a sequence that shares none of them.** Reported if the publication reports it; recorded as unreported otherwise.
3. **A floor, if one can be computed.** The fraction of a genome that would have to match known proteins for the method to return any code at all.
4. **The statement in Section 2.2 then narrowed to what the search supports**, which may be: every variant code *detectable by comparison with the standard code* derives from it.

**A negative result is as useful.** If the methods are shown able to return a code with no standard reference, then Section 2.2's sentence stands as written, and that is a real strengthening of the objection to this paper.

#### Steps

- [x] The two or three methods that have surveyed codes at scale identified, with the publications read at least as abstracts (version 5.150: two, both from their full texts, searched and not read through)
- [x] For each: what it assumes, recorded in its authors' words (version 5.150: a first translation under the standard code, likeness to known protein families, and the twenty amino acids)
- [x] Whether any publication reports what the method does with sequence that has no detectable homology (version 5.150: both say it would return nothing, and neither reports trying)
- [x] Section 2.2's sentence narrowed to what the search supports, or confirmed as written, and the result marked in clue 4.4 under `Against the source` (version 5.150: narrowed)
- [ ] The spike-in form, if it is cheap: a constructed sequence under a code with no standard assignments, run through a published pipeline, recording what it returns (version 5.150: not cheap here; it needs the program that aligns domain models and the collection of models, and neither is on this machine)

#### Caveat

This asks about a detection limit, so a positive answer gives a weaker statement and not a candidate. It would say that the absence of unrelated codes is partly a property of how codes are read, which is Line 6's argument and proves nothing about what is there.

And the question cuts against this paper too. If a code outside the standard one cannot be read, then the paper's own hope of recognising a second lineage by its code (step 5 of the programme) is weaker than Section 18 presents it, and that cost belongs in Section 18 wherever this question is answered.

#### The two surveys, in their authors' words (version 5.150)

The forecast for this question was written on 1 December 2026, before either method was read: 0.75 that the surveys of codes assume the standard one and could not find a code not derived from it, 0.25 that they could have found it and did not.

Two methods have read the genetic code of genomes at scale. Both papers are open and both were read from their full texts: `shulgina2021`, held since version 5.76, whose method is named Codetta, and `dutilh2011`, fetched for this pass, whose method is named FACIL. The first was searched for what it takes as given and its passages on method and limits were read; the second was searched in the same way. Neither was read through.

**1. What each takes as given.**

| | Codetta (`shulgina2021`) | FACIL (`dutilh2011`) |
| --- | --- | --- |
| A first reading of the sequence under the standard code | "We align Pfam profile HMMs to a six-frame standard genetic code translation of the input DNA/RNA sequence using the HMMER hmmscan program" | protein domain models are run "against a provisional six-frame translation of the DNA" |
| Likeness to protein families already known | the collection of domain models it aligns to is one "which are expected to align to about 50% of coding regions in a genome" | codes can be identified "provided that homologous domains are found" |
| The twenty amino acids | each column of a domain model "has a characteristic emission probability for each of the 20 canonical amino acids"; hits to proteins holding the two known further amino acids were left out: "We excluded hits to five classes of Pfam models including mitochondrial proteins, viral proteins, selenoproteins, pyrrolysine-containing proteins" | "The homology-based prediction creates a matrix of 64 codons by 20 AAs for each DNA molecule" |

**2. What each does with a sequence that shares none of this.** Both say it themselves. The first: "Since we rely on a preliminary standard code translation, conserved protein domains could fail to align in organisms using radically different genetic codes." A codon with too little aligned to it is returned without a meaning: such an "assignment tends to happen if the codon is rare, with few aligned Pfam consensus columns on which to base the inference". The second says a code is found "even for organisms that are taxonomically divergent from known species, provided that homologous domains are found." Neither paper reports running the method on a sequence built to share nothing with known proteins.

**3. A floor.** Not computed in what was read. The first paper measures how many aligned positions a codon needs before it is given a meaning, in a supplementary figure that was not read.

**4. What the survey was.** The larger one is described by its authors so: "We surveyed the genetic code usage of over 250,000 bacterial and archaeal genome sequences in GenBank". It is a survey of the meaning of each codon in genomes whose proteins are like proteins already known, read first under the standard code. It can find a codon given a new meaning. It cannot return a code in a genome whose proteins are like none known, and its authors say it could fail on a code that differs radically. So the sentence of Section 2.2, that every variant code examined derives from the standard code, is true of what was examined, and what was examined is what such a method can read. Section 2.2 is narrowed to that.

**The forecast.** The first branch came, on the authors' own words.

**What it costs this paper,** as the Caveat said it would. Step 5 of the programme hopes to recognise a second lineage by its code. By these two papers a code is read only through proteins that are already recognised, so step 5 can map departures inside the known families and nothing outside them. That is now written in Section 18.1.

**What it does not show.** That any such code exists. An absence that could not have been seen is not evidence of a presence, and this is Line 6's argument and no more. And the two methods are the two this project knows of; no search was made for a third.

**Not done.** The spike-in of the last step, a made-up sequence under a code with no standard assignment run through one of these methods. It is not cheap here: it needs the program that aligns the domain models and the collection of models, and neither is on this machine.

### Q-042 · What is the longest functional structure recoverable twice from independent random pools?

**Status:** proposed · **Needs:** laboratory, data · **Threads:** T-12

#### The question

Line 12 turns on a length. At the scale of a short motif, independent selections arrive at the same structure, demonstrated in a test tube. At the scale of a ribosomal RNA, about 1,500 nucleotides, they cannot: the number of sequences of that length is beyond any pool. Between the two lies a threshold, and **the objects this paper relies on sit in the unmeasured interval**: a viroid at 399 nucleotides, an obelisk at about 1,000.

The quantity has been named in this project since version 2.2, as conjecture W15 and as step 9 of the programme. **No question has ever held it**, which is why it is added here: the programme names a measurement that the question graph does not carry, so nothing schedules it and nothing records what it would cost.

#### Why it is the hinge of the construct

Q-039 sets out four links by which a recent beginning would be invisible. The first two, that it would look familiar and be filed by that likeness, both require that convergence reach the length of the object in question. Measure the threshold and one of two things follows:

- **The threshold is above 400 nucleotides.** Then a viroid-sized structure can be arrived at twice, the shared hammerhead motif of clue 12.2 is the expected outcome rather than evidence of relationship, and Q-038's flat-likeness branch becomes a real possibility.
- **The threshold is well below 400.** Then anything of viroid size that shares a structure with another shares it by descent, Line 12 cannot carry the weight Sections 15.3 and 16.5 put on it, and the construct of Q-039 loses its first two links for every object this paper holds.

The second outcome is the more likely on what is known, and it would cut against the paper. That is the reason to measure it rather than argue it.

#### What would close it

Independent in vitro selections from separate random pools, run for a defined activity, with the longest structure recovered more than once reported as a length. Published selections may already supply part of it: every selection that recovered a known motif from a random pool is one trial, and the lengths are in those publications.

A bound from published work would be enough to start: the longest structure that any two independent selections have been reported to recover, with the pool size and the activity selected for, which fixes a floor below which the threshold cannot be.

#### Steps

- [ ] The floor assembled from published selections: for each, the activity, the pool size, the length of the structure recovered, and whether another selection recovered the same one
- [x] The arithmetic of what a pool can sample written out, so that the ceiling of 1,500 nucleotides in Section 15.2 has a stated basis instead of being an assertion (version 5.128: `analysis/pool_arithmetic.py`; the basis is the number of positions that must be right, about 21 to 30 for a laboratory pool)
- [x] Where 399 and about 1,000 nucleotides fall relative to the floor and the ceiling, stated plainly (version 5.128: beyond any laboratory pool if more than eight and three in a hundred of their positions must be right together; how many must is not held here)
- [ ] [laboratory] If the interval is still open: two independent selections from separate pools for one activity, at a length above the floor
- [ ] The consequence written into Sections 15.2, 15.3 and 16.5, including the case where the threshold proves low, which weakens all three

#### Caveat

A structure recovered twice from random pools under selection is recovered under conditions chosen to recover it. Nature has no experimenter, and a threshold measured this way is an upper bound on what convergence can reach, not a statement that it reaches it anywhere.

And a length is not a diagnosis. Even above the threshold, a shared structure at 400 nucleotides is consistent with descent as well as with convergence, which is what Q-038 exists to separate and what Q-011 has already shown cannot be settled by counting.

#### First pass, version 5.41 (1 December 2026): what the abstracts of published selections hold

The question's smaller step is a floor, *the longest structure that any two independent selections have been reported to recover, with the pool size and the activity selected for*. It was searched for in Europe PMC under six sets of the words that would describe it (`sources/abstracts/q042-2026-12-01.json` holds the queries, the hit counts and every record). **The six returned six distinct works.** Four bear on the question and are read as abstracts; the other two, both of 2026, are by their titles about choosing and validating aptamers for biosensors and about aptamers for voriconazole, and were not read.

| Work | What was selected, and how many times | A length in the abstract | Independent recovery of one structure |
| --- | --- | --- | --- |
| `salehiashtiani2001` (held) | Self-cleaving RNAs from an unbiased sample of random sequences | None | The hammerhead motif is "the most common (and thus the simplest) RNA structure capable of self-cleavage at biologically observed rates"; the number of independent selections is not stated |
| `wilson1998` | Aptamers that bind biotin, from random pools | The motif has 14 highly conserved base-paired nucleotides; its total length is not given | "A simple pseudoknot containing an adenosine-rich loop accounts for binding in all independently derived aptamers selected to bind biotin" |
| `legiewicz2005` | **Eleven independent selections** for the simplest isoleucine aptamer, with contiguous randomized tracts of 16, 22, 26, 50, 70 and 90 nucleotides | The tracts are given and the motif is "an asymmetric internal loop", which is shorter than any of them | The motif "dominates all selections except with the shortest tract, 16 contiguous randomized nucleotides" |
| `nehdi2006` | Variants of the antigenomic HDV ribozyme, from a pool randomized at 25 positions | 25 positions randomized; the ribozyme's length is not in the abstract | **Not recovered from random sequence.** The authors read the structure as rare in sequence space |

**What this gives, and it is not the floor.** No abstract states both that one structure was recovered from independent selections *and* how long that structure is. The independent recoveries reported are of motifs that are short by the abstract's own description, an internal loop and a pseudoknot with 14 conserved pairs, from pools of tracts up to 90 nucleotides. **No structure of the length of a viroid, 250 to 400 nucleotides, has been reported in any abstract found here as recovered twice,** and the paper's 399 is not placed against a floor by anything here. That is an absence with its queries, and it is the absence of an answer in abstracts and not of a result in the literature.

**What it gives instead, and it bears on the form of the question.** The two structures of similar size that the abstracts hold are not alike in how easily they are reached. The hammerhead is the most common self-cleaving structure in a random sample; the HDV ribozyme, which the register puts at 70 to 90 nucleotides (record M2), is called by its own selection's authors a rare event, and they write that "just because a self-cleaving RNA motif is small does not imply that it occurs easily". **A threshold in length does not capture that.** What would is the abundance of a motif in random sequence, which differs by orders of magnitude between motifs of the same size, and which `legiewicz2005` measures by an estimated apparent initial abundance for one motif and finds depends on the length of the random tract, 20- to 40-fold more frequent at 50 or 70 nucleotides than at any other length. Whether the question's quantity should be a length or an abundance is a reformulation, and it is left for its own decision (`TODO.md`).

**Caveats of the pass.** Four abstracts from six queries of one service; the lengths are in the full texts, which are closed or not read; and a search under the words one expects of the report is biased against the report that uses other words.

#### Steps taken

- [x] A first search for published selections, with its queries, kept as received
- [ ] The longest structure recovered by two independent selections, with the pool size and the activity (not stated in any abstract found; needs the full texts of the hammerhead and biotin papers)

#### Decided in version 5.63: the length stays as a ceiling

The author decided on 1 December 2026 to keep the quantity of this question as a **length, a ceiling on what is certain**, and not to replace it by a per-motif abundance, which would have been a new question and a reformulation of a falsifier. Section 15.3 says that the threshold in length may be the wrong variable, as the first pass found: two motifs of similar size reached with very different ease. What stays open is the per-motif abundance as a measurement of difficulty, which no question holds.

#### Version 5.128: the arithmetic of what a pool can hold, and what it makes of the ceiling

Section 15.2 says that a ribosomal RNA of about 1,500 nucleotides cannot be recovered twice, because "there are 4^1500 sequences of that length, which no pool can sample". The steps of this question have asked since version 5.30 for that arithmetic to be written out. It is `analysis/pool_arithmetic.py`, with its saved run beside it. **Nothing in it is measured.** It counts, on assumptions the script states: sequences drawn at random with four letters equally likely, pools of a million million to ten thousand million million molecules, which are the script's own choices and not figures from a source held here, and a structure taken as a run of positions that must each hold one given letter.

| | A pool of 10^12 | 10^14 | 10^16 | One mole |
| --- | --- | --- | --- | --- |
| The longest sequence of which the pool holds every variant | 19 nucleotides | 23 | 26 | 39 |
| The longest run of fixed positions expected once in the pool, anywhere along a random tract of 100 | 23 | 26 | 29 | 42 |

One copy of every sequence of 40 nucleotides weighs some tens of kilograms; of 100 nucleotides, 10^13 times the Earth.

**So the figure in Section 15.2 is right and its reason is not the one that carries it.** No pool samples the sequences of 1,500 nucleotides; no pool samples those of 100 either. What a pool can hold is set by the number of positions that must be right together, about 21 to 30 for a laboratory pool and 43 for a mole of molecules, and the rest of the molecule is free. **The count turns on how many positions must be right, and not on how long the molecule is.**

**Where 399 and about 1,000 fall.** A viroid of 399 nucleotides is beyond what any laboratory pool is expected to hold if more than 30 of its positions must be right together, which is eight in every hundred; an obelisk of about 1,000 if more than three in every hundred; a ribosomal RNA if more than two. How many positions of a viroid or of an obelisk must be right together is not a figure this repository holds. The floor, from the first pass, is a motif with 14 conserved pairs recovered in every independent selection for one activity, which is inside the range the arithmetic allows.

**What this does to the question.** The author decided in version 5.63 that the quantity stays a length, as a ceiling on what is certain, and that stands: this pass changes no criterion. It gives the ceiling its basis and says what the basis is a ceiling on. In length the certain part ends near 40 nucleotides, for a sequence every position of which must be right. Above that, nothing is certain from length alone in either direction, and the interval the paper calls unmeasured is an interval in constrained positions.

**What it does not show.** A real motif is easier to find than a run of fixed letters: it accepts several letters at many positions, its parts can sit apart, and it can be built in more than one way; the count is a bound from the hard side. And a structure made of several small parts, each within reach, joined afterwards, is not counted at all.

### Q-043 · Is being left unplaced a property of the object or of the effort spent on it, and does the unplaced set grow or shrink?

**Status:** answered · **Needs:** data · **Threads:** T-13, T-04

#### The question

The run of Q-037 in version 5.29 produced a result nobody had predicted, and it is the reason for this question. The catalogue of viruses does not file the small replicators this paper relies on into a wrong group. **It declines to file them at all.** In the list of 2018b the 32 viroid species and the one species of the genus *Deltavirus* were placed in Riboviria, the realm of RNA viruses that encode their own polymerase. In the list of 2019 all 33 were taken out of it and given no realm. The deltaviruses received a realm of their own the year after. The viroids have had none since.

So the author's second link, that a new beginning is filed wrongly, does not describe what the catalogue does with these objects. Something else does: they are held in a category defined by the absence of a placement. Section 21 already says the catalogue "is negative where it should be positive" and that whole categories are defined by absence. What it does not say is whether an object stays unplaced because of what it is, or because of how much work has been done on it.

The two differ in a way that can be measured over time. If being unplaced is a property of the object, the unplaced set is stable: things enter it on discovery and stay. If it is a property of effort, the set empties as work is done, and the rate at which it empties is the rate at which *unplaceable* turns out to have meant *not yet placed*.

#### Where it stands

**Answered in version 5.140, and the sentence this question opened on was this project's misreading.** The set of species with no taxon at a rank does not empty steadily (version 5.38), so being unplaced is not simply a stage of work. But the one case the paper cared about, the viroids taken out of a realm in 2019, was the correction of a clerical error: the committee's document says their inclusion had never been proposed, intended or discussed. They are left out of the realm of RNA viruses by its criterion, a polymerase of the virus's own, which is a property of the object, and no realm has been proposed for them, which is a matter of effort. Of the other 221 movements out of a placement in ten years, 218 are tailed phages left without an order or a family when the committee abolished its families made by form, as not monophyletic, or promoted a family to an order.

What is left is work: ~~eleven of the seventeen proposals named were not fetched, three of the six fetched were not read through,~~ 14 of the seventeen proposals named were not fetched (**corrected in version 5.147** from eleven, a miscount), those fetched have since been read in their bodies, and no catalogue other than this one was looked at.

#### What would close it

From the twelve master species lists already held and checksummed for Q-037, and from the equivalent for other codes if they publish one:

1. **The unplaced set per release**, at each rank: how many species have no taxon at that rank, as a count and as a share.
2. **Its fate**: of the species unplaced at a rank in one release, how many are placed in the next, how many stay unplaced, and how many are abolished. A half-life, if the numbers support one.
3. **Which way across the boundary**: species placed after being unplaced against species unplaced after being placed. The viroids went the second way in 2019, and whether that is rare is unknown.
4. **The share of the unplaced that are small replicators**, so that the question of whether this is about these objects or about the catalogue as a whole can be answered.

The script of Q-037 already follows every species between lists and already counts first assignments and unassignments per rank; this is a report it does not print rather than a new analysis.

#### What each answer would mean

- **The set empties steadily.** Then being unplaced is a stage of work, the viroids' lack of a realm says nothing about them, and Section 21's argument from empty categories is weaker than it reads. This is the outcome that cuts against the paper.
- **The set is stable, and things leave it only when a new rank is invented for them.** Then the catalogue has a standing residue it cannot place with the ranks it has, which is what Section 21 claims, and the residue is where this paper should look. The deltaviruses are one case: they left the unplaced set by the creation of a realm of their own in 2020.
- **Movement runs both ways.** Then a placement is not a ratchet, and an age or an affinity inherited from a placement is worth less than Section 13 assumes, which bears on Q-044.

#### Steps

- [x] The unplaced count per release per rank printed by `analysis/ictv_revisions.py`, with the saved run updated (version 5.38, `--unplaced`)
- [x] The fate of each unplaced species followed to the next release, and a half-life computed or its absence stated (absent: between revisions almost nothing moves, at them almost everything does)
- [x] Movements out of a placement into no placement listed in full, with the proposal each list names (counted per pair and rank in version 5.38; listed by species in version 5.140, 254 movements with 17 proposals named, six of them fetched and three read through)
- [x] Whether the unplaced set is concentrated in small replicators or spread across the catalogue (enriched thirty-four times, and not the main residue)
- [x] The consequence written into Section 21, including the case where the set empties steadily (version 5.38)

#### Caveat

One catalogue, one domain of life, and a catalogue governed by a committee whose ranks changed four times in the decade: the introduction of the realm, kingdom, phylum and class from 2018 created most of the movement in the record, and any count of placement over this interval measures that reorganisation as much as it measures knowledge.

And an object's placement is not a claim about its origin, which D-0008 already bars this project from counting. A viroid with no realm is a viroid nobody has placed, not a viroid shown to be unrelated to anything.

#### Prediction and definitions, written before the unplaced report was run (1 December 2026)

What had been seen before this was written: the totals of first assignments and unassignments per rank in `analysis/ictv-revisions/results.txt`, which are counts of events and not of the unplaced set. What had not been seen: the number of species unplaced at each rank in each release, their fate, and the share of them that are small replicators. The report is added to `analysis/ictv_revisions.py` and run after this record is committed.

**Definitions, fixed now.** A species is *unplaced at a rank* when its cell at that rank is empty in a release in which at least one species has a taxon at that rank, so that a rank that does not yet exist is not counted as a gap. A species is *followed* from one release to the next by the rule the script already uses, by name or through the committee's table of renames, and a species that is not followed is reported as *not followed* and not as abolished, since the list of 2021 renamed 3,572 species with no table. **Small replicators** are the species of the families Pospiviroidae, Avsunviroidae and Kolmioviridae and of the genus *Deltavirus*, in whichever release they stand.

**The predictions.**

1. **The set is stable between rank-creating revisions.** For every pair of consecutive releases and every rank that existed in the earlier one, at least 90 percent of the species unplaced at that rank and followed into the later release are unplaced in it.
2. **A fall in the unplaced share at a rank coincides with the revision in which the rank, or a taxon at it, is first given to many species** (a new realm, kingdom or phylum), and not with a gradual trend between such revisions.
3. **In 2025 the only small replicators unplaced at the rank of realm are the 33 viroid species.**
4. **Small replicators are under 5 percent of the species unplaced at the rank of realm in every release from 2018b.** That is, being unplaced is mostly a property of the catalogue as a whole and not of these objects.

**What would count against the paper's reading.** If prediction 1 fails and the set empties steadily at the ranks above the family, being unplaced is a stage of work and Section 21's argument from empty categories is weaker than it reads. If prediction 4 fails, with small replicators a large share of the unplaced, the residue is where this paper should look.

#### Result, version 5.38 (1 December 2026)

`python analysis/ictv_revisions.py --unplaced DIR` was run on the twelve checksummed lists; the saved run is `analysis/ictv-revisions/results-unplaced.txt`. **None of the four predictions held as worded**, and two of them held in a weaker form.

| Prediction as written in version 5.37 | What the run gives | Held? |
| --- | --- | --- |
| 1. At least 90 percent of the followed species unplaced at a rank stay unplaced in the next release, for every pair and rank | 16 pairs and ranks fall below it. The large ones are the revisions that gave taxa to thousands of species (2018b to 2019: 11.4 percent stay at the realm; 2023 to 2024: 72.8 percent), the small ones are families with a few dozen species | No |
| 2. A fall in the unplaced share coincides with a revision that creates taxa at the rank, not with a gradual trend | The share at the realm fell gradually between such revisions, 6.6 percent in 2019 to 4.3 in 2023, and by the count of species there was no fall: 438 in 2019, 636 in 2023, down to 485 only in 2024 | No as worded for the share; yes for the count |
| 3. In 2025 the only small replicators unplaced at the realm are the 33 viroid species | They are 45 species, 40 of Pospiviroidae and 5 of Avsunviroidae, and no deltavirus. The 33 was the number removed from Riboviria in 2019 | No in number, yes in kind |
| 4. Small replicators are under 5 percent of the species unplaced at the realm in every release from 2018b | 5.6 to 9.3 percent in every release from 2019 (8.65 percent in 2025). In 2018b they were in Riboviria and the count is 0 | No |

**What the run says, and it is the answer this question asked for.**

1. **Being unplaced is neither a stage that empties with work nor a ratchet.** At the realm, 97 to 100 percent of the followed unplaced species were still unplaced in the next release in every pair from 2019 to 2020 on except 2023 to 2024, and the count of species with no realm *rose* from 438 to 636 between 2019 and 2023 while the list grew, falling only when a revision made taxa for them, in 2024. The set leaves by the committee creating a place for it and by nothing else the list shows.
2. **Placement is not a ratchet either.** Species that had a taxon at a rank and had none in the next release: 33 at the realm in 2019, 106 at the order and 57 at the family in 2021, 56 at the family in 2024. At the family the unplaced set went from 19 species in 2020 to 2,078 in 2021, 0.2 to 19.9 percent of the list, and has fallen to 14.9 percent by 2025. The cause is in the proposals, which were not read, and the pair 2020 to 2021 follows only 63 percent of the species.
3. **The viroids are strongly enriched among the species with no realm,** 45 of 520 in 2025, 8.65 percent, against 0.26 percent of the whole list: about thirty-four times. They are not the main residue. In the descriptive count added to the report after the predictions were scored, two families whose names mark them as satellites hold 226 of the 520 (Tolecusatellitidae 133, Alphasatellitidae 93), the viroids 45, and the largest single group is the Baculoviridae with 104. What the Baculoviridae and the Polydnaviriformidae (53) have in common with the rest was not examined.

**What this does to the paper.** It does not weaken Section 21.1's statement that whole categories are defined by absence: the species with no realm are mostly of the kinds that section lists. It removes the reading that unplaced means not yet placed, since the set did not empty between revisions, and it says that a placement above the genus is withdrawn as well as made, which Section 21.1's phrase "practically irreversible" does not allow for. It does not say why any object is unplaced: that is in the proposals, and an object with no realm is one nobody has placed, not one shown to be unrelated to anything. Section 21 now says this where it says the rest.

**What it leaves.** The proposals behind the moves out of a placement were not read, and the movements are counted and not listed by species; the half-life asked for in step 2 does not exist, since between revisions almost nothing moves and at them almost everything does.

#### The movements out of a placement, by species, and what the committee said of them (version 5.140)

The step left open in version 5.38. The movements counted there are now listed one by one, and six of the proposals the lists name for them were fetched and read, as far as is said at the end.

**The list.** `python analysis/ictv_revisions.py --leaving DIR` prints it and `analysis/ictv-revisions/placed-to-unplaced.tsv` holds it, one movement to a line: 254 movements of a species out of a taxon at some rank into none, in four of the eleven pairs of lists. The later list names a proposal for every one of them, 17 different ones.

| Lists | Rank | Species | Out of | Proposal the later list names |
| --- | --- | --- | --- | --- |
| 2015 to 2016 | order | 1 | Ligamenvirales | 2016.064a-jB.A.v2.Tristromaviridae |
| 2018b to 2019 | realm | 33 | Riboviria: 28 species of Pospiviroidae, 4 of Avsunviroidae, 1 of the genus *Deltavirus* | 2019.009G |
| 2018b to 2019 | family | 1 | Siphoviridae | 2019.054B |
| 2020 to 2021 | order | 106 | Caudovirales | 2021.001B.R.abolish_Caudovirales, alone or with one of ten others; for five species 2021.080B.R.Stephanstirmvirinae |
| 2020 to 2021 | family | 57 | Siphoviridae 47, Myoviridae 10 | the same |
| 2023 to 2024 | family | 56 | Autographiviridae 55, Chimalliviridae 1 | 2024.045B.Autographivirales; 2024.007B.Chimalliviridae_16mg |

**At the realm, the only species that ever left a placement are the 33 small replicators, and the committee's document says they were never placed.** The proposal the list of 2019 names is titled "Correction of an administrative error resulting in an incorrect taxonomy of the realm Riboviria". Its text, in its own spelling: "This correction rectifies the erronous inclusion of two viroid families, the Asunviroidae and the Pospiviroidae, and the genus Deltavirus in the realm Riboviria. This clerical error occurred as data from the original submission was transfered into a simplified format Excel spreadsheet", and: "At no time was the inclusion in the realm Riboviria of viroid families, or the viroid-like hepatitis delta virus, proposed or intended by the authors, or discussed by the EC or its subcommittees." It gives the criterion that keeps them out: the realm is for "RNA viruses that use cognate RNA-dependent RNA polymerases (RdRps) for replication", which "precludes the inclusion of viroids and HDV, which both use host cell enzymes to replicate their genomes".

**What that overturns here.** This question opens on the statement that the catalogue placed the 33 in a realm in 2018 and took them out in 2019, and Q-037 called that the most relevant line of its run. The lists do show it. The reading of it as an act of the catalogue was this project's, and it is wrong: the 33 stood in the realm by a slip in a spreadsheet for one release. What stands is narrower. The viroids have had no realm in any list in which one was meant for them, and the reason given is a criterion they do not meet, that of copying themselves with a polymerase of their own; it is not a finding about their descent. Section 21 said that placement is no ratchet and gave these 33 as its case at the highest rank: no species has left a realm that anyone meant it to be in.

**Of the other 221 movements, 218 are tailed phages whose group was abolished or promoted.** The proposal named for most of them reads: "We also propose to abolish the morphology-based phage families Myoviridae, Siphoviridae and Podoviridae which have been repeatedly shown not to be monophyletic", and "it has been known since the early 2000’s that the families Myoviridae, Siphoviridae and Podoviridae are not monophyletic". The order Caudovirales held 2,814 species in the list of 2020 and none in that of 2021, and the families Siphoviridae and Myoviridae 1,166 and 625 and then none. The 106 and the 57 listed are the species of that order and of those two families that can be followed by name across a year in which 3,572 species were renamed, and that have no order, or no family, in the list of 2021. In 2024 the family Autographiviridae, of 381 species, was promoted to an order with four new families, and 55 of its species are in the order and in none of the four. All of these species stay in the class Caudoviricetes. A species leaves its group here because the group ceased to exist, and it waits for one made from genomes. That is the catalogue saying of its own groups made by form what Section 21 says of such groups. It is not a species found to belong nowhere. The three movements left over, one in 2016, one in 2019 and one in 2024, are single species moved by proposals that were not fetched.

**So, of the 254:** 33 are the correction of a clerical error, and they are every small replicator in the list and every movement at the realm; 218 are tailed phages whose order or family was abolished or promoted; three are single species moved by proposals not fetched.

**Where the answer to this question now stands on the viroids.** Being left without a realm is, by the committee's own criterion, a property of the object: a viroid encodes no polymerase and the realm of RNA viruses asks for one. And it is a matter of effort that no other realm has been proposed for them, as one was for the deltaviruses in 2020. Neither says anything of where they came from.

**What was read, and how far.** The six proposals were fetched on 2 December 2026 from the committee's site; their addresses, sizes and checksums are in `analysis/ictv-revisions/README.md`, and they are not kept. Three were read through (2019.009G, and the two that divided realms, which Q-037 reports) and three were searched for their titles, abstracts and reasons and not read through (the abolition of Caudovirales, the promotion of Autographiviridae, the realm of the deltaviruses). ~~Eleven of the 17 proposals named were not fetched.~~ **Corrected in version 5.147:** 14 of the 17 were not fetched. Three of the six fetched are proposals about realms and are not among the 17. The two columns of a list record the last change made to a species, which need not be the change that took its placement away.

#### The clerical error, seen in the files (version 5.147)

Version 5.140 quoted the committee's correction of 2019, which says the viroids and the delta virus stood in the realm Riboviria because of a clerical error in a spreadsheet. That is the committee's account of itself. The files it speaks of are public, and they show the same.

**The document.** The proposal that made the realm, 2017.006G, read whole in version 5.147, does not hold the word viroid. It names the delta virus once, to set it apart: "ssRNA- viruses using RdRp, (with the exception of hepatitis delta virus, Baltimore class V) are monophyletic in respect to the RdRp palm domain of L protein". Its instruction for filling the realm is one sentence: "Accordingly, all established taxa of RNA viruses, from the ranks of species to order are assigned to the newly proposed taxon at the realm rank".

**The spreadsheet of the same proposal,** the file the correction names. Among its rows are these three, cell for cell:

| Taxon | Realm | Taxon | Change | What the row does |
| --- | --- | --- | --- | --- |
| Avsunviroidae | Riboviria | Avsunviroidae | Move | Assign family to realm |
| Pospiviroidae | Riboviria | Pospiviroidae | Move | Assign family to realm |
| Deltavirus | Riboviria | Deltavirus | Move | Assign genus to realm |

So the text proposes a realm for viruses that copy themselves with a polymerase of their own, and its table assigns to it two families and a genus that have none. The list of 2018 followed the table. That is what the correction of 2019 says happened, and it can be checked without taking the committee's word.

**What it adds to the answer.** Nothing changes in it. The reading that the catalogue had placed the viroids and then withdrawn them was wrong in version 5.140 on the committee's testimony, and is wrong here on the two files.

### Q-044 · For every lineage with both an assumed and a measured age, what is the ratio, and what does each assumed age's calibration rest on?

**Status:** proposed · **Needs:** data · **Threads:** T-10

#### The question

Line 10 says that age is assumed more often than measured. Section 13.2 gives the strong form of the argument, which survived review: a molecular clock needs a calibration, bacteria have almost none of their own, and for most microbial and replicator lineages **no number of years has ever been measured**. The sources are read in full or at abstract level and say it in their own words: "Because bacteria do not have a robust fossil record", and a caution against "the assumption of a universal molecular clock" (clue 10.2, A2, found in its source).

The paper then names the measurement that would turn the argument into a number. It is step 4 of the programme and conjecture W6, and it has been named since version 2.2: compile every lineage for which both an assumed and a measured age exist, and plot one against the other. **No question has ever held it.** That is why it is added: the programme names it, Line 10 rests on it, and nothing in the question graph schedules it or records what it would cost.

#### Why it is the fourth link

In the construct of Q-039, a recent beginning filed into an old group inherits that group's age. That is only a route to invisibility if ages are in fact inherited rather than measured. This question measures the frequency of inheritance, and it can fail in either direction.

The one case in the records where an age was measured from dated material instead of inherited from a host's history fell more than tenfold: tuberculosis was held to have accompanied humans for about 70,000 years, and genomes from 1,000-year-old skeletons gave a common ancestor less than 6,000 years old, with a later analysis giving 2,190 to 4,501 years (clue 10.3, B1, found in its sources). One case is not a pattern, and Section 13.2 is explicit that the figure is the age of the sampled diversity rather than of the lineage.

#### What would close it

A table, one row per lineage, with:

- the **assumed** age in circulation and the publication it comes from;
- the **calibration chain** behind it, to its anchor: a fossil of a host, a geological event, a rate borrowed from another domain of life, or another molecular estimate. Section 13.2 already records that the most accurate bacterial calibrations come from endosymbionts dated by their hosts' fossils, which works only for lineages locked to a host;
- the **measured** age, where dated material exists, with the material;
- the **ratio**, and its direction.

And then the count that matters most: how many lineages have an assumed age with **no independent anchor anywhere in the chain**.

**A negative result is a real one.** If assumed and measured ages agree wherever both exist, Line 10 is reduced to its weak form, the fourth link of Q-039 fails, and the paper should say so in Section 13 rather than leaving the reader with clue 10.3 alone.

#### Steps

- [ ] The set of lineages fixed in advance: those with a measured age from dated material, which is the limiting side
- [ ] For each, the assumed age and its publication, read at least as an abstract
- [ ] Each calibration chain followed to its anchor, and the anchor's kind recorded; chains with no independent anchor counted
- [ ] The ratio reported per lineage and as a distribution, with the direction of each
- [ ] The result written into Section 13 and into W6, whichever way it comes out, and the figure that Section 13.2 currently argues without replaced by it

#### Caveat

The set of lineages with a measured age is small and selected: material is dated where it survives and where someone looked, which is pathogens of humans and their hosts. A ratio measured on that set does not transfer to a viroid, and the entities this paper cares about are precisely those with neither an assumed nor a measured age. For them the answer is already known and is not a ratio: no age at all.

And Section 13.1 stands over this question. None of it touches the common ancestry of sequenced organisms, whose depth rests on the differences between universal genes and on a fossil and isotopic record independent of any clock.

#### First pass from the paper's own record (version 5.39, 1 December 2026)

The table asked for was built from what the paper already holds, and **it cannot be built.** The seven clues of Line 10 (10.1 to 10.7) give one lineage with both an assumed and a measured age, and none with a calibration chain followed to its anchor. What each holds, with the mark of D-0032 for its statement:

| Clue | What it holds | Assumed age | Measured age | Ratio | Calibration chain | Statement |
| --- | --- | --- | --- | --- | --- | --- |
| 10.3 | The tuberculosis bacterium, *Mycobacterium tuberculosis* complex | About 70,000 years, from modern genomes (`bos2014`) | Less than 6,000 years, from genomes of skeletons about 1,000 years old (`bos2014`); 2,190 to 4,501 years before present (`sabin2020`) | 12 to 32 times, assumed over measured | Not followed. Both numbers are molecular estimates; the second is calibrated on dated material | found |
| 10.5 | Viruses, from dated samples against host co-divergence | Not given as a number in the clue | Not given as a number | None | Not followed | found in part |
| 10.4 | Short-term against long-term rates, in viruses, bacteria and animals | Not an age | Not an age | An order of magnitude or more, in *rates* (`ho2011`) | Not applicable | found |
| 10.2 | Bacterial molecular clocks | Rates assumed from eukaryotes or from geological events | None | None | Stated in words, to no anchor | found |
| 10.1, 10.6, 10.7 | A viroid origin, a deep-subsurface bacterium, Precambrian microfossils | None | None | None | None | found, found, found in part |

**What the record contains, then.** One pair of ages, twelve to thirty-two times apart; one ratio of rates, ten or more; no row for which an assumed age, its publication, its chain and its anchor are all written down. Of the lineages with a measured age from dated material, which is what the question's set is, the paper names one. The step that fixes the set in advance cannot be completed from here: the set is the limiting side, as the question says, and the record is its limit.

**One direction is not what Line 10 says.** The abstract of `aiewsakun2016`, which clue 10.5 cites, says that standard analyses, which calibrate on dated samples, made the lentiviruses very young where other evidence makes them millions of years old, and attributes it to rates that depend on the timescale of measurement. That is the dated-sample age being the biased one, against the paper's reading in clue 10.5 that the host-split assumption is the one in doubt. Which of an assumed and a measured age is wrong is not decided by their ratio, and the ratio of the tuberculosis pair does not say which.

**What the pass settles for the question's own test.** Whether assumed and measured ages agree wherever both exist cannot be answered from this record, because both exist for one lineage and there they do not agree, by an order of magnitude. That is a result about the record and not about lineages, and the fourth link of Q-039 does not fail on it.

#### Steps taken

- [x] The set of lineages fixed in advance, from the record: one, the tuberculosis bacterium (clue 10.3)
- [ ] For each, the assumed age and its publication read at least as an abstract (the abstracts of `bos2014` and `sabin2020` are held; the publication that gives *70,000 years* as an assumed age and not as an estimate of `bos2014` is not identified)
- [ ] Each calibration chain followed to its anchor
- [ ] The ratio per lineage and as a distribution (one lineage only so far)

#### Design of the literature pass (version 5.152, 2 December 2026, written before any query was run)

The first pass found one lineage with both ages, from the paper's own record. This pass looks in the literature for more, by a rule fixed here.

**The queries.** Five, to the Europe PMC open API, the first 25 records of each kept as received, records from journals only:

1. `"ancient DNA" AND "molecular clock" AND "most recent common ancestor" AND (pathogen OR virus OR bacterium)`
2. `"ancient genomes" AND ("time to the most recent common ancestor" OR tMRCA) AND (virus OR bacterium OR pathogen)`
3. `"ancient DNA" AND (pathogen OR virus OR bacterium) AND "previously thought" AND (origin OR emergence OR divergence)`
4. `("ancient DNA" OR "ancient genomes" OR "historical genomes" OR "archival samples") AND "molecular dating" AND (virus OR bacterium OR pathogen)`
5. `(tuberculosis OR leprae OR "Yersinia pestis" OR "hepatitis B virus" OR variola OR measles OR "Treponema pallidum" OR "herpes simplex" OR "Salmonella enterica" OR "parvovirus B19" OR "Vibrio cholerae" OR "Helicobacter pylori") AND ancient AND genome AND ("most recent common ancestor" OR "molecular clock" OR "divergence time")`

The names in the fifth are from memory, and are every microbe and virus this project could recall as having been dated from old material, whichever way the date came out.

**What enters the table.** A record enters when its abstract gives an age for a named lineage of microbe or virus, a common ancestor or a divergence, obtained with genomes from **dated** material: remains, or specimens kept from a known year. That is the measured age. A lineage that two records date is entered once for each.

**The assumed age is taken from the same abstract or not at all.** If the abstract sets its own figure against an earlier or a rival one, in words such as *previously thought*, *older than*, *younger than* or *pushes back*, that is the assumed age, in the abstract's words. If it does not, the row has a measured age only and is not counted. No assumed age is supplied from memory or from another paper, because which earlier figure to set a result against is where a table like this can be made to say anything.

**What is read off.** For each row with both: which is the older, the measured age or the assumed one, and by what factor where both are numbers.

**The rule, against the forecast of 1 December.** That forecast gave 0.60 to fewer than five lineages with both ages, 0.30 to a systematic excess of assumed over measured age, and 0.10 to no excess.

- Fewer than five lineages with both ages in one abstract: too few to say.
- Five or more, and in at least three quarters of them the measured age is the younger: a systematic excess of assumed over measured age.
- Five or more, and fewer than three quarters: no excess. A mixed result is this one.

**What is known beforehand, and is said so that it can be weighed.** The party that wrote this design remembers studies of this kind that moved an age down and others that moved one up, and expects a mixed result. The rule above was written with that expectation in mind and is not made easier or harder by it: it is the forecast's own three branches with a number put on *systematic*.

**What the pass cannot show.** A measured age of this kind is the age of the diversity that was sampled, which Section 13.2 already says. Abstracts report a revision when there is one to report, in either direction, and are silent when a date came out as expected, so agreement is under-counted. And every figure is an abstract's, read no further.

### Q-045 · Of the candidates closed against a separate origin, what closed each, and could the closing method err in the same direction?

**Status:** answered · **Needs:** data · **Threads:** T-13, T-14

#### The question

The strongest single statement against this paper is its own: **zero of seven.** Of seven candidates for an independent or non-canonical origin examined historically, none resolved in favour of independent origin. Two closed as artefact, one as experimental error, four as descent, and three of the four closed because wider sampling found the missing relatives (Section 19.2). The paper states it as a prior and tells the reader it is the most likely fate of the register's strongest entries.

The author's hypothesis of 1 December 2026 implies a question about that record which the paper has never asked. If likeness can be arrived at twice, then finding a relative is not the same as finding an ancestor, and **a method that closes a case by finding a relative would close a convergent case the same way it closes a descended one.** The base rate would then be partly a property of the closing method.

This is not a reason to reopen anything. It is a question about whether the number means what the paper says it means, and it is asked here because the paper leans on it hard, in Section 19.2 and again in Section 26.3.

#### What would close it

For each of the seven, from the record of how it was closed:

1. **What closed it**: a relative found by sequence, a relative found by structure, a control that reproduced the result without life, a reanalysis of the original data, or a direct observation of descent.
2. **Whether the method distinguishes descent from convergence.** A relative found at a length above the convergence threshold of Q-042 distinguishes them; below it, the same finding is consistent with both. Each closure gets the length its evidence rested on.
3. **Whether the closing was symmetrical**: what result would have left the case open, and whether that result was attainable. A closure that no outcome could have failed is a decision, not a test.
4. **For the two closed as artefact and the one as experimental error**: whether the artefact was demonstrated or inferred from the absence of a better explanation.

Then the base rate restated in the form the evidence supports, which may be: seven of seven closed, of which N were closed by evidence that distinguishes descent from convergence.

**The expected answer is that the number holds.** The nanobacteria closed on a control that reproduced the particles from calcium carbonate without life, which is a demonstration and not an inference (clue 3.7, found in its sources). The satellite RNA closed on a 96 percent match across the internal region, which this project computed itself and which is far above any convergence threshold (Section 23.1). If five or six of the seven are of that kind, this question strengthens the prior rather than weakening it, and that is the result.

#### Where it stands

**Answered in version 5.139. The number holds, and for one case it does not mean what the paper took it to mean.** Of the seven candidates, six have reached a conclusion and one was reopened in version 5.60; none resolved in favour of an independent origin. For two of the six, the nanobacteria and the satellite RNA, the closing evidence is held here and tells the two readings apart: a control that reproduced the particles without life, and 306 identical positions of 318. For one, the HDV ribozyme, what closed it is a counterpart of the same fold, and the count of version 5.139 finds at most about 16 shared positions beyond chance, fewer than a pool of random sequences is expected to hold. That finding is consistent with descent and with a second finding of the fold. So in one case of the six, the method that closes a case by finding a relative closed it on a likeness that could not have told a convergent case from a descended one. For the other three the closing evidence is read here as abstracts and no more.

What is left is work: the closing papers read in full, and what a count of letters cannot see, paired positions that changed together.

#### Why it belongs in the construct

Q-039 asks whether any object satisfies all four links of invisibility. If the answer is yes for some object, the next thing a reader will ask is why the seven before it closed. This question answers that in advance, and it is the one node of the construct that can only hurt the hypothesis or leave it where it is.

#### Steps

- [x] The seven identified by name from Supplement D.5 and Section 19.2, with the version that closed each (version 5.39, by name and by the year D.5 gives; this line stood unticked until version 5.128.1)
- [x] For each, the four points above filled from the record and from the source that closed it (versions 5.39 to 5.60: from D.5 for all seven, and from a source read as an abstract for each, the sources confirmed by the author; no full text of a closing source has been read)
- [x] The lengths on which each sequence-based closure rested, against the floor of Q-042 (version 5.131.1: set against the arithmetic of version 5.128, the floor not being measured; decisive for the satellite at 306 of 318 positions, and for the HDV ribozyme narrowed to a count of shared positions that is not held)
- [x] Any closure that no outcome could have failed marked as a decision rather than a test (version 5.39: one, the fourth domain in metagenomes, which version 5.60 reopened)
- [x] The base rate restated in the form the evidence supports, in Section 19.2, whichever way it comes out (version 5.60)
- [x] The positions that the HDV ribozyme and the ribozyme of the human CPEB3 gene share, counted from the two public sequences, which is what the closure of that case by a relative turns on (named in version 5.131.1; designed in version 5.138 before the data were fetched, counted in version 5.139: at most about 16 beyond chance, under what a pool of random sequences holds)

#### Caveat

This question is of the kind that can be used to explain away a record, and it must not be. A closure stands until something overturns it, the pass that asks this question corrects nothing by itself (D-0032's rule), and Section 19.2's sentence stays as it is unless a specific closure is shown to rest on evidence that cannot distinguish the two cases.

And the asymmetry runs the other way too. Three of the seven closed because wider sampling found relatives, which is the fate this paper expects for its own best entries; nothing in this question makes that less likely.

#### First pass from the record alone (version 5.39, 1 December 2026)

The seven are the rows of Supplement D.5. What the table says of each is what D.5 says, and the column that matters first is whether the repository holds any source for the closure. The column *Kind* is this pass's reading of D.5's line and not the closing paper's statement.

| Case | Closed | What closed it, as D.5 puts it | Kind | A source for the closure held here | Basis in sequence | Could an outcome have left it open? |
| --- | --- | --- | --- | --- | --- | --- |
| GFAJ-1 | 2025 | Did not incorporate arsenic and still required phosphorus; retracted | An experiment repeated; experimental error | **None** | None | The test has two outcomes by its design, incorporation or not; the closing paper is not held |
| Nanobacteria | 2008-2009 | Amorphous calcium-carbonate-phosphate complexes converting to hydroxyapatite reproduce serial passage, apparent growth and budding shapes | A control that reproduces the result without life; artefact | `martel2008` and `raoult2008`, abstracts; clue 3.7 marks the statement *found* | None | Yes: had the mineral chemistry failed to reproduce them the case would have stayed open |
| Giant viruses as a fourth domain | 2015 | The topology was artefactual; universal genes were acquired from eukaryotic hosts | A reanalysis of the original trees; artefact | **None** | Trees of universal genes; no length given | Not stated in D.5 |
| Fourth domain in metagenomes | 2011 | Resolved as *likely* uncharacterised viruses or ancient paralogs | An inference to the better explanation | **None** | Two marker genes; no length given | **No: *likely* is the word; this is a closure by what is probable, not by a demonstration** |
| HDV originated in humans | 2018-2021 | Dismantled by deltaviruses across vertebrates and invertebrates, and by envelope borrowing | Relatives found by sequence; descent | `bergner2021` is held, and its abstract does not hold the closure | Not given here | Not stated in D.5 |
| HDV ribozyme as sui generis | 2006-2022 | Descent in the opposite direction, from a mammalian host ribozyme | A relative found, by sequence and structure; descent | The entry `salehiashtiani2006` has no abstract here | **About 70 to 90 nt, the size of register record M2** | Not stated in D.5 |
| CMV satellite RNA | 2026 | 96.23 percent identity over 318 internal positions to the satellite WL, computed in Section 23.1 | A relative found, by sequence; descent | The deposited records, held in `analysis/data/` | **318 nt, 306 identical** | **Yes, and fixed beforehand in Section 18.1: a mosaic of host segments would have made it a candidate** |

**What this shows, and it is a finding about the record before it is one about the cases.** For **five of the seven** the closing evidence is a sentence in Supplement D.5 and no source for it is held in this repository at any reading level that contains it. The base rate, *zero of seven*, which Section 19.2 and Section 26.3 lean on, rests for those five on one line each. For two, the nanobacteria and the satellite RNA, the closure can be checked here, and in both the evidence is of a kind that distinguishes descent from convergence: a control that reproduced the result without life, and a relative at 318 nucleotides and 96 percent. For the fourth domain in metagenomes the closing word is *likely*.

**Where the length matters.** The closure of the HDV ribozyme by a relative rests, on the size of M2, on a structure of 70 to 90 nucleotides. Whether that length distinguishes descent from convergence depends on the floor of Q-042, which has not been measured, and **if the floor lies above it, a relative of that length is consistent with both**. This is the one case of the seven in which the question can bite, and it can be answered only from the closing paper and Q-042.

**The base rate, restated in the form the evidence supports:** seven of seven closed; of the seven, two closed by evidence this repository holds and that distinguishes descent from convergence; four closed by evidence it does not hold and cannot check here (one by *likely*); one, the HDV ribozyme, closed at a length whose power depends on a number not yet measured. This does not move the paper's sentence, and it does say how much of it is checked.

#### Steps taken

- [x] The seven identified by name from Supplement D.5, with the year each closed
- [x] For each, the four points filled from the record and from the source that closed it (filled from D.5 for all seven; from a held source for two; from an abstract for each by version 5.60)
- [x] The lengths on which each sequence-based closure rested, against the floor of Q-042 (the satellite 318 nt and the HDV ribozyme 70 to 90 nt; the floor is not measured; set against the arithmetic instead in version 5.131.1)
- [x] Any closure that no outcome could have failed marked as a decision rather than a test (one, the fourth domain in metagenomes, closed by *likely*, is marked here; reopened in version 5.60)
- [x] The base rate restated in Section 19.2 (version 5.60: zero of six closed, one open, in the section too)

#### Added in version 5.41: a selection that bears on the HDV ribozyme

The abstract of `nehdi2006` reports a selection from a pool of the antigenomic HDV ribozyme randomized at 25 positions and reads the structure as rare in sequence space: "This supports the idea that the appearance of this catalytic RNA structure has a low probability (i.e. is a rare event)". That is evidence about the one case of the seven in which the length may matter, and it points toward the closure by descent and away from a reading in which a structure of 70 to 90 nucleotides is reached twice easily. It was not made for that purpose and is an abstract of one selection, so it does not close the question for that case; it says that length alone is the wrong measure, which Q-042 now records.

#### Candidate closing sources for three of the five, version 5.54 (1 December 2026)

Supplement D.5 gives each closed case one line and no citation. For three of the five that rest on one line each, a search of Europe PMC (queries and records kept as received in `sources/abstracts/d5-2026-12-01.json`) found papers whose abstracts bear on the line. **They are candidates, identified by search and not by D.5, and whether they are what D.5 means is for the author to say.** All are read as abstracts.

| Case, as D.5 has it | Candidate | What its abstract says | State |
| --- | --- | --- | --- |
| GFAJ-1, 2025: "tolerated arsenic but did not incorporate it and still required phosphorus; retracted" | `erb2012` and `reaves2012` | Erb and others: "GFAJ-1 is an arsenate-resistant, but still a phosphate-dependent, bacterium". Reaves and others: "DNA purified from cells grown with limiting phosphate and abundant arsenate does not exhibit the spontaneous hydrolysis expected of arsenate ester bonds" and "no detectable covalently bound arsenate". Neither abstract mentions a retraction | found in part: the substance, not the retraction or the year 2025 |
| Giant viruses as a fourth domain, 2015: "The topology was artefactual; universal genes were independently acquired from eukaryotic hosts" | `yutin2014` | "The results of our comprehensive phylogenomic analysis of giant viruses refute the fourth domain hypothesis and instead indicate that the universal genes have been independently acquired by different giant viruses from their eukaryotic hosts." The abstract does not say the topology was an artefact, and the paper is of 2014 and not 2015 | found in part |
| Fourth domain in metagenomes, 2011: "Resolved as likely uncharacterised viruses or ancient paralogs" | `wu2011` | "Of the novel recA and rpoB homologs identified in the metagenomic data, some likely come from uncharacterized viruses while others may represent ancient paralogs not yet seen in any cultured organism. A third possibility is that some come from novel cellular lineages". **The abstract lists three possibilities and resolves none; the third is the one the line leaves out.** It is also the paper that searched for the fourth domain and not a later one that closed it | **differs** |

**What it does to the base rate.** For GFAJ-1 the substance of the closure is in two abstracts. For the giant viruses it is in one, with a year and a phrase of D.5's that the abstract does not hold. **For the fourth domain in metagenomes the candidate says the opposite of *resolved*,** which makes this the third case, after P2 of the register and entry ENT-028 of the index, in which a line of this repository states more than its source: D.5 closes a case on *likely*, and the only source found leaves a third possibility open, novel cellular lineages. That is a correction owed to D.5, in its own pass, and it bears on *zero of seven*: if the case is not closed, the base rate is zero of six closed and one open, which is a weaker prior against the register's strongest entries and not a stronger one. The HDV cases (the human origin of HDV, and the HDV ribozyme) have no candidate found: the queries for the invertebrate and vertebrate relatives returned nothing, and for the HDV ribozyme the search returned the studies of the CPEB3 ribozyme of 2010 to 2022 and a review of 2011, not the genome search of 2006 whose entry `salehiashtiani2006` holds no abstract.

#### Added in version 5.57: a candidate source for the HDV ribozyme, and what it says

The identifier of `salehiashtiani2006` was found and its abstract read. It is the genome-wide search that found the CPEB3 ribozyme, and it is a candidate for what Supplement D.5 means by *descent in the opposite direction, from a mammalian host ribozyme*. Its abstract says that the ribozyme "is structurally and biochemically related to the human hepatitis delta virus (HDV) ribozymes", that its "occurrence ... exclusively in mammals suggests that it may have evolved as recently as 200 million years ago", and: "We postulate that HDV arose from the human transcriptome." **The direction is a postulate in the source, and D.5 states it as a closure.** It is also in tension with the first HDV row of D.5, which says the human origin of HDV was dismantled by deltaviruses across vertebrates and invertebrates; the two rows are not about the same claim, the origin of the agent and the origin of its ribozyme, and the candidate source for the first is still not found. Whether this is the paper D.5 means is for the author to say. The closure of the HDV ribozyme by a relative therefore rests, in the one candidate found, on a relatedness and a postulate, at a size of 70 to 90 nucleotides.

#### Added in version 5.58: candidate sources for the human origin of HDV

The first HDV row of Supplement D.5 says that the claim that HDV originated in humans was "dismantled by deltaviruses across vertebrates and invertebrates, and by envelope borrowing from unrelated viruses", closed in 2018 to 2021. A search of Europe PMC (queries and records in `sources/abstracts/hdv-2026-12-01.json`) found four papers whose abstracts bear on it. **They are candidates, identified by search and not by D.5.** Read as abstracts.

| Candidate | What its abstract says | What it bears on |
| --- | --- | --- |
| `wille2018`, Viruses, 2018 | "Using meta-transcriptomics, we identified the genome of a novel HDV-like agent in ducks." "The discovery of an avian HDV-like agent has important implications for the understanding of the origins of HDV and sub-viral agents." | A vertebrate other than a mammal; it says *implications for origins*, not that the human origin is refuted |
| `bergner2021`, PNAS, 2021 | "Among 96,695 RNA sequence datasets, deltaviruses infected bats, rodents, and an artiodactyl from the Americas", "suggesting a relatively recent diversification within the Americas"; "How this seemingly improbable hyperparasitic lifestyle emerged is unknown" | Deltaviruses in several mammals, diversifying by host shifting; the emergence of the lifestyle stated as unknown |
| `barreat2025`, Cell Reports, 2025 | "Our analyses reveal that deltaviruses have stably coexisted with termites since their origin (~141 million years ago [mya])" | An invertebrate host and an age of about 141 million years, which is the strongest of the four against a human origin; **a paper of 2025, after the years D.5 gives** |
| `mckellar2026`, Cell, 2026 | "deltaviruses are packaged within helper virus particles, using them as viral Trojan Horses for cell entry", in "rhabdo-, herpes-, and arenavirus families" | The use of helper viruses other than hepatitis B, which is the envelope-borrowing half of the line; **a paper of 2026** |

**State.** The substance of the line is in these abstracts in part: deltaviruses outside humans, in birds, in several mammals and in termites, and helpers other than hepatitis B. **None of them says that the human origin of HDV was refuted,** the closest being the age of the termite deltaviruses; and the two that bear on invertebrates and on envelope borrowing are of 2025 and 2026, after the years of the row. Marked *found in part*. Whether these are the papers D.5 means, and whether its range of years is of the closure or of the discovery, is for the author to say. The first HDV row of D.5 and the second, the ribozyme, now each have one or more candidates, and neither has a source that is established as the one meant.

#### Resolved in version 5.60: the author confirmed the candidates, and Supplement D.5 is corrected

On 1 December 2026 the author confirmed the candidate sources of versions 5.54, 5.57 and 5.58 as the sources of Supplement D.5. D.5 is corrected on them: every row gains the source read, as an abstract; the giant-virus row gets the year of its paper; the HDV-ribozyme row is corrected to say that the direction of descent is a postulate of its authors while the closure of the claim of no cellular counterpart stands; **the fourth domain in metagenomes is reopened**, because its source lists three possibilities and resolves none. The base rate is **zero of six closed, with one open**, in D.5, Sections 19.2 and 23.1, the abstract and Supplement F. What it does not do: it does not restate which three of the cases closed because wider sampling found relatives, which was never recorded, and it does not replace abstracts by full texts, which would say whether any source of the two HDV rows states that the human origin was refuted.

#### The lengths, set against the arithmetic (version 5.131.1)

One step of this question has waited for the floor of Q-042, which is not measured. Version 5.128 gave Q-042 something else: a count of what a pool of random sequences can hold, about 21 to 30 positions that must be right together for a laboratory pool and 43 for a mole of molecules. The two closures that rest on sequence can be set against that count.

- **The satellite RNA: 306 identical positions of 318.** That is ten times what any pool is expected to hold. A second finding of the same sequence by chance is out of reach by the count, and nothing held here supports selection bringing two beginnings to the same 306 letters. The closure by descent does not depend on the floor.
- **The HDV ribozyme: a structure of 70 to 90 nucleotides, related "structurally and biochemically".** How many positions the two ribozymes share is not counted in anything held here. If they share more than about 30 that must be right together, the count says descent as it does for the satellite; if the likeness is of fold with few letters in common, the count says nothing, and the selection of version 5.41 that found the structure rare is the only evidence on that side. **So the step is closed for one case and narrowed for the other: what it waits for is a count of shared positions in two sequences that are public, and not the floor of Q-042.**

#### Design and prediction for the count of shared positions (version 5.138, 2 December 2026)

**Written before either family's sequences or structure were fetched.** What had been looked at is the description the Rfam database gives of two of its families, release 15.1: RF00094, HDV_ribozyme, with 33 seed rows, and RF00622, CPEB3_ribozyme, with 14. Nothing of their content.

**What is to be counted.** The script is `analysis/ribozyme_shared_positions.py`, and its header holds the measure, the gate and the reading rule in full. In short: the consensus structure of each family is read into stems; if the two families have the same pattern of stems, stem is set against stem and the unpaired stretch between two stems against the stretch in the same place; for each sequence of the one family against each of the other, the positions set together that hold the same letter are counted; the count is taken again with the letters of the second sequence in random order, to learn what unrelated sequences share by the same procedure; and the figure read is *k*, the number of positions that had to be the same, beyond chance, to give the count.

**The gate.** The two families must have the same pattern of stems, three or more, after stems of up to three pairs are set aside in both. If they do not, the two structures cannot be set helix upon helix by this rule, nothing by structure is a result, and the step stays open.

**The reading rule, on the largest *k* of any pair.** The thresholds are those of the count of version 5.128, what a laboratory pool of random sequences is expected to hold.

- 30 or more: more shared positions than any such pool holds. The count says descent, as it does for the satellite RNA.
- 21 to 29: inside the range the count leaves open.
- Below 21: the letters shared do not by themselves decide between descent and a second finding of the same fold, and the closure rests on what the fold and the chemistry show, which this does not measure.

**Two measures were tried on constructed cases and dropped, before any data.** Letters alone, aligned by the function Section 23.1 uses: two identical sequences of 70 letters stand only about 31 above their shuffles, because such an alignment finds some 39 shared letters in 70 between sequences with nothing in common; it cannot see what is asked. And a setting of the two structures column by column, by whether a column opens a pair, closes one or is unpaired: on two made-up structures of one fold it set partners against partners for 0.69 of the paired columns, and on a made-up structure of another fold for 0.75, so it could not tell the two apart. Both are in the script's header.

**What the measure reads on constructed cases.** Pairs built to match at 0, at 21 and at 30 positions, and at random elsewhere, read a median *k* of 1.5, 19.9 and 29.7; single pairs fall about four to either side. A *k* within four of a threshold is on neither side of it, and the largest of several hundred pairs stands a few positions above the typical one by chance alone.

**The prediction.**

| Outcome | Probability | Cut | Ground |
| --- | --- | --- | --- |
| The gate is not passed | 0.25 | neutral | two families drawn by curators at different times need not be drawn alike; judgement |
| The largest *k* is below 21 | 0.41 | neutral | the source found for the closure says "structurally and biochemically related" and its abstract gives no figure of identity; and, from memory of the literature and from no text held here, ribozymes of this fold keep the fold with few letters in common |
| It is 21 to 29 | 0.23 | neutral | the catalytic core may be shared letter for letter, and the largest of several hundred pairs is taken |
| It is 30 or more | 0.11 | against | judgement |

*Against* is against a separate origin of this ribozyme: the closure of Supplement D.5 would then stand on the count as well.

**What it will not show.** Positions that are the same are not positions that must be the same, so *k* is an upper bound on what descent or a second finding has to account for. Paired positions that changed together are not the same letter at all: a likeness of structure can be complete with few letters shared, and this count would call it nothing. And the direction, which the source postulates, is not touched by any count of this kind.

#### The count (version 5.139)

Run as designed in version 5.138, on the two seed alignments, which were fetched after that version was committed. The saved run is `analysis/ribozyme-positions/results.txt`.

**The gate was passed.** The consensus structure of the CPEB3 family has four stems, of 6, 7, 3 and 7 pairs, whose strands come in the order 1 2 3 3 1 4 4 2. That of the HDV family has five, of 7, 7, 3, 2 and 12 pairs; with its stem of two pairs set aside, as the rule allows, the order is the same. The four stems were set 6 against 7, 7 against 7, 3 against 3 and 7 against 12 pairs.

**The result.** Each of the 14 different sequences of the one family was set against each of the 33 of the other, 462 pairs. The positions compared were 62 to 67, and those holding the same letter 22 to 34. The largest *k* is 16.3: 34 positions shared of 65 compared, where the same procedure finds 23.6 with the letters of one sequence in random order. The median *k* over all pairs is 9.1 and the smallest 0.5.

**By the rule written beforehand: below 21.** The letters the two ribozymes share do not by themselves decide between descent and a second finding of the same fold. The largest figure is 4.7 under the threshold, a little more than the four positions by which a single pair wanders on constructed cases, and it is the largest of 462.

**For scale.** Inside each family, where the sequences are relatives, the same figure on the family's own columns runs from 39.6 to 76.6 among the CPEB3 sequences (median 53.8, on 78 columns) and from 23.1 to 88.0 among those of HDV (median 41.0, on 90 columns). By this figure the least alike pair inside either family shares more than the most alike pair between them.

**The prediction** gave 0.41 to this outcome, the largest of its four shares. It gave 0.25 to the gate not being passed, and the gate was passed.

**Added after the result was seen, and not part of the test: where the shared letters lie.** Summed over the 462 pairs, the share of compared positions that hold the same letter stands above what shuffled letters give in four places: the first stem (0.52 against 0.38), the third (0.49 against 0.32), the unpaired stretch that the third stem closes (0.64 against 0.44), and the stretch between the fourth stem and the closing strand of the second (0.82 against 0.43, on four positions). In the second stem and the fourth it does not (0.24 against 0.25, and 0.33 against 0.31). So the likeness of letters is not nothing and is not spread evenly: every one of the 462 pairs has a positive *k*, and it sits in a few places. Whether those are the places the chemistry needs is not read here from any text held.

**What it does to the closure.** Supplement D.5 closes the claim that the HDV ribozyme has no cellular counterpart, and that stands: a counterpart of the same fold exists. What does not follow is that the counterpart is a relative by descent. This question's own second point reads: *A relative found at a length above the convergence threshold of Q-042 distinguishes them; below it, the same finding is consistent with both.* This one is below. Of the three cases closed as descent, the satellite RNA is closed by its letters, 306 of 318, and the HDV ribozyme by a fold with at most about 16 letters beyond chance.

**What it does not show.** That the fold was found twice. A pool that can hold 16 positions is a reason why a second finding is not excluded by the letters, and no more; the selection of version 5.41 reads the structure as rare. Paired positions that changed together are not counted at all. And the count rests on this script's setting of two structures drawn by the database's curators, by a rule written before they were seen and checked by no one who works on this ribozyme.

### Q-046 · Does the satellite RNA that appeared in 2009 have a precursor in its helper virus or in the genome of its host?

**Status:** open · **Needs:** data · **Threads:** T-03, T-06

#### The question

Step 2 of the programme (Section 18.1) asks that the one case whose sequence is public, the satellite RNA of cucumber mosaic virus that appeared after serial passage in 2009 and is deposited as GenBank DQ975201.1 (Hajimorad, Ghabrial and Roossinck 2009), be compared "with every known satellite of cucumber mosaic virus, with the helper virus and with the tobacco genome, at thresholds fixed beforehand". Section 23.1 did the first of the three and found the satellite 96 percent identical across its internal region to a known one. **The helper virus and the host genome have not been compared**, and the programme has named them since version 2.1.

What the abstract of the paper says was passaged is the progeny of molecularly cloned CMV-Fny, in *Nicotiana tabacum* cv. Ky 14, under greenhouse conditions, and that a satellite emerged after at least eight successive transfers of Fny and none after eleven of a second strain. So the helper is Fny and the host a tobacco cultivar. The question is whether any stretch of the satellite derives from either.

#### Why no existing question holds it

Nothing holds step 2 itself. Q-001 asks for rates of appearance and Q-017 asks whether an RNA or its host is appearing; Q-016 asks what distinguishes an RNA that sustains generations; Q-027 asks how many unrecognised events of this kind the literature holds; Q-039 would carry a complete row "to step 2 of the programme as the precursor search it calls for, and nothing more", which assumes the step is somewhere. It is in one row of a table in Section 18.1 and in Section 23.1, which reports the comparison with the satellites and leaves the other two. That is how the paper's own rule fails: Section 23.3 says no new record or section may enter while a comparison already named in the programme stands undone, and this one stood undone from version 2.1.

The question is asked as a question, and not left as a task, because the thresholds must be written down before the comparison is looked at (CLAUDE.md, the third obligation), and a record is where they are kept.

#### Thresholds, fixed before any comparison (1 December 2026)

**The query.** DQ975201.1 positions 11 to 328, 318 nucleotides, the region Section 23.1 uses, which leaves out the first ten and last eight positions that derive from the depositors' primers. Both strands.

**A. The helper virus.** The three genomic RNAs of CMV, strain Fny, as deposited: D00356 (RNA 1, 3,357 nt), D00355 (RNA 2, 3,050 nt) and D10538 (RNA 3, 2,216 nt). The GenBank headers of all three give the strain as Fny; they were read on 1 December 2026. Method: local alignment, both strands, match +2, mismatch -3, gap opening -5, gap extension -2.

**B. The host genome.** The tobacco assemblies of NCBI that name a chromosome or scaffold level: GCF_000715075.1 (ASM71507v2), GCF_000715135.1 (Ntab-TN90), GCA_000715095.1 (Ntab-BX) and GCA_062076612.1 (ASM62076612v1). **None of these is named Ky 14, the cultivar of the experiment,** and the paper's own statement of what the plants were is the only record of it. Method: every overlapping 16-nucleotide word of the query on both strands, found exactly in each assembly; each word hit is extended by the local alignment of A over 150 nucleotides each way.

**C. What counts as a candidate precursor.** A local alignment of at least 40 nucleotides at at least 85 percent identity (identical columns over all columns, gaps counted), and, for B, containing an exact run of 16. At that length and identity the expected number of chance alignments is far below one against the three RNAs of the helper and still below one against several gigabases of host, apart from repeats, which a transposon family would supply by the thousand. That is a binomial estimate with a chance match of one in four, and not a simulation. **Everything shorter or less identical is reported and is not counted.**

**D. What is recorded separately**, as the rule of Section 4.3 requires: whether any candidate found was itself a replicator.

#### The prediction, written before the comparison was looked at

**None.** No candidate precursor in the helper and none in any host assembly, other than possibly a stretch that matches a repeat family, which would be reported and examined as such and not as an ancestor. The reason: Section 23.1 found 306 of 318 internal positions identical to the satellite WL, so a stretch derived from the helper or the host would have to lie in the 12 that differ, or to be shared with WL as well. A hit would therefore be a statement about the **family** of CMV satellites and not about this appearance, and it would not date the family. A short similarity of the satellite's ends to the helper's is a thing to be expected of an RNA that is copied by the helper's replicase, and is not a precursor at 40 nucleotides; that expectation is not checked here, and no source for it has been read in this repository.

#### What was tried to make it feasible, and how it failed (1 December 2026)

- **The NCBI BLAST web service,** blastn on the whole-genome-shotgun database restricted to *Nicotiana tabacum* (taxid 4097), asked with a decoy of 336 random nucleotides (seeded, so that the test could not see the real result). The job stayed in the state WAITING for 617 seconds, forty polls at fifteen-second intervals, and was abandoned without a result. A shared queue is not a route that completes inside a pass; it may complete later, and nothing was learned about the real query.
- **The direct route** is to take the four assemblies and scan them locally for the 16-nucleotide words. Not tried: their sizes were not measured here, and the programme's figure for the genome, about 4.5 gigabases, was not checked.
- **The existing method,** `analysis/satellite_comparison.py`, is a global alignment of records of a few hundred nucleotides and does not serve for the host.

#### What would close it

The table of every alignment reaching the thresholds, or the statement that there is none, with the helper, the assemblies and their dates, and the result for D. Section 23.1 is then extended by what it says whichever way it comes out. A negative result reads as **"no stretch of 40 nucleotides at 85 percent was found in the helper or in these four assemblies of other cultivars"**, and is not a statement that the satellite has no precursor.

#### Where it stands

~~Not run.~~ **Run in versions 5.44 and 5.52, and this section was not brought up to it until version 5.102.** The thresholds and the prediction above were written on 1 December 2026 before any comparison of the real query was made. No candidate precursor was found in the helper, and none in four assemblies of other cultivars of the host; both were predicted. The cultivar of the experiment has not been searched, because none of the assemblies named here is of it, so the question as it is put, about the host, is not answered. The result is in Section 23.1 from version 5.102, and by the hit of step 2 as restated in D-0037 the case is not one.

#### Steps

- [x] Thresholds, method and prediction recorded before the comparison
- [x] The query compared with the three genomic RNAs of CMV-Fny (version 5.44: none)
- [x] The query's 16-nucleotide words searched in the assemblies (version 5.52: none)
- [x] Each candidate examined for whether it is itself a replicator (version 5.102: there was no candidate to examine, in the helper or in the four assemblies)
- [x] The result entered in Section 23.1, whichever way it comes out (version 5.102)
- [ ] The cultivar of the experiment, Ky 14, searched in the same way, if an assembly of it is deposited; none of the four assemblies named above is of it

#### Caveat

The second instance of step 2, the series GSE63586, is not in this question: it is blocked by a contradiction in the depositors' metadata that only they can resolve, and `TODO.md` holds it. The paper's own helper was a molecularly cloned derivative of Fny and the public records may differ from it at some positions, so the identity of a hit has to be read with that in mind. A reference of another cultivar cannot show that a locus is absent from Ky 14. And the threshold has the limit of every threshold: a precursor diverged by more than 15 percent over 40 nucleotides is not seen by it, and that limit belongs to any negative result.

#### Result for the helper virus, version 5.44 (1 December 2026)

`python analysis/helper_comparison.py` was run at the thresholds above, which stood in this record before it was run, and its output is kept in `analysis/helper-comparison-results.txt`. Its self-test of six constructed cases runs first; one was seen to fail before the expectations were made robust to chance extension of the flanks.

**No candidate precursor in the helper: zero, as predicted.** The 318 internal positions of DQ975201.1, on both strands, against the three genomic RNAs of CMV-Fny (D00356, D00355, D10538; 8,623 nucleotides). The best local alignment of any pair of query strand and RNA has a score of 18 to 24 and covers 13 to 31 columns, at 77 to 93 percent identity, and none reaches 40 columns at 85 percent; no ungapped window of 40 columns holds 34 identical positions in any of the six comparisons. These are the sizes of alignments that two unrelated sequences of this length make by chance.

**What it does not say.** It says nothing about a short similarity at the ends of the satellite and the helper's, which the prediction said is to be expected of an RNA copied by the helper's replicase and which no source read here has been consulted for; the threshold of 40 would not count it. It says nothing about the host genome, which has not been run. The helper in the experiment was a molecularly cloned derivative of Fny and the public records may differ from it at some positions. And a precursor diverged by more than 15 percent over 40 nucleotides is not seen by this threshold, which belongs to the result.

**The check, kept honest.** The comparison could have found something: the self-test plants a match of 60 nucleotides, and a match with a two-nucleotide deletion inside it, in random sequence and finds both, and finds none in two random sequences of 300 and 900 nucleotides.

#### Result for the host genome, version 5.52 (1 December 2026)

`python analysis/host_screen.py` was run at the method and thresholds written above, which stood in this record before it was run; the output is kept in `analysis/host-screen-results.txt`. All four assemblies named above were screened.

| Assembly | Nucleotides scanned | Hits of a 16-nucleotide word | Near-misses, not counted | Candidate precursors |
| --- | --- | --- | --- | --- |
| GCA_062076612.1 (ASM62076612v1) | 4,210,468,176 | 399 | 7 | 0 |
| GCF_000715075.1 (ASM71507v2) | 3,996,226,245 | 386 | 5 | 0 |
| GCF_000715135.1 (Ntab-TN90) | 3,643,471,356 | 379 | 7 | 0 |
| GCA_000715095.1 (Ntab-BX) | 3,735,815,445 | 378 | 7 | 0 |

**No candidate precursor in the assemblies screened: zero, as predicted.** A near-miss is an alignment of at least 30 columns at 80 percent that does not reach the threshold; they are counted so that the screen's reach is visible and they are not evidence of anything. The hits, 378 to 399 per assembly, are of the order that chance gives: about 560 for 606 words of 16 nucleotides in 4 gigabases of random sequence, and a plant genome is not random.

**What it does not say.** The cultivar of the experiment, Ky 14, is none of these assemblies, so this is an absence in other cultivars of the same species and not in the host. A screen on words of 16 nucleotides finds only alignments that contain an exact run of 16, and a precursor diverged below the threshold, or by more than about 15 percent over 40 nucleotides, is not seen by it. The helper half (version 5.44) and this half together say that no stretch of 40 nucleotides at 85 percent was found in the three RNAs of the helper or in the assemblies screened, and **that is not a statement that the satellite has no precursor.** Section 23.1 is extended by what both halves say, in its own pass.

#### What a negative can say, read against a number, version 5.64 (1 December 2026)

The author asked on 1 December 2026 whether the hit that Section 18.1 names for step 2 is the one the paper wants. The hit is *a replicon with no precursor that replicated, where the method would have found one*, and the second half is the power of the threshold. `analysis/programme_steps.py` reads it. A replicon that arose from a precursor held fixed in the host still shares at least 85 percent identity with it only until it has changed at 15 percent of its sites, which at the rates held takes **156 to 224 years at the viroid rates and 33 to 135 years at the hepatitis delta rates.** Beyond that the 40-column, 85-percent threshold of this question cannot find the precursor, however real it was.

**What it means for the result of this question.** The absence found in the helper and in the four assemblies (versions 5.44 and 5.52) can speak only for an origin within about two centuries, and only if the satellite changed at a rate like these, which is assumed, since a satellite has its own rate and none is held here. For an older origin the absence was expected. The result stays as it was written, a stretch not found and not a statement that the satellite has no precursor, and the hit of step 2 is **met by the age of the replicon alone** for any replicon older than that window.

**What this pass does not do.** It does not change the wording of the hit in Section 18.1 or the thresholds, which were fixed before the comparison and stay as they were.

#### Version 5.101: the hit of step 2 is restated, by decision D-0037

The reading of version 5.64 is acted on. A negative of this question's kind is a hit only for a replicon dated to within the time in which the threshold could still find its precursor, and only for the host that was searched. The thresholds of this question are not changed.

For this case the first condition holds by construction: the satellite appeared in the experiment that reported it. The second does not: the cultivar of the experiment is none of the four assemblies. And a precursor that replicated was found, a known satellite 96 percent identical along the internal region (Section 23.1). **By the restated hit this case is not one,** which is what Section 18.1 already said of it.

### Q-047 · Which clades of obelisks, viroid-like RNAs and mycoviroids can be dated by their sequence, and which can only be bounded?

**Status:** proposed · **Needs:** data · **Threads:** T-03, T-10

#### The question

Step 1 of the programme (Section 18.1) is "Date the clades of obelisks, viroid-like RNAs and mycoviroids from time-stamped samples and host distribution", and a hit would be "any clade younger than 100,000 years". Figure 7's caption has already demoted it in prose, because the horizon of Section 14.1 means a young clade is produced by one old origin as readily as by a recent one. Nothing in the graph of questions dates anything, so the demotion was made without the step ever having been planned, and the step as written has a second difficulty: **a rate as fast as the ones this paper cites may make nearly any clade that can still be aligned younger than 100,000 years,** so the hit may not discriminate at all. That is a worry and not a result, since it depends on whether a within-host rate may be applied to a lineage. This question asks what step 1 can separate.

#### Why no existing question holds it

Q-001 asks for the rates at which lineages appear and disappear over an observation window of years, not for the age of a clade; Q-044 asks for the ratio of assumed to measured ages of lineages and the calibration behind each, which would include any clade dated here but is not specific to these classes or their rate; Q-011, closed, asked whether the number of origins is identifiable from sequence, and its answer, that the models differ at every finite branch length and that what decays is the power of a fixed test, is the reason this question can be put in terms of the power of a date and not its truth.

#### What would close it

For each named clade, one row: how many sequences are held and under which accessions; the largest distance within the clade; a substitution rate measured in that class, with its source and the level it was read at, or none; the age bound that follows, written as the distance over twice the rate; and **the horizon**, the age beyond which the sequence cannot say, from Section 14.1. A row is *dated* where the bound lies below the horizon and *bounded from below only* where it does not. The rates this paper holds are a within-host population measurement for a viroid, 6.7 to 9.6 x 10^-4 per site per year, and three regions of hepatitis delta, 1.11 to 4.55 x 10^-3 (Supplement I.1, from the audit of version 2.6); neither is a rate across a lineage, and whether one may be used for the other is part of the question.

The answer has two shapes and either is a result. If few clades are dated, step 1 cannot be run on these classes and the paper should say so where it lists the step. If many are dated and all are young, it is the criterion that fails, because it would be met by a rate and not by an origin.

#### Where it stands

Not run. The obelisk sequences are public (Zheludev et al. 2024); sequence sets for viroid-like RNAs and mycoviroids have not been looked for in this question. No clade has been assembled here, and no horizon has been computed for any class. The rate of the obelisks, which step 3 asks for, is not measured.

#### Steps

- [ ] The clades named, with the accessions each rests on
- [ ] For each, the largest within-clade distance and a rate with its source, or none
- [ ] The horizon of Section 14.1 computed per class and not once
- [ ] Each clade marked dated or bounded from below only
- [ ] Whether the hit of step 1 can be met by a rate alone, stated for each class
- [x] Figure 7's caption brought to what the result is, in its own pass (version 5.101: the caption says step 1 has no hit of its own, D-0037)

#### Caveat

A within-host rate applied to a lineage is an assumption, and a molecular clock for a recombining or host-switching RNA may not exist at all. Nothing in this question dates an origin: it dates, or fails to date, a clade, and a clade is what is left of descent after the horizon.

#### Read against a number, version 5.64 (1 December 2026)

The author asked on 1 December 2026 whether the hit that Section 18.1 names for step 1 is the one the paper wants, and to read it against a number. `analysis/programme_steps.py` does the arithmetic, from the rates the paper already holds and from nothing else (its header gives the assumptions).

**Result.** At the rates held, the hit is met by the rate alone. A clade whose sequences are not saturated has an age bound of at most 560 years at the slowest viroid rate held, 391 at the fastest, 338 and 82 for the two ends of the hepatitis delta rates, so it is younger than 100,000 years whatever its origin. For a clade to fail the hit, its rate would have to lie below 3.75 x 10^-6 per site per year for the largest possible distance, which is **179 to 1,213 times lower than the rates held.** So the step as written separates the clades that can be dated from the ones that cannot, and says nothing about an origin.

**What this settles of the question's last-but-one step, and what it does not.** It is stated for the one class that has a rate, the viroid-like RNAs, and only if a within-host rate may be applied to a lineage, which the caveat below says is an assumption. For the obelisks and the mycoviroids no rate is held, so the step is not answered for them.

**A prediction, written before any clade is assembled.** Every clade of viroid-like RNAs that this question assembles, and whose sequences are not saturated, will be bounded below 1,000 years. A clade bounded above 100,000 years would need a rate below 3.75 x 10^-6, and would be a result about the rate and not about the origin. The prediction is dated 1 December 2026; no clade has been assembled.

**What this pass does not do.** It does not change the wording of the hit in Section 18.1, which is a reformulation of a criterion and a decision of its own, and it does not date any clade.

#### Version 5.101: the hit of step 1 is withdrawn, by decision D-0037

The reading of version 5.64 is acted on. Step 1 of the programme keeps its work, which is the row this question asks for, and has no hit of its own: a clade is *dated* or *bounded from below only*, in this question's words, and a young date is an input to step 2. Section 18.1 carries the restated cell and Figure 7's caption says so. The row of Section 2.2 on the age of clades is marked as not separating the two views.

Nothing is dated by this. The question stays as it was: no clade has been assembled, and the prediction of version 5.64, that every clade of viroid-like RNAs that is not saturated will be bounded below 1,000 years, is untested.

### Q-048 · How many core cellular systems exist in two unrelated versions, and are they more than replication alone?

**Status:** proposed · **Needs:** data · **Threads:** T-07, T-08

#### The question

Step 6 of the programme (Section 18.1) is a "census of core cellular systems that exist in two unrelated versions; search near the root for genes entering from outside the tree", and a hit is "more doubled systems than replication alone". Conjecture W9, that LUCA had neighbours of separate origin, names the census as its test, and the programme lists the step for W8 as well, that there was never a single LUCA. **No question holds it.** The one doubled system the literature this repository has read states is the replication machinery: the abstract of Leipe, Aravind and Koonin (1999) says that several core components of the bacterial replication machinery are "unrelated or only distantly related" to the functionally equivalent components of the archaeal and eukaryotic one, "in sharp contrast" to transcription and translation, whose principal proteins are highly conserved. The census asks whether replication is the only one.

#### Why no existing question holds it

Q-015, closed, asked whether the number of distinct architectures saturates while sequences accumulate, which is a count of folds and not of systems; Q-035 asks whether new genes form inside existing genomes; Q-036 asks what stands next to each not-yet-living structure on the living side. None counts systems that exist twice in unrelated versions in cells whose descent from one ancestor is not in dispute. Step 6 is the programme's step for W8 and W9, and it has no place to be kept.

#### What would close it

A table of core cellular systems, one row each, with: the system; whether it exists in one version, in two unrelated versions or in two distantly related ones across the domains; the source for each, with the level it was read at; and whether the unrelatedness is demonstrated by structure or inferred from the absence of a sequence match, which Q-045's distinction between a relative found and an ancestor found applies to. Then the count against replication alone. **The candidate systems are named here from memory and not from a source read in this repository, and are marked so:** membrane lipid stereochemistry, cell division, the packaging of the chromosome, and the machinery of DNA repair. None has been read for this question.

#### Where it stands

Not run. The only doubled system with a source read here is replication, at the level of an abstract.

#### Steps

- [ ] The list of core systems fixed before any is classified, with the reason for each
- [ ] Each system classified, with a source and its reading level, and structure told from sequence
- [ ] The search near the root for genes entering from outside the tree set out as its own part
- [ ] The count against replication alone stated, whichever way it comes out
- [ ] Conjectures W8 and W9 brought to what it shows, in their own pass

#### Caveat

Two versions of a system are the same event as one origin with a divergence that erased their likeness, or as two origins, and a sequence method cannot tell them apart below its threshold (Q-042). A doubled system is the hypothesis's test and not its proof, and a count of one, replication alone, is the paper's standing result and is not made worse by this question.

### Q-049 · Which measurements can tell beginnings that are frequent and get stuck from beginnings that were few and long ago?

**Status:** answered · **Needs:** data · **Threads:** T-06, T-13

#### The question

The paper sets two pictures against each other. In one, beginnings are frequent and get stuck: new lineages keep starting and nearly all stay small. In the other they were few and long ago: everything seen now descends from old lineages, and what appears in a sample has arrived from somewhere else.

The search programme of Section 18.1 was put together one step at a time, and what each step could tell was found afterwards. Version 5.64 found that two of its steps are met by a rate or an age alone, whichever picture is true; version 5.96 that the one method tried for a third misses descent that is known; version 5.97 that the one rate measured follows an element whose sequence was known in advance, which makes its appearance an arrival or a return under either picture. So the question is asked before any more data are fetched: **for each measurement, what does each picture predict, and is the difference larger than the noise at a size that can be reached?**

#### What would close it

A table of the measurements the programme names: what each picture predicts for it, whether it can tell them apart, and at what amount of observation. For the measurements where it is a matter of amount, the amount comes from a simulation of the design under both pictures. For those where it is a matter of kind, the reason is given from the record.

#### Where it stands

**Answered in version 5.112, and against the programme as it stood.** No measurement the programme has in hand can tell the two pictures apart. Five cannot as a matter of kind. The step it marked as most decisive had a hit, a rate above zero, that arrival meets under either picture; it is restated (D-0038). What could tell them apart is a cohort with every lineage catalogued, read against a calibration made on the same class, or a closed vessel with controls larger than itself, and neither exists. One task is left: the calibration on the class a cohort would catalogue. **Done in version 5.115, on the obelisks:** 1,441 of the 1,744 clusters of the survey that named them still have a recognisable relative when hidden (0.826), and a sequence with no relative never met the test at that threshold. So a calibration exists for one class, and the catalogue of every cluster at each visit of a cohort does not.

The account of how this was reached follows, as it was written. ~~Open.~~ The model, the two designs to be simulated and what is expected of them are in the section of version 5.105 below, written before the simulation was run. **Run in version 5.106.** Five measurements of the programme cannot tell the pictures apart as a matter of kind. A cohort with a full catalogue can, only through a calibration of how often an arrival has a recognisable relative, on a hundred known lineages at the least, and that calibration has not been made. A closed vessel can, with controls several times its own exposure and three to eight beginnings expected in it. Neither is in hand. **A first calibration was made in version 5.111, on the viroids:** with names joined into lineages, 30 of 38 still have a relative when hidden, nine in ten in one family and none of five in the other. The share is not one number, and a calibration cannot be borrowed from one class for another.

#### Steps

- [x] The two pictures written as a model with parameters, and the designs to be simulated named (version 5.105)
- [x] The simulation run, and its tables set beside what was expected (version 5.106: three of four expectations held in whole or in part, one failed)
- [x] The calibration that the first design needs, specified against a real database: which known lineages, hidden how (version 5.111: taken once, for the viroids; it has to be made again on the class a cohort would catalogue, and that is not done)
- [x] The verdict for each step entered where the programme lists it, in Section 18.1, in a pass of its own (version 5.108)
- [x] The hit of step 11, *any non-zero appearance rate*, restated: it is met by arrivals under both pictures (found in version 5.108; restated in version 5.112, D-0038)
- [x] The calibration made on the class that a cohort of people would catalogue, with lineages defined by sequence before anything is hidden (a residual task; version 5.111 says why the one on viroids cannot be borrowed; done in version 5.115 on the obelisks: 1,441 of 1,744 clusters keep a relative when hidden)

#### Caveat

A simulation says what a design could see if the world were like the model. Every input here is a parameter and none is measured. It can show that a design cannot tell the pictures apart; it cannot show that one which could, will.

#### Version 5.105: the model, the two designs and what is expected, written before the simulation is run

Written on 2 December 2026. `analysis/two_pictures.py` has been run on nine constructed cases and on nothing else.

**What cannot tell the pictures apart, as a matter of kind. These are already on record, and no amount of data changes them.**

| Measurement | Why it cannot | Where |
| --- | --- | --- |
| The age of a clade (step 1) | At the rates held, every clade that can be dated is young under both pictures | D-0037, Q-047 |
| A precursor not found (step 2), for anything older than about two centuries | The threshold can no longer find a precursor that was real | D-0037, Q-046 |
| The appearance of an element whose sequence is known in advance (step 11, as run) | Such an element exists elsewhere, so its appearance in a host is an arrival or a return under both | Q-001, Section 4.2 |
| Likeness among the distant members of a group, nested or flat | The one method tried does not see descent where descent is known | Q-038 |
| Which organisms come and go with an element | It bears on what appeared, not on which picture holds, and the test made had little power | Q-017 |

**What might, as a matter of amount. Two designs are simulated.**

**Design 1: a cohort watched, with every circular RNA catalogued at each visit** (the step of Q-001 that has not been taken). An appearance is a lineage seen in a host where it was not seen before. Under both pictures lineages arrive from elsewhere. Of the arrivals a share has a relative that can still be recognised in what has been sequenced; the rest arrive as orphans, because their relatives were never sampled or have diverged past recognition. Under the first picture there are beginnings as well, and a beginning never has a relative. So the orphans are a fixed share of the arrivals under the second picture, and that share plus the beginnings under the first. **The share is not known, and everything turns on it.** It can be estimated by a calibration: hide each of a number of known lineages from the database in turn, and ask whether a relative of it is still found. The test is then whether orphans are commoner among the appearances than among the calibration lineages.

**Design 2: a closed vessel, with controls** (step 10; Q-022). Events in the test vessels come at some rate under the first picture and not at all under the second, on top of a background of things carried in, which the controls have too. The test is whether the count in the test vessels is larger than the controls' exposure allows.

**The rule.** A design *can tell the pictures apart at a stated amount* if its test says that something begins in at least four simulated cases of five under the first picture, and in no more than one of twenty under the second.

**What is expected, written before the tables are made.**

- **E1. The calibration puts a ceiling on design 1 that no number of appearances lifts.** With a calibration on twenty lineages, one beginning for every ten arrivals or fewer is never told, whatever share of arrivals has a relative.
- **E2. One beginning for every thirty arrivals is told only in the most favourable corner:** nearly every arrival with a relative (0.95) and a calibration on a thousand lineages.
- **E3. No case is told with fewer than thirty appearances.** The cohort of Q-001 has one, of one element.
- **E4. For the vessel:** with no background and controls of the same exposure as the tests, about eight beginnings must be expected; with controls ten times as large, about three; and with as much background as beginnings and controls of the same size, about thirty.

**What the simulation leaves out.** Appearances are taken as independent. The calibration lineages are taken to be like the arriving ones, which is the assumption a real calibration would have to defend. An arrival and a beginning are taken to be detected equally. And a beginning is taken never to have a recognisable relative, which is the hypothesis's own account of one.

#### Version 5.106: the tables. A cohort can tell the pictures apart only through a calibration it does not have, and a vessel only with controls larger than itself

Run on 2 December 2026 after the expectations of version 5.105 were committed; the saved run is `analysis/two-pictures-results.txt`, with every cell. Nothing in it is a measurement.

**Design 1, a cohort with every circular RNA catalogued.** The number of appearances at which the test tells the first picture from the second four times in five. *Never*, with a figure, means that no number of appearances does it, and the figure is the power when appearances are without limit: the ceiling that the calibration sets.

| Beginnings for arrivals | Calibration on | Half the arrivals have a relative | Eight tenths | Nineteen in twenty |
| --- | --- | --- | --- | --- |
| one for every thirty | 20 lineages | never (0.07) | never (0.06) | never (0.00) |
| one for every thirty | 100 lineages | never (0.06) | never (0.12) | never (0.26) |
| one for every thirty | 1,000 lineages | never (0.22) | never (0.53) | 3,000 appearances |
| one for every ten | 20 lineages | never (0.05) | never (0.07) | never (0.00) |
| one for every ten | 100 lineages | never (0.19) | never (0.48) | 1,000 appearances |
| one for every ten | 1,000 lineages | 10,000 appearances | 1,000 appearances | 100 appearances |
| three for every ten | 20 lineages | never (0.24) | never (0.41) | never (0.72) |
| three for every ten | 100 lineages | never (0.69) | 100 appearances | 30 appearances |
| three for every ten | 1,000 lineages | 300 appearances | 100 appearances | 30 appearances |
| one for every one | 20 lineages | never (0.72) | 30 appearances | 10 appearances |
| one for every one | 100 lineages | 100 appearances | 30 appearances | 10 appearances |
| one for every one | 1,000 lineages | 30 appearances | 30 appearances | 10 appearances |

**Design 2, a closed vessel with controls.** The number of beginnings that must be expected in the test vessels.

| Background events for every beginning | Controls of the tests' exposure | Three times it | Ten times it |
| --- | --- | --- | --- |
| none | 8 | 5 | 3 |
| three for every ten | 12 | 8 | 8 |
| one for every one | 20 | 20 | 12 |
| three for every one | 50 | 30 | 30 |

**What was expected, beside what came.**

- **E1 held.** With a calibration on twenty lineages, one beginning for every ten arrivals or fewer is never told, at any share of arrivals with a relative; the ceiling is 0.07 at most.
- **E2 held.** One beginning for every thirty arrivals is told in one cell only: nineteen arrivals in twenty with a relative, a calibration on a thousand lineages, and then 3,000 appearances.
- **E3 failed.** It said that no case is told with fewer than thirty appearances. Three are told with ten: as many beginnings as arrivals, where nineteen arrivals in twenty have a relative. That is the corner in which half of everything that appears is an orphan and almost nothing else is.
- **E4 held in two parts of three.** With no background, eight beginnings must be expected with controls of the tests' size and three with controls ten times as large, as expected. With as much background as beginnings and controls of the same size it is twenty, where about thirty was expected.

**What the tables say.**

1. **The cohort design turns on the calibration, and no amount of watching replaces it.** With twenty calibration lineages nothing short of one beginning for every arrival is told, and that only where most arrivals have a relative. With a hundred, three beginnings for every ten arrivals are told in two columns of three. One for every ten is told with a hundred calibration lineages only where nineteen arrivals in twenty have a relative, and otherwise needs a thousand; and one for every thirty is all but out of reach.
2. **The share of arrivals that have a relative matters as much as the number of beginnings.** Where half of all arrivals are orphans for ordinary reasons, a tenth as many beginnings are lost among them even with a thousand calibration lineages, short of 10,000 appearances.
3. **Taking the calibration for the truth says that something begins when nothing does.** With a thousand appearances under the second picture, a test that treats the calibration's estimate as exact says so 42, 32 and 11 times in 100 for calibrations on twenty, a hundred and a thousand lineages; the test that carries the calibration's own uncertainty, 2 to 4 times. A cohort study that estimated its share of orphans once and then counted orphans against it would find beginnings in a world that has none.
4. **The cohort this project has is not in the table.** It has one appearance, of one element whose sequence was known in advance, which no cell counts. What the design needs is the catalogue at every visit that Q-001 lists as a step not taken, and a calibration that nobody has made.
5. **A vessel needs controls larger than itself, or it needs five events to say anything.** With controls of the tests' size and nothing in them, one event in the tests is as likely as not under the second picture, and five are needed before the test speaks. With any background the number rises quickly: with three background events for every beginning, thirty to fifty beginnings must be expected.

**What it means for the programme, said once.** Of the measurements the programme names, five cannot tell the pictures apart as a matter of kind (version 5.105). Of the two that might, the cohort needs first a calibration of the database, on a hundred known lineages at the least, which is work on data and has not been specified; and the vessel needs a rate of beginnings high enough that three to eight are expected in the exposure run, with controls several times that exposure. Neither is in hand. **The order of the work is therefore the calibration before any further fetching,** which is what Q-020 has said of detection since version 3.2 and is now said of relatedness as well.

**What it does not show.** That either design would work in the world. That beginnings and arrivals are detected alike, or that a beginning has no recognisable relative, both of which are taken for granted here. And nothing about how many appearances a real catalogue would hold: that needs the catalogue.

#### Version 5.110: a first calibration designed, with what is expected, before any sequence is compared

Written on 2 December 2026. The cohort design of version 5.106 turns on one unknown: the share of arriving lineages that have a relative still recognisable in what has been sequenced. This is the third step of this question taken once, for one class in which many lineages are known: the viroids.

**The data** (`analysis/calibration/`, with source and checksum): the 16,717 records of the two viroid families of 200 to 500 nucleotides in the NCBI nucleotide database on that day. What has been looked at is the number of records in each family and that they carry 87 names of organism. No sequence has been compared with another.

**What a lineage is here:** a species, as the record names it, with at least five records. That is a catalogue's decision and not a measurement.

**What is hidden and what is asked.** Every record of one species is hidden. Does any record of any other species hold a stretch that is a relative of one of the hidden species' records? Up to ten records of the hidden species are tried, on both strands, each read as a circle; other species are searched in up to a hundred of their records.

**What a relative is, fixed now.** The two records share an exact word of 16 nucleotides, and along the diagonal of that word there is a window of 40 columns of which at least 85 percent are identical, without gaps; or, for the five records of other species that share most words with the query, a local alignment with gaps reaching the same. These are the thresholds of Q-046. The same is computed at 30 columns and 80 percent and at 60 columns and 90 percent, without the alignment with gaps, to show how much the answer leans on the threshold.

**The program,** `analysis/relatedness_calibration.py`, has been run on eight constructed cases: a relative planted in another species is found, on either strand and across the ends of a circular record; an unrelated record has none; a relative inside the hidden species does not count.

**What is expected, written before the program is run on the records.**

- **C1.** Between 30 and 60 species have at least five records. **So the calibration is itself on fewer than the hundred lineages that version 5.106 found to be the least that serves.**
- **C2.** At the threshold read, between four and eight species in ten still have a relative when hidden.
- **C3.** The answer leans on the threshold: at 60 columns and 90 percent fewer than four in ten have one, and at 30 columns and 80 percent more than seven in ten.
- **C4.** The 95 percent interval at the threshold read is at least 0.25 wide.
- **C5.** The share is higher in the family *Pospiviroidae* than in *Avsunviroidae*.

**What it will not show, whichever way it comes out.** Viroids are pathogens of crop plants, sought, named and kept by the people who study those crops; a class of circular RNA met in a cohort of people may be sampled quite differently, and its share may be nothing like this one. A species name is not a lineage of the kind a catalogue of appearances would hold. And a relative that shares no exact word of 16 nucleotides is not looked for, so the share found is a lower bound.

#### Version 5.111: the result. Nine in ten in one family and none in five in the other, and a name is not a lineage

Run on 2 December 2026 after the design and the expectations of version 5.110 were committed; the saved run is `analysis/relatedness-calibration-results.txt`. Of the 16,717 records, 16,427 hold only the four letters and were read; they carry 87 names of organism, and 50 names have at least five records.

| Expectation | Result | |
| --- | --- | --- |
| C1. Between 30 and 60 species have at least five records | 50 | held |
| C2. At the threshold read, four to eight species in ten have a relative when hidden | **44 of 50, 0.88** (95 percent interval 0.76 to 0.95) | failed: it is higher |
| C3. Fewer than four in ten at 60 columns and 90 percent; more than seven in ten at 30 columns and 80 percent | 0.76 and 0.94 | failed in its first half: the share leans on the threshold much less than was expected |
| C4. The interval at the threshold read is at least 0.25 wide | 0.19 | failed |
| C5. The share is higher in *Pospiviroidae* than in *Avsunviroidae* | 39 of 42 against 5 of 8 | held |

**The design counted names, and a name is not a lineage.** This was said in the design as a caution and not acted on, and it decided the result. The database holds one species under two names, an old one and a new one, or a species and a named variant of it: *Avocado sunblotch viroid* and *Avocado sunblotch viroid B*, *Hop stunt viroid* and *Hop stunt viroid - citrus*, a species under its common name and under its new binomial. **So a species hidden under one name was found under the other,** and the share was pushed up by the catalogue and not by descent.

**Recounted with names joined, after the result was seen, and so exploratory.** Names are joined where their records are one lineage by sequence, an alignment over 80 percent of the shorter record at 90 percent or more, and a whole lineage is hidden. The 77 names with relatives of that kind make 38 lineages with at least five records. **Thirty of the 38 still have a relative when hidden: 0.79, with an interval of 0.63 to 0.90.** The joining is by single links, and one name that stands between two species joins them; one lineage here holds eight names and 1,729 records, which is more than one species.

**The share is not one number.** In *Pospiviroidae* 30 of 33 lineages have a relative in another lineage. In *Avsunviroidae* none of 5 has. The two families are one class in every catalogue, deposited by the same community in the same database, and a lineage hidden from one is nearly always recognised while a lineage hidden from the other never is. **A calibration made on one class of circular RNA says nothing of another,** and the assumption the simulation of version 5.106 rests on, that the calibration lineages are like the arriving ones, is the part of the cohort design most likely to fail.

**What it means for the cohort design, with the table of version 5.106 beside it.** A calibration on 38 lineages with a share near eight tenths tells the two pictures apart only where beginnings are at least about as many as three for every ten arrivals, and with a hundred appearances or more. That is for viroids. For the class a cohort of people would catalogue, the calibration has not been made, and this result says it has to be made on that class and cannot be borrowed.

**What it does not show.** Anything about the circular RNAs of a human cohort. That the eight lineages with no relative arose apart from the others: a relative that shares no exact word of 16 nucleotides was not looked for, and the share found is a lower bound. And the names were joined by a rule made after the result was seen.

#### Version 5.112: answered, and its forecast scored

The last step that was open, the hit of step 11, is restated by decision D-0038: not a rate of appearance above zero, which arrival gives under either picture, but an excess of appearances with no recognisable relative over what a calibration on the same class allows.

**The question as it was put is answered.** For each measurement the programme names, what each picture predicts and whether the difference can be seen at a size that can be reached: the table is in Section 18.1 and the amounts are in the section of version 5.106. One task is left, and the question is marked answered and not closed for that reason.

**The forecast of 2 December 2026** gave 0.70 to the branch that came: a cohort design with a ceiling set by its calibration and far beyond the present cohort, and a closed vessel that can tell with controls several times its size. It gave 0.25 to neither design being able to tell at any size that could be reached, and 0.05 to a cohort of the present size being able to. This is the first forecast of this repository to be scored, and it is one question; the program prints the score.

#### Version 5.114: the calibration on the obelisks, designed before any sequence is compared

Written on 2 December 2026. The residual task of this question is the calibration on the class that a cohort of people would catalogue. That class is the one this project has followed since version 5.15: the obelisks. The survey that named them deposits them already clustered by sequence, and the table is small.

**The data** (`analysis/calibration/obelisks.tsv.gz`, with source and checksums): 7,202 obelisks, each with its sequence and the two clusters the survey put it in, at 80 and at 95 percent identity. What has been looked at is the number of each: 1,744 clusters at 80 percent, of which 774 have one member and 369 have five or more; 2,158 at 95 percent. No sequence has been compared with another.

**What a lineage is here: a cluster at 80 percent identity, as the survey made it.** This is what the calibration on viroids lacked. The lineages are defined by sequence, by another party, before anything is hidden.

**What is hidden and what is asked.** Every cluster is hidden in turn, all 1,744. Does any obelisk of another cluster hold a relative of the hidden one's centroid, or of up to two other members of it? Both strands, each read as a circle.

**What a relative is,** as in version 5.110: an exact shared word of 16 nucleotides, and along its diagonal a window of 40 columns at 85 percent or more, without gaps. Two things are given up for size and both make the share a lower bound: only every fourth word of the database is indexed, so a shared stretch must be 19 nucleotides long to be sure of being met; and no alignment with gaps is tried. The same at 30 columns and 80 percent and at 60 columns and 90 percent. And once more at the finer level: every cluster at 95 percent hidden in turn.

**What is expected, written before the program is run on the table.**

- **O1. Fewer than half of the clusters at 80 percent have a relative in another cluster,** and the share lies between 0.1 and 0.4 at the threshold read. The clusters were made at 80 percent identity over the whole length, and the class is reported as very diverse.
- **O2.** Clusters of one member have a relative less often than clusters of five or more.
- **O3.** The share at 30 columns and 80 percent is at least one and a half times the share at 60 columns and 90 percent.
- **O4.** At the level of 95 percent the share is higher than at 80 percent by at least a tenth, because the members of one wider cluster are each other's relatives.

**What the result will be read against.** The table of version 5.106. With more than a thousand calibration lineages the calibration's own uncertainty is small, and what remains is the share itself: where half or more of all arrivals would be orphans for ordinary reasons, one beginning for every ten arrivals needs about ten thousand appearances to be told.

**What it will not show.** The clusters are of what one survey found in public data, searched in one way; an obelisk that arrives in a person and belongs to a cluster nobody has sequenced is exactly what this cannot count. And a lineage of the kind a cohort would catalogue may be finer or coarser than a cluster at 80 percent.

#### Version 5.115: the result for the obelisks. Eight clusters in ten keep a relative where fewer than half were expected, and the element this project followed is one of the orphans

Run on 2 December 2026 after the design and the expectations of version 5.114 were committed and pushed; the saved run is `analysis/relatedness-calibration-obelisks-results.txt`.

| Expectation | Result | |
| --- | --- | --- |
| O1. Fewer than half of the clusters at 80 percent have a relative in another cluster; between 0.1 and 0.4 at the threshold read | **1,441 of 1,744, 0.826** (95 percent interval 0.808 to 0.844) | failed, by a factor of two or more |
| O2. Clusters of one member have a relative less often than clusters of five or more | 619 of 774 (0.800) against 327 of 369 (0.886) | held |
| O3. The share at 30 columns and 80 percent is at least one and a half times the share at 60 columns and 90 percent | 0.967 against 0.420 | held, with the reservation below about the first figure |
| O4. At 95 percent the share is higher than at 80 percent by at least a tenth | 1,875 of 2,158, 0.869, against 0.826 | failed: higher by 0.04 |

**The first expectation was wrong about the class.** It was reasoned from the clusters having been made at 80 percent identity over the whole length, and from the class being reported as diverse. A relative here is a stretch of 40 columns, and most clusters share one with another cluster. A cluster at 80 percent is a fine unit, and most of them have neighbours.

**The program committed with the design could not have printed its result.** Its exact interval multiplied a binomial coefficient too large for a float at 1,744 trials, and stopped with an error. It was repaired before the run, in logarithms, with a constructed case for 1,744 trials, and the saved run for the viroids was reproduced exactly after the repair. The design, the thresholds and the data were not touched.

**Added after the result was seen, and not predicted: how often a sequence with no relative meets the test.** Every sequence asked was replaced by a decoy of itself, read backwards or with its letters in random order, and asked again of the same database. At the threshold read, none of 1,744 decoys of either kind found a relative, and none did at 60 columns and 90 percent. **At 30 columns and 80 percent, 213 of 1,744 read backwards (0.122) and 87 with letters in random order (0.050) did.** So the loosest threshold is met by chance in a database of this size, and an unknown part of its figure of 0.967 is chance. The calibration on viroids of version 5.111 had no such control, ~~and its figure at the same threshold, 0.94, is not known to be above chance.~~ **The control was run in version 5.121: at most one decoy of 50 meets that threshold, so the figure is above chance.**

**The element whose appearance this project measured is one of the orphans.** The cluster of Obelisk-alpha, hidden, has no relative in another cluster at the threshold read, nor at the strict one; it has one only at the threshold that a decoy meets. Had it not been in the catalogue, its appearance in a donor would have counted as an appearance with no recognisable relative, which is the kind the restated hit of step 11 counts. About 17 known clusters in 100 would count so. It is one element, chosen because it was known, and it tests nothing.

**Read against the simulation of version 5.106,** by the program and not by eye, with the share found and the 1,744 clusters as the calibration. Each cell is the number of appearances a cohort needs for the test to tell the two pictures apart four times in five.

| A relative is | Share with a relative | Three beginnings for every hundred arrivals | One for every ten | Three for every ten | One for every arrival |
| --- | --- | --- | --- | --- | --- |
| 40 columns at 85 percent, the threshold read | 0.826 | more than 10,000 | 300 | 100 | 30 |
| 60 columns at 90 percent | 0.420 | at no number: the power with appearances without limit is 0.26 | 3,000 | 300 | 100 |
| 30 columns at 80 percent, which 5 to 12 decoys in 100 meet | 0.967 | 1,000 | 100 | 30 | 10 |

The section of version 5.114 said what the result would be read against on the premise that half or more of all arrivals would be orphans. The premise did not come.

**What it changes.** Decision D-0038 says that nothing this project holds can evaluate the restated hit of step 11, for want of two things: a catalogue of every lineage at each visit, and a calibration on the class of a human cohort. The second now exists for the obelisks, with the limits below. The first does not, and is the work that follows: every cluster looked for in every sample of a cohort, with the samples that were counted and found empty.

**What it does not show.**

- That a relative found is one by descent. A stretch of 40 columns shared by two clusters may be an element that moves between them or one that many of them carry; what the shared stretches are was not looked at.
- The share for a lineage that nobody has sequenced, which is what an arriving orphan would be. The clusters hidden are ones the survey found, and that hidden known lineages are like arriving ones is assumed. Version 5.111 found the share to differ between two families of viroids; whether it differs between groups of obelisks was not asked.
- The shares are lower bounds: every fourth word is indexed and no alignment with gaps is tried.
- The grain. A cohort's catalogue has to be cut into the same units as the calibration, clusters at 80 percent identity, or the share does not apply to it.
- All 7,202 come from one survey's search of public data, and where each was assembled was not used.

#### Version 5.121: the control that the calibration on viroids lacked

Version 5.115 found that among the obelisks a sequence with no relative meets the loosest threshold in 5 to 12 cases in 100, and said that the figure given for the viroids at that threshold, 0.94, was not known to be above chance. **It is above chance.** The same control was run on the viroids on 2 December 2026: every sequence asked in version 5.111 was replaced by a decoy of itself, read backwards or with its letters in random order, and asked again in the same way; the saved run is `analysis/relatedness-calibration-results.txt`, whose earlier lines are reproduced exactly.

At 40 columns and 85 percent, and at 60 columns and 90 percent, no decoy of the 50 species finds a relative, of either kind. At 30 columns and 80 percent none of 50 read backwards does, and one of 50 with its letters in random order (0.02, interval 0.00 to 0.11). Against that, 47 of the 50 species found one.

So the doubt of version 5.115 is withdrawn for the viroids. The two classes differ in this as well: a threshold that chance meets among 7,202 sequences of about a thousand nucleotides is one it hardly meets among viroids of a third that length. **A threshold has to be tried on decoys in the database it is used on.** With 50 species the control cannot see a rate of chance below about seven in a hundred, which is the upper end of the interval for none of 50.
