# Verification audit of 30 November 2026

Pasted as received and integrated in version 3.6. The verdicts it produced are in
Supplement H and in the sections and records named below.

**What was stripped in saving it:** the response carried inline link URLs with
long per-session access tokens appended (watermark query strings). Those are
useless outside the session that made them and would have made this file
unreadable, so each is replaced by the publisher's name or the DOI, which is
what identifies the source. Nothing else is altered. Every DOI, number, quotation
and search query below is as received.

**Its own statement of scope**, which matters for how much weight each item
carries: source access as of 30 November 2026; the basis was the briefing of
version 3.5 and not the manuscript or the atom records, so it did not verify the
project's internal counts or any claim not quoted to it verbatim. "Full text"
means the original publication was read, including the relevant results, methods
and discussion; supplements are flagged separately. No FASTQ was reprocessed. Its
own calculations are identified where made.

This was the fifth audit of this project and the first to be asked explicitly to
verify the project's own citations rather than to criticise its reasoning. Nine
of the eleven secondary-only entries it was given came back resolved, and two of
those resolutions corrected what this paper had said about the source.

---

## What it overturns

Its own summary: errors were shown in parts of the project's reasoning, but no
resolution of the general hypothesis was supplied. The most important corrections
concern the comparison of the 1996 and 2025 papers, the interpretation of the
closed vessel, and the certainty assigned to historical precursors.

It separates **a claim contradicted by the source**, **a conclusion exceeding the
measurement**, and **a claim still unverified**.

| Claim or assumption of ours | Verdict | Basis |
| --- | --- | --- |
| "The 2025 paper undercuts the DNA-competition explanation of Biebricher and Luce 1996" | **Too strong as stated.** 1996 studied T7; 2025 the multisubunit RNAP of *E. coli*. In 1996 RNA initially lost the competition with DNA and its amplification later prevailed. The inhibition of appearance of product without added RNA template was a separate experiment. Different experiments, different endpoints | 1996: DOI 10.1002/j.1460-2075.1996.tb00712.x [full text]; 2025: DOI 10.1261/rna.080238.124 [full text] |
| "ITP is not a cellular substrate" | **Literally false.** ITP is a non-canonical nucleotide, can arise in cells and leads to inosine incorporation into RNA. A correct argument against the physiological relevance of the experiment must concern concentrations, composition and conditions, not the absolute absence of ITP from cell biology | *Disease-associated inosine misincorporation into RNA hinders translation*, 2022, DOI 10.1093/nar/gkac709 [full text] |
| Closing the vessel suffices to attribute a later signal to new acquisition of competence | **It does not suffice.** Closure removes influx after the moment of closure. What remains: initially present competent templates, their later activation, and material introduced during preparation. This limits the conclusion; it does not deny the advantage of a closed system | Identifiability analysis; empirical precedent for seeding of amplification by trace RNA: Chetverin and colleagues, 1991, DOI 10.1016/0022-2836(91)90729-P [abstract] |
| A large cumulative dilution excludes initially present material as the source of a lineage | **It excludes survival of the same molecules without copying; it does not exclude their amplifying progeny.** The passage count therefore matters for sustained propagation but does not by itself settle the origin of competence | Formal conclusion about the passage experiment; reference DOI 10.1073/pnas.70.3.934 [abstract; full text not obtained] |
| L1 and L2 are confirmed level 4 records | **Status unverified.** The available abstracts document inference of provenance from sequence. They do not suffice to confirm initial non-competence of an identified precursor in the same vessel. I do not claim the appropriate controls are absent from the full papers | L1: DOI 10.1016/0022-2836(91)80067-5; L2: DOI 10.1021/bi00250a038, PMID 7524666 [abstracts] |
| Recombination and ligation belong automatically among the false positives of Q-022 | **No.** They may be the actual mechanism by which RNA of new competence arises. What would be false is a conclusion about a particular route of origin or about independent origin, which such a result does not demonstrate | Chetverin and colleagues, 1997, DOI 10.1016/S0092-8674(00)81890-5 [full text] |
| QuantMeta supplies the needed LOD95, and Miller 2013 supplies a general inflation multiplier | **Both simplifications are wrong.** QuantMeta does not calibrate LOD95 for short circular RNA. In Miller the direction and size of the error depend on the parameter, the year and the habitat | DOI 10.1093/nar/gkaf118; DOI 10.1371/journal.pone.0065808 [full texts; for Miller also the original figure] |

**Its stated chief consequence:** Q-022 remains a sensible task, but its result will
first be a rate of a **defined transition to productive copying in a specified
enzymatic environment**. Converting that into a rate of origination of life
requires an additional, explicit argument. Two productive rounds are not yet a
measurement of lineage persistence or of independence of origin.

---

## Block A — the credibility debt

### A1. Galls, Mueller, Greenwald and Fire, RNA, 2025

DOI 10.1261/rna.080238.124; PMID 39965927; PMC12001968. Version read: early-online
text of 18 February 2025; agreement of every detail with the later issue version
was not compared.

| Question | What was measured | What the authors state | Meaning for the project | Source + level |
| --- | --- | --- | --- | --- |
| Was DNA with a promoter not inhibitory? | Extended products at **10 nM DNA and 85 nM RNAP**. Conditions included **10 mM MgCl₂**, "**1 mM NTPs**", **15 min at 37 °C**, then **10 min with DNase**. The control without DNase also gave the longer product | Verbatim: **"did not appear to be suppressed by the presence of a promoter-containing DNA template"** | This is the authors' observation. It is not a fitted inhibition curve against rising DNA at constant input RNA | DOI 10.1261/rna.080238.124 [full text] |
| What endpoint? | Gels and sequences of 3′ extensions | RNA-dependent extension of RNA | No productive second generation and no sustained cycle were demonstrated | same [full text] |
| Do other concentrations concern the same test? | Separate RNA-only assays generally used **0.85 µM RNAP, 1 µM RNA, 20 mM MgCl₂ and 4 mM NTPs** | Activity was analysed in several settings | These concentrations must not be attributed to the experiment with DNA | same [full text] |

The reported **88 %** is not recomputed here: the raw numerator and denominator were
not obtained. The denominator covered reads beginning with the full expected
transcript sequence, not all RNA.

#### What the 1996 paper actually showed

Its full text was obtained, so the following is no longer a secondary account.

| Measurement in 1996 | Authors' conclusion | Meaning for the comparison |
| --- | --- | --- |
| **20 nM plasmid and 20 nM T7rp1 RNA**, at **1 µM T7 RNAP**. Transcription dominated initially; RNA amplification later prevailed | Preference for DNA was not an absolute block on propagation of an already existing RNA template | The claim "DNA always prevents RNA replication" cannot be attributed to this paper |
| Separate test: **0.5 µM T7 RNAP**, **50 µg/mL pUC18 DNA**, **20 h, 37 °C**. pUC18 contained no T7 promoter; the RNA obtained was not suitable for further amplification in the assay used | DNA inhibited the appearance of an amplifiable product in a reaction with no added RNA template | A different endpoint from extension of RNA by *E. coli* RNAP in 2025 |

Source: C. K. Biebricher, R. Luce, *Template-free generation of RNA species that
replicate with bacteriophage T7 RNA polymerase*, EMBO Journal 15:3458–3465, 1996;
DOI 10.1002/j.1460-2075.1996.tb00712.x [full text].

### A2–A5. Mechanisms and calibration

| Question | What was measured | What the authors state | Meaning for the project | DOI + level |
| --- | --- | --- | --- | --- |
| **A2. Hao and colleagues, PLOS Pathogens, 2026: experiment against AlphaFold3** | RIP/coIP, BiFC, RNA binding in EMSA, zinc-finger mutations, C-terminal deletion of TFIIIA-7ZF and change in PSTVd accumulation | Verbatim boundary: "Using AlphaFold3, the structure of the remodeled Pol II with PSTVd RNA and TFIIIA-7ZF was predicted" | Contacts and function have experimental support. The atomic geometry of the whole complex is a prediction. No productive generations were counted and no single rate-limiting step for the cycle was identified | 10.1371/journal.ppat.1014200 [full text] |
| **A3. López-Galiano and colleagues, NAR, 2026: which motifs, what function?** | HHR detected, including type I HHR in chrysoviruses and fusariviruses, plus delta-like and twister motifs in other groups. Tightest translational test: RNA2 region of **HvV145S**, covering the 5′ UTR and **72 nt** of coding region, placed between luciferase reporters in *Cryphonectria parasitica*. G159U and deletions covering the motif abolished downstream signal. In plants: HHR of BrcCV1, VdCV1, RnMBV1, the delta-like motif of NewtDV and HH9 | The authors propose ribozyme use for translation initiation but leave the mechanism unresolved | Function is context-dependent. A catalytic mutation may simultaneously damage an IRES-like structure. The rapidly self-cleaving HH9 did not increase the downstream reporter. Not every motif found has experimentally demonstrated translational function | 10.1093/nar/gkag1106 [full text; SI not separately read] |
| **A4. Formiglia and colleagues, mBio, 2026: replication or presence?** | For the **712-nt TsvlRNA1**, linear and circular forms of both polarities detected by Northern. Infectious clones and HHR mutations examined. After co-incubation of mycelia, RNA was detected in initially negative recipients; the authors report no detectable transgene in recipients | Results support replication and transmission between *Trichoderma* species | The evidence goes beyond presence. A system with a defined donor, recipient and negative contact controls is stronger than shared environmental detection. It does not measure the origin of a new lineage. The transgene control image in S5 was not independently assessed | 10.1128/mbio.00221-26 [full text; S5 as described in the main text] |
| **A5. Langenfeld and colleagues, NAR, 2025: what does QuantMeta give?** | **91 DNA standards: 86 dsDNA and 5 ssDNA**, added **after extraction**. dsDNA **981–9120 bp**; ssDNA **1000 bp**. A length-dependent entropy threshold on the mapping distribution was derived and standard concentrations checked | In the data examined, thresholds corresponded to about **500 copies/µL of DNA extract** with a reference and **1000 copies/µL** with assembly | This is not an LOD95 and not a fixed read count. It calibrates neither RNA extraction, nor reverse transcription, nor a short circular template. The regression reproduces a mapping-quality classification rather than P(detection \| concentration) | 10.1093/nar/gkaf118 [full text; no SI] |

For QuantMeta the audit's own calculation gives **2340/2730 = 85.7143 %** of standard
observations above threshold. These are pooled observations across conditions and
read subsamplings, so it is not a sensitivity at one concentration. An example virus
analysis step used contigs **≥3000 bp**, which is a limitation of that pipeline, not
a mathematical requirement of the entropy method.

Versions relevant to reproducing A3: **Infernal 1.1** (software); **Rfam 14** (data);
**GenBank NR "2024"** — no more precise release in the description as read. Models:
10.5281/zenodo.23077819. Accessed 2026-11-30.

### A6. Gauthier and colleagues, Biology, 2022

DOI 10.3390/biology11020263; PMID 35205129. Text and the original supplementary
sheet were read.

| Question | What was measured | What the authors state | Meaning for the project | Source + level |
| --- | --- | --- | --- | --- |
| How many libraries and pipelines? | **14 plants**, of which **9** from both suppliers: **23 RNA-seq + 23 sRNA-seq = 46 library preparations**. Four RNA-seq pipelines compared: Kodoja, PVDP, SPAdes, Trinity | A comparison of suppliers, technologies and analysis | These are not 46 independent plants | DOI above [full text + SI, S1–S3] |
| Scope of "three of four" | **MT003, RNA-seq, SP1**: Kodoja positive; the other three negative. For SP2 only Trinity was negative | "PVDP, SPAdes, and Trinity missed the detection of a Hop stunt viroid (HSVd) present in sample MT003." | The claim concerns a specific library, not all samples nor general pipeline sensitivity | same [full text] |
| Depth | SP1: **37,315,138 raw pairs**, **35,965,774** after quality filtering, **30,988,522** after rRNA filtering | Kodoja found "two pairs" | The supplement has a unit inconsistency: it enters 2 "mapped sequences" but computes RPM against the count of single reads | same [SI, S3 and S7] |

**Additional audit finding:** the formula in S7/H79 divides a raw count by an RPM
value. The correct RPM ratio is **1.65427 %** rather than the sheet's **123.45866 %**.
The carry-over flag uses a different and correct formula and is unchanged. No FASTQ
was reanalysed. Data version: the 2022 publication's supplement, with no issue
number; accessed 2026-11-30. Raw data accession **PRJNA752836**.

### A7. Miller and colleagues, PLOS ONE, 2013

DOI 10.1371/journal.pone.0065808. The original figure 4 was assessed; the values
below are an **approximate reading of the plot**, not exact table values.

| Question | What was measured | What the authors state | Meaning for the project | DOI + level |
| --- | --- | --- | --- | --- |
| How much do the parameters change? | In low-quality habitats for **2008–2009**, annual extinction probability is about **0.50 without modelling false positives** against about **0** with them. Colonisation: about **0.50 against 0.025** | Ignoring false positives strongly distorts the dynamics | The differences are about **0.50** and **0.475 probability points**. With a near-zero denominator a ratio is not a proper effect measure | 10.1371/journal.pone.0065808.g004 [full text + figure] |
| Is the direction always the same? | For colonisation 2008–2009 in medium and high quality habitats, the model without false positives gives values near zero and the model with them about **0.45 and 0.30** | The fit depends on habitat class and the observation data | There is no universal inflation multiplier. The quoted **three to six times** concerns occupancy, not colonisation rate | article DOI [full text] |

The study covered **281 spatial cells of 600 km² each**, repeated observations and an
additional telemetric observation class. The parameters in the figure are **annual
transition probabilities**, not continuous hazards. RNA-seq requires its own
validation of a detection model.

### A8–A11. Taxonomy, clusters, older references, transmissible cancers

| Question | What was checked or measured | What the authors state | Meaning for the project | Identifier + level |
| --- | --- | --- | --- | --- |
| **A8. Does ICTV call the threshold arbitrary?** | The **"Viroids"** chapter, ninth report, book printing **2012**, **p. 1225**. The web version is marked **2009 Taxonomy Release**. Authors: R. A. Owens, R. Flores, F. Di Serio, S.-F. Li, V. Pallás, J. W. Randles, T. Sano, G. Vidalakis | Verbatim: **"An arbitrary level of less than 90% sequence similarity"**. Distinct biological properties are additionally required | **Yes, the quotation is genuine.** It comes from a chapter of the report, not from the ICVCN code. It is not a calibration of the recognition of relatedness | ISBN 9780123846846, chapter pp. 1221–1234; official ICTV text [full text] |
| **A9. Where do 226 and 958 come from?** | Lee, Neri, Oh, Simmonds and Koonin, **ViroidDB**, data release **2021-09-07**, **9691 sequences** after deduplication. MMseqs2, at least **75 % coverage of both sequences** | Clusters are auxiliary units with no declared equivalence to taxonomic ranks | Yes, a threshold sweep has been published. It supplies neither a number of origins nor a validated species count | *ViroidDB: a database of viroids and viroid-like circular RNAs*, NAR 2022, DOI 10.1093/nar/gkab974 [full text] |
| **A10. Schuster and colleagues 1994** | Modelling of the sequence-to-structure relation in RNA | Many sequences can realise the same structure; extensive neutral networks exist | This is not an experimental measurement of a universal length above which structures cease to recur independently. I did not receive the literal sentence attributed to this work in your register | **P. Schuster, W. Fontana, P. F. Stadler, I. L. Hofacker**, *From sequences to shapes and back: a case study in RNA secondary structures*, Proc. Biol. Sci. 255:279–284, 1994. DOI 10.1098/rspb.1994.0040, PMID 7517565 [abstract] |
| **A10. Chetverin and colleagues 1997** | Fragments of RQ135, individually non-amplifying, gave amplifiable products detected as RNA colonies. Up to **150 colonies** from **2.7×10⁹ molecules of each kind of fragment**, at **0.45 nM each fragment**. Raw ratio: **150/(2.7×10⁹) ≈ 5.56×10⁻⁸ colonies per molecule of one fragment kind** | The authors describe a frequency of order **10⁻⁷** and a mechanism consistent with transesterification guided by secondary structure | There is a quantitative precedent for the emergence of amplifiability. It uses Qβ and fragments of a known architecture; it measures neither an independent origin nor a rate per hour | **A. B. Chetverin, H. V. Chetverina, A. A. Demidenko, V. I. Ugarov**, *Nonhomologous RNA Recombination in a Cell-Free System*, Cell 88:503–513, 1997. DOI 10.1016/S0092-8674(00)81890-5 [full text] |
| **A11. Cambridge: at least ten lineages?** | The **Bivalve Transmissible Neoplasia Group** page states at least **10 independent emergences** of BTN | An institutional summary of the state of research | I confirmed the source of the number but **did not reconstruct ten lineages from the complete set of primary studies**. They are not automatically ten species nor ten origins of life | Cambridge group page, accessed 2026-11-30 [secondary; search extract read] |

Full ViroidDB sweep:

| Identity threshold | 70 % | 75 % | 80 % | 85 % | 90 % | 95 % |
| --- | --- | --- | --- | --- | --- | --- |
| Clusters among 9691 sequences | 226 | 224 | 252 | 311 | 458 | 958 |

Own ratio **958/226 = 4.23894**. The non-monotonicity **226 → 224** is in the original
table and is not corrected here. The results should not be treated as one nested
hierarchy.

**Versioning:** no specific MMseqs2 version was found in the methods as read. The
archive 10.5281/zenodo.5202946, marked 2021-06-06, is not automatically the
September data release used in the table. All records accessed 2026-11-30.

---

## Block B — Q-021: the two historical numbers

**The most important requested numbers from 1973 and 2001 could not be verified. I do
not substitute numbers from other papers.**

| Question | What was read | What the authors state | Meaning for the project | DOI + level |
| --- | --- | --- | --- | --- |
| **B1. Passages, dilution per passage, total dilution** | **None of the three values was obtained.** The available abstract confirms selection from a supplied pool and the use of Mn²⁺ and ITP | The selected RNA can be multiplied with *E. coli* RNAP | The fields stay empty. The hundredfold dilutions described in the separate 1996 T7 paper must not be inserted here | Biebricher, Orgel, PNAS 70:934–938, 1973; 10.1073/pnas.70.3.934, PMID 4577140 [abstract] |
| **B2. Quantitative template bound; positive/all reactions; independent enzyme preparations** | **None verified.** The full text remained unavailable. The Max Planck institutional record did not have the paper attached | The abstract distinguishes EcorpI, from a library and core enzyme, from EcorpG, from incubation of holoenzyme with no added template; it describes autocatalytic runs | "No added template" does not mean "initial templates quantitatively excluded". The EcorpI/core against EcorpG/holo difference does not isolate the effect of the sigma subunit | Wettich, Biebricher, Biochemistry 40:3308–3315, 2001; 10.1021/bi002756g, PMID 11258950 [abstract] |
| **B3. Rate per enzyme × pool × hour** | In the available material, neither a numerator of independent births nor a sufficient exposure denominator was read | The amplification rate concerns products already present | **A lineage growth constant is not a frequency of its origination.** Dividing by amounts of enzyme and pool additionally assumes a reaction order that must be checked | both DOIs above [abstracts]; the distinction is the audit's own analysis |
| **B4. Replications of EcorpG after 2001** | **No verified replication of EcorpG specifically, and no modern sequencing of products under that name, was found.** | Jain 2020 studies a different enzyme; Galls 2025 a different endpoint | Do not count these papers as replications of the EcorpG result. Failure to find a replication does not prove unpublished attempts absent | 10.1126/science.aay0688, 10.1261/rna.080238.124 [full texts]; queries below |

For B1, when the text is obtained, the audit asks that two things be computed
separately: the total dilution as the product of the per-passage factors, and the
expected number of initially present molecules as N₀ divided by that product —
**under the assumption of no multiplication.** That calculation does not give the
probability that the lineage did not descend from an initially competent seed.

---

## Block C — Q-022: what to measure

| Question | What the literature measured | What the authors state | Meaning for your measurement | DOI + level |
| --- | --- | --- | --- | --- |
| **C1. Has the measurement been made?** | Chetverin 1997 measured the formation of amplifiable products from non-amplifying fragments. Jain 2020 studied the emergence and propagation of T7 products | Both demonstrated substantial parts of the route to productive copying | **No paper was found satisfying jointly:** a cellular polymerase, a defined initially non-competent pool, a second-round product, a control on initially competent templates, and a rate with a denominator. There are close precedents, not a closure of Q-022 | 10.1016/S0092-8674(00)81890-5, 10.1126/science.aay0688 [full texts] |
| **C2. How to demonstrate a second round?** | Jain used chemically defined RNA of one polarity and compared polarities and product ends. Ugarov and Chetverin separated initiation from elongation in Qβ using substrate conditions and ATA | The first infer re-use of the product; the second separates stages of enzyme action | What is needed is tracking the **provenance of molecules**, not only an increase of signal. UMI, ddPCR or a second polarity do not by themselves mean a second generation | 10.1126/science.aay0688 [full text, no SI]; 10.1016/j.jmb.2008.03.074 [full text] |
| **C3. Quantitative bound on residue** | dPCR counts detectable targets in a known volume given correct models of partitioning, classification and recovery. For RNA, reverse transcription efficiency is added | dMIQE requires explicit reporting of these steps and limitations | RT-ddPCR gives a bound for the **specific sequence the assay covers**, not for all unknown potential templates. A DNA standard omits RT error; an RNA standard added after extraction omits extraction recovery | 10.1093/clinchem/hvaa125, PMID 32746458 [full text] |
| **C4. Enzyme candidates** | *E. coli* RNAP: RNA-dependent extension; Pol II: activity on RNA models; cellular RDR2/RDR6: synthesis of complementary RNA | Different enzymes have different requirements of initiation, ends and structure | For continuity with EcorpG the best reference point is ***E. coli* RNAP with a holo/core comparison under identical conditions.** RDR2/RDR6 are a separate track for "can the product enter the next round"; Pol II needs a more complex context | 10.1261/rna.080238.124 [full text]; 10.1038/nature06290 [abstract]; 10.1371/journal.pone.0120100 [abstract] |
| **C5. What is a "pool of non-replicating RNA"?** | In Qβ, RNAs that initiate copying were distinguished from RNAs that sustain amplification; non-amplifying fragments of known templates were also studied | "Legitimate initiation template" and "amplifiable RNA" are not synonyms | The definition must include the enzyme, the medium composition, the time and the threshold. A finite negative test gives a bound on competence or frequency, not a proof of mathematical zero. Components and their mixture must both be tested, because a mixture may permit recombination | 10.1016/j.jmb.2008.03.074; 10.1016/S0092-8674(00)81890-5 [full texts] |
| **C6. Minimum interesting effect** | No universal literature value matching your definition of an event was found | — | The value must be derived from a decision: which r\* do you want to exclude or detect? Without it even a well-executed zero may leave the whole interesting range open | own analysis; counting statistics: PDG, 10.1103/PhysRevD.110.030001, *Statistics* chapter [full text] |
| **C7. False positives beyond contamination** | Self-templated extension by T7, RT-PCR artefacts, and products correctly copied but not amplifying | The mechanism of a signal is often other than first assumed | Distinguish: extension of the parent, a new strand, re-copying of the product, growth in the number of competent molecules, and a read-out artefact. **Recombination may be a positive result** if that is the defined object of measurement | 10.1093/nar/gky796 [abstract]; 10.1016/S0092-8674(00)81890-5, 10.1016/j.jmb.2008.03.074 [full texts] |

### C2 — what each method actually settles

Offered as a **proposed test construction** based on the cited precedents, not as a
validated protocol for EcorpG.

| Tool | What it can settle | What it does not settle by itself |
| --- | --- | --- |
| **Time labelling / pulse–chase** | Whether new synthesis occurred in a defined interval | Whether the label went into a new strand or only into an extended parent |
| **Separating first-stage products and testing them in a second** | Whether an isolated product has template activity | Whether a trace parent or another competent template was carried over; recovery and transfer need their own controls |
| **Read-out of polarity, full length and ends** | Whether the expected complementary strand and a product of a further informational passage arose | The presence of both polarities may follow from a single round; new ends may arise by tailing |
| **Initiation inhibitor** | May separate new initiations from completion of previously started products | Its selectivity is enzyme-dependent; the action of ATA in Qβ must not be transferred to *E. coli* RNAP without validation |
| **UMI** | The number of independently tagged molecules at the library preparation stage | The biological generation. A UMI added after the reaction carries no information about RNA genealogy |
| **RT-qPCR / RT-ddPCR** | The amount of a defined target | On its own: the source of DNA/RNA, the provenance of the product, continuity of the cycle, or novelty of competence |

Experimental basis: Jain 2020, 10.1126/science.aay0688 [full text; Fig. S7 not
independently assessed]; Ugarov and Chetverin 2008, 10.1016/j.jmb.2008.03.074 [full
text]; dMIQE2020, 10.1093/clinchem/hvaa125 [full text].

**Cheapest sensible order of read-outs, if the laboratory already has standard RNA
equipment:** first size and polarity separation plus a functional test of the
product; then a quantitative assay of the specific sequence; and broad sequencing
only once a product exists that requires identification. Cost depends on available
equipment; no costing was made.

### C3 — what bound is possible at all

For an ideal Poisson model with **zero detected copies**, the one-sided 95 % bound on
the expected number of detectable molecules is −ln(0.05) = 2.995732. If V_a is the
volume actually analysed and q the joint probability of recovering and detecting a
molecule of the target, then conditionally c₉₅ = 2.995732/(V_a q).

This is a **model derivation**, not a declared achievable sensitivity of any
instrument. The volume of the whole prepared sample must not be substituted if only
part of it entered accepted partitions. With uncertain q, calibration uncertainty
must be included; a simple ratio does not automatically give 95 % joint coverage.
Basis: dMIQE2020, 10.1093/clinchem/hvaa125; PDG2024, 10.1103/PhysRevD.110.030001
[full texts].

**Chief limitation:** an RT-ddPCR panel can bound known contaminants. It cannot
exclude an arbitrary unknown sequence capable of propagation. A measurement of the
**functional background of the whole process** is also needed, and its own
sensitivity requires calibration.

---

## Block D — Q-023: the signature of the products

| Question / object | What was checked or measured | What the authors state | Meaning for the project | Identifier + level |
| --- | --- | --- | --- | --- |
| **D1. L1, RQ135** | **X54509.1: 135 nt**; **S58591.1: the same record, 135 nt**; **X54283.1: RQ135-1, 134 nt** | Homologies to fragments of 23S rRNA and a lambda region | The product has a public sequence. An accession does not by itself confirm experimental non-competence of the precursor | accessions above [full text of the data records]; DOI 10.1016/0022-2836(91)80067-5 [abstract] |
| **D1. L2, the tRNA-derived product** | **No accession for the product verified. X02682.1 is the 76-nt tRNA-Val-1(CAC) of *E. coli*, not the evolved product** | Moody and colleagues derive the provenance of the cloned product from a tRNA | The field "L2 product sequence" stays empty. Using X02682.1 as the product would be an error | 10.1021/bi00250a038, PMID 7524666 [abstract]; X02682.1 [full data record] |
| **D1. L3, Jain 2020** | Public data: **PRJNA563092**. Code: 10.5281/zenodo.3461225, version **v1.0**. The article points to sequences in tables S1/S5, not read here | Many products and families were studied | L3 is not a single sequence. A specific product, reaction and seed must be named | 10.1126/science.aay0688 [full text; SI tables not read] |
| **D2. Shared features** | L1: own count **84 G/C in 135 nt = 62.2222 % GC**. For L2 no product sequence. In L3, inverted repeats and 3′-end requirements are described | T7 selects for particular structural features | **There is at present no complete comparison matrix for the three products.** End chemistry cannot be inferred from a plain sequence record | X54509.1 [full record; own calculation]; 10.1126/science.aay0688 [full text] |
| **D3. Does the Ecorp description fit all?** | At an explicitly adopted threshold of ≥3 nt, RQ135 has **5 stretches of AAA** and **0 stretches of UUU or longer** in the deposited polarity. The L2 product is missing | Ecorp was described by permuted motifs and A/U stretches; the established propagation of T7 products has a different description of initiation | **A shared signature is not confirmed.** The absence of UUU in one polarity does not refute it alone: the complement exchanges A for U, and "short cluster" has no agreed definition yet | X54509.1 [full record; own calculation]; 10.1021/bi002756g [abstract]; 10.1126/science.aay0688 [full text] |

Records accessed 2026-11-30. **X54509.1/X02682.1** are sequence versions; **v1.0** is a
code version, not a release of all SRA data.

| Question | What was measured / found | What the authors state | Meaning for the project | DOI + level |
| --- | --- | --- | --- | --- |
| **D4. The exact Ecorp motif in viroids, satellites, obelisks** | **No published test of the whole indicated combination of features was found.** | I have no adequate source statement confirming this shared signature | This is not proof of the motif's absence in nature. A/U alone, a hairpin, or a rod-like structure do not fill the gap | starting point 10.1021/bi002756g [abstract]; exact queries below |
| **D5. Null model** | Work on T7 and Qβ shows specific enzymatic and structural requirements | Copying ability is system-dependent | A proposed null model must preserve length, composition, dinucleotides, ends, provenance of the material and the selection conditions. Random strings with equal base frequencies would be too easy a control | 10.1126/science.aay0688, 10.1016/j.jmb.2008.03.074, 10.1261/rna.073106.119 [full texts]; model construction is the audit's proposal |
| **D6. Do predictions of competence exist?** | Mizuuchi, Usui and Ichihashi analysed **9 related RNAs** using SHAPE, replication measurements and dsRNA fraction. Fewer unpaired G/C co-occurred with improved performance | The authors describe this as one requirement among many | Rules exist for specific systems. **No validated universal classifier for an arbitrary RNA and an arbitrary polymerase was found.** The RNAs of the studied lineage already had a competent backbone | *Structural transition of replicable RNAs during in vitro evolution with Qβ replicase*, RNA 26:83–90, 2020, DOI 10.1261/rna.073106.119, PMID 31690585 [full text] |

For D5 it is especially important to separate training and test data **between
independent reactions or enzymatic systems**, not between nearly identical variants
of one selected family. This is a proposed way of avoiding apparent predictive
power, not a result of analysis performed here.

---

## Block E — Q-026: exposure

| Question | What was measured / found | What the authors state | Meaning for the project | Source + level |
| --- | --- | --- | --- | --- |
| **E1. Did any RNA survey report an effective exposure for births?** | **None found.** No survey of obelisks or viroid-like elements was found that converted an absence of recognised births into calibrated litre-years of a suitable environment. The papers found concern occurrence, diversity and abundance | For example, a survey of oceanic obelisks describes biogeography and abundance | The number of libraries and the volume of filtered water do not by themselves supply the time in which births could have produced the observed signal | 10.1093/ismejo/wraf033 [abstract]; search limited to the queries below |
| **E2. How does physics do it?** | Counts are tied to exposure, a signal-dependent efficiency, live measurement time and a background model. LZ reports **4.2 ± 0.1 tonne-years** of exposure from **280 days** of live measurement, with a further detector response model | Limits apply to a stated signal model | Exposure is not an arbitrary product of available quantities. Its meaning follows from the "event → detection" model | PDG2024, 10.1103/PhysRevD.110.030001 [full text]; LZ, 10.1103/4dyc-z8zf, arXiv:2410.17036v3, 2025 [full text] |
| **E3. Can E be reconstructed retrospectively?** | QuantMeta calibrates part of the quantitative chain after extraction. It does not calibrate the history of birth and survival of a lineage | The authors limit quantitative conclusions to the analysed process | Exposure to a **detectable object of a defined class** can be reconstructed if metadata and calibration exist. For a birth rate, the persistence time of detectable descendants and the separation of origination from influx are additionally needed | 10.1093/nar/gkaf118 [full text]; the further conclusion is own analysis |
| **E4. Has anyone given a contemporary terrestrial rate bound?** | **No empirical bound in units of events per litre-year of a contemporary environment, based on a calibrated E, was found.** Chen and Kipping analysed the significance of a hypothetical laboratory bound for inference about abiogenesis | In their model a laboratory constraint is a kind of information considered, not a presented measurement of the contemporary Earth | The idea is not entirely new. I still found no corresponding ready measurement that could be entered in the register | *On the Rate of Abiogenesis from a Bayesian Informatics Perspective*, 2018, DOI 10.1089/ast.2018.1836; arXiv:1806.08033v1 [full text of the author version] |

### The definition of E the audit proposes to adopt

Let q_j(t) be the probability that an event in reaction j at time t yields a
confirmed endpoint before the end of observation. For a constant rate r in a clearly
defined class of conditions,

> E_eff = Σ_j ∫₀^{T_j} V_j(t) q_j(t) dt,  μ_det = r E_eff,

and with a Poisson model, zero events and a properly accounted background,
r₉₅ = 2.995732 / E_eff.

This is the audit's **own application of a counting model**, consistent with the
description of Poisson statistics in PDG2024, DOI 10.1103/PhysRevD.110.030001 [full
text].

q must contain more than analytical sensitivity:

- survival of the new product;
- reaching a second productive round;
- the delay until detectability;
- recovery and read-out efficiency;
- correct attribution of the signal to the defined event.

**An event near the end of the observation usually has a smaller chance of reaching
the endpoint.** So V × T × one constant "sensitivity" requires justification.

If r(t) varies in time, a zero result bounds the corresponding **weighted integral**,
not each value of r(t) separately. Neither will it answer on its own whether life
"ever stopped arising". If q = 0 for some class of possible systems, the experiment
gives no finite bound for that class.

### An example showing the scale — the audit's own calculation

Assume, purely illustratively: **100 reactions**; **10 µL** each; **24 h** of live
measurement; a mean, already calibrated q = 0.5. Then

> E = 100 × 10⁻⁵ L × 24 h × 0.5 = 0.012 L·h,
> r₉₅ = 249.64 events/(L·h) ≈ 2.187 × 10⁶ events/(L·year)

with a year conventionally 365 days. Such a zero result would be quantitatively
correct but might constrain the interesting rate weakly. Its value is decided by a
previously specified r\*, not by the use of the word "zero".

---

## Block F — unrecognised events in enzymology

In the strict category **"RNA with no deliberately added template, described as
contamination or an unwanted product"** the audit found **three direct papers**:
Hill–Blumenthal 1983, Chetverin and colleagues 1991, Baugh and colleagues 2001. That
is the count of items in the set examined, not the complete literature nor three
independent mechanisms.

| Question / case | What was measured | What the authors state | Meaning for the project | DOI + level |
| --- | --- | --- | --- | --- |
| **F2/F4. Hill and Blumenthal, 1983** | After purification of Qβ without S1, the detectable signal without added template disappeared. Adding a thermostable but alkali-labile component restored similar kinetics | The result suggests multiplication of previously undetected RNA | The case shows that similar kinetics do not prove the same genesis. Purification also changed the composition of the complex | 10.1038/301350a0, PMID 6185850 [abstract] |
| **F4. Biebricher, Eigen and Luce, 1986** | They describe synthesis without added template under altered conditions | They dispute a general exclusion of such synthesis | The Qβ history was not honestly closed by a single universal verdict of "it was all contamination" | 10.1038/321089a0, PMID 2422560 [abstract] |
| **F2/F4. Chetverin and colleagues, 1991** | Detection of single amplifying RNAs by the colony method and investigation of the source of an apparently spontaneous signal | The immediate source of template may be laboratory air | The background of the whole preparation and read-out process must be measured, not only the enzyme preparation | 10.1016/0022-2836(91)90729-P, PMID 1719219 [abstract] |
| **F1/F2. Baugh and colleagues, 2001** | High molecular weight T7 products with no target template; the mixture nonetheless contained an oligo(dT)-T7 primer. Synthesis without primer is described separately | The authors treat the products as an amplification problem; geometric amplification of rRNA is mentioned as "data not shown" | There is a real lead, but no published demonstration of a second generation for this unusual product. A control without the target template may still contain nucleic acids | 10.1093/nar/29.5.e29, PMID 11222780 [full text] |
| **F1/F3. Gholamalipour and colleagues, 2018** | Product analysis showed 3′ additions matching the sequence of existing RNA | Many additions regarded as non-templated are self-templated extension of RNA | A practical artefact may be a real enzymatic activity. It still does not mean multiplication of independent daughter strands | 10.1093/nar/gky796, PMID 30219859 [abstract] |
| **F1/F3. Nagpal and colleagues, TENT4B, 2026** | Polymer synthesis with no added primer or template; controls with a catalytic mutant, an inhibitor and labelling of the initiating nucleotide. RNA was also examined after digestion of **100 pmol of protein**, against a control of **1 pmol oligo(A)15** | TENT4B can initiate polymerisation with no added template or primer | No test of the product's use as a productive template. A single positive control establishes neither an LOD95 for residual RNA nor a bound on copies per enzyme | 10.1093/nar/gkag864, PMID 42703972 [full text; no SI] |
| **F1. Older homopolymer literature** | Krakow, Daley and Karstadt followed the change of state of the *Azotobacter vinelandii* polymerase during synthesis of r[I-C] with no added primer; enzyme–polymer complexes appeared after a lag | Synthesis is accompanied by a change in the composition/state of the enzyme complex | A substantial branch of enzymology predating the project's main records. The abstract alone proves neither a productive second generation nor a rate of new competences | 10.1073/pnas.62.2.432, PMID 5256222, 1969 [abstract] |

**Answer to F3:** no grounds were found for raising any of these cases automatically
to a demonstration of independent origin. There are grounds for ceasing to describe
some of them solely as "technical error" and treating them as genuine reactions
requiring a separate test of inheritance.

### F5. Recognised RNA-dependent activity under other names

| Paper | What was measured | Authors' conclusion | Significance | DOI + level |
| --- | --- | --- | --- | --- |
| **Altmann, Solow-Cordero, Chamberlin, 1994** | Cleavage and extension of RNA in an *E. coli* RNAP–RNA complex without DNA | The polymerase has activities on RNA beyond ordinary transcription | Search also under *RNA cleavage*, *chain elongation*, *binary enzyme–RNA complex* | 10.1073/pnas.91.9.3784, PMID 7513426 [abstract] |
| **Lehmann, Brueckner, Cramer, 2007** | Structures of complexes and RNA extension by pure Pol II | RNA-dependent activity occurs in the centre used for transcription; it is less processive than the DNA-dependent one | A direct precedent for a cellular RdRP, but not a measurement of a new self-sustaining cycle | 10.1038/nature06290, PMID 18004386 [abstract] |
| **Wagner and colleagues, 2013** | Extension of B2 RNA by Pol II by **18 nt** and the change in its stability | Extension promotes destabilisation | The same class of chemistry may accelerate the loss of a molecule. Copying and maintenance of a lineage require separate measurements | 10.1038/emboj.2013.18, PMID 23395899 [abstract] |

**Additional mechanistic answer:** in the 1996 T7 paper the authors already identified
release of the complex after copying as the limitation of the cycle. From a kinetic
fit at **1 µM enzyme** they derived about **80 s** for binding and synthesis and
**600 s** for release. This is a **conclusion from a kinetic model**, not a direct
measurement of the separation of two strands. DOI
10.1002/j.1460-2075.1996.tb00712.x [full text].

---

## Block G — questions that change the project

| Question | What is known / was considered | Position of the sources | Meaning for the project | Source + level |
| --- | --- | --- | --- | --- |
| **G1. The most probably false, insufficiently questioned assumption** | A positive second-round result may be repair, activation or modification of material derived from existing biology | Work on recombination and repair documents such routes | The riskiest move is identifying **"new competence in this system" with "an independent origin of life"**. You need an explicit criterion of independence and a separate label for the measured transition | 10.1016/S0092-8674(00)81890-5 [full text]; 10.1261/rna.2328806 [full text] |
| **G2. Is counting origins ill-posed?** | Griesemer analyses reproduction through material overlap, development and the acquisition of the capacity to reproduce | He proposes the notion of a *reproducer* and a theory of transitions between levels of organisation | The philosophical literature answers part of the intuition. **Relationality does not make counting impossible by definition.** It requires specifying the unit, the environment, the boundary of an event and the genealogy. I found in this work no thesis equivalent to a prohibition on counting origins, and no literal settlement by the analogy with fire | J. Griesemer, *The Units of Evolutionary Transition*, Selection 1:67–80, 2000; 10.1556/select.1.2000.1-3.7 [full text, especially the passage on the acquisition of reproductive competence] |
| **G3. The cheapest observation that changes direction** | One can test whether a candidate yields real productivity of the product or only extension of the parent, and measure the process background in parallel | The literature shows these are different results | The greatest value lies in a small decisive test of **"extension or productive product?"**. A positive opens the rate measurement; a negative directs effort to release, ends and re-use of the product | 10.1016/j.jmb.2008.03.074 [full text]; own recommendation |
| **G4. What would a critic do?** | Check whether rare initial seeds and amplification delays suffice to explain the positive reactions | Work on contamination shows this alternative model is real | The priority is calibration of the background, the time to detection, and the event. Moreover, a hypothesis that "the rate is arbitrarily small but positive" is not refuted by a finite number of zeros. A testable r\* for stated conditions must be specified | 10.1016/0022-2836(91)90729-P [abstract]; PDG2024 statistics [full text]; own analysis |
| **G5. A counterpart of acquired and lost competence** | There are notions of reproductive competence acquired developmentally, and the enzymological distinction between legitimate initiation and the ability to amplify | Griesemer analyses the acquisition of capacity; Ugarov and Chetverin separate classes of template activity | Useful terms: **reproductive capacity**, **developmental acquisition of reproductive capacity**, **legitimate versus replicable template**. Record the state in the register together with the conditions and the test | 10.1556/select.1.2000.1-3.7; 10.1016/j.jmb.2008.03.074 [full texts] |
| **G6. One lineage losing and regaining the ability** | In HDV, insertions strongly reduced replication; after RNA transfer, products were obtained with the insertions removed and replication restored. In PSTVd a non-infectious mutant and the regaining of infectivity after a further deletion are described | Structural repair and selection can restore function | **Yes, there are precedents of loss and restoration of a phenotype in a known genealogy.** For HDV a strong reduction must not be equated with a demonstrated zero; PSTVd infectivity involves more than copying alone. These are not examples of independent genesis | Gudima, Chang, Taylor, 2006, 10.1261/rna.2328806 [full text]; Wassenegger, Heimes, Sänger, 1994, 10.1002/j.1460-2075.1994.tb06964.x [abstract] |
| **G7. What is missing from the briefing?** | No full criteria of unit and independence, no minimum interesting rate, no available experimental scale, no exact A10 records | — | The information listed below is needed. It does not block the present audit, but it changes the design of the measurement | no input data; not a literature result |

### The information that would most improve the next stage

1. **What exactly is one event?** The first product capable of a second round, the
   first lineage persisting for a defined time, or the first transition to growth in
   the number of competent molecules?
2. **What does independence mean?** A new sequence, a new function, a new genealogy,
   or the absence of descent from a previously competent RNA?
3. **Is recombination of supplied RNAs an admissible mechanism?** For a measurement
   of the acquisition of competence it may be the central result.
4. **Which r\* changes a decision of the project?** Without it the needed exposure
   cannot be planned.
5. **What scale and equipment are available?** Number of independent reactions,
   volume, enzyme activity time, the possibility of determining polarity, and access
   to a quantitative read-out.
6. **Which exact sentences are recorded against Schuster 1994, Chetverin 1997 and
   L1/L2?** That would allow auditing the real records rather than reconstructed
   intentions.

---

## What could not be checked

The exact queries used for the most important gaps. **"Not found" means the result of
this search, not proof that no publication exists.**

| Gap | Result and exact queries |
| --- | --- |
| **B1: passages and dilutions, 1973** | **No verified values found.** Searched: `"An RNA that Multiplies Indefinitely" "dilution"`; `"Biebricher" "Orgel" "1973" "transfers"`; `"Biebricher" "Orgel" "1973" "serial transfer"`; `"pnas" "70" "934" "diluted"`; `"An RNA that Multiplies Indefinitely" "pnas00066"`. PMC/PDF, PNAS and Europe PMC did not supply a readable full text |
| **B2: EcorpG controls, 2001** | **No quantitative background, positive/all reactions or independent preparations verified.** Searched: `"RNA species that replicate" "bi002756g" pdf`; `"RNA species that replicate with DNA-dependent RNA polymerase" filetype:pdf`; `"bi002756g.pdf"`; `"item_600128"`. The institutional record hdl:11858/00-001M-0000-0027-E7BA-E was also checked |
| **B4: later reproduction of EcorpG** | **Not found.** Searched: `"EcorpG"`; `"EcorpG" replication reproduced`; `"EcorpG" sequencing`; `"EcorpG" "replication" "2002" OR "2003" OR "2024" OR "2025" OR "2026"`; `"RNA species that replicate with DNA-dependent RNA polymerase" replication 2025 2024` |
| **L1/L2: full level 4 evidence; the L2 product** | **Not verified.** Searched: `"Munishkin" "Efficient templates" pdf`; `"Efficient templates for Q" "1991" "pdf"`; `"Evolution of host cell RNA" filetype:pdf`; `"Evolution of host cell RNA" "tRNA" sequence`; `"Evolution of host cell RNA into efficient template RNA" full text pdf`; `"10.1021/bi00250a038"` |
| **L3: independent audit of tables S1/S5 and Fig. S7** | **Not performed**, because the correct SI files were not obtained. Searched: `"10.1126/science.aay0688" supplementary sequence`; `"aay0688" "supplement" pdf`; `"aay0688" "aay0688_tables"`; `"JainEtAl_T7rnaReplication" "Supplementary"` |
| **C1: the full combination of Q-022 conditions** | **No paper satisfying all criteria found.** Searched among others: `"replication competence" RNA cellular polymerase rate`; `"RNA polymerase" "template-free" "frequency" "Escherichia"`; `"RNA" "non-replicating" "second round" polymerase`, plus the enzymological queries below |
| **C3: a universal quantitative bound on unknown templates in an enzyme** | **No method giving such a general bound was found.** Searched: `"RNA polymerase" "residual RNA" "digital PCR"`; `"template-free" "RNA polymerase" "residual"`; `"The Digital MIQE Guidelines Update" 2020 DOI limit detection RNA` |
| **D4: the exact Ecorp signature in natural RNAs** | **No adequate test found.** Searched: `"oligo(A)" "oligo(U)" "viroid" "Wettich"`; `"EcorpG" "obelisk" OR "viroid" OR "satellite"`; `"permutations" "oligo(A)" "RNA"`; `"oligo(A)" "oligo(U)" "obelisk" OR "viroid" OR "satellite"` |
| **D6: a universal competence classifier** | **Not found.** Searched: `RNA replication template activity prediction sequence structure classifier Qbeta`; `Q beta replicase template recognition machine learning RNA sequence prediction`. Rules for specific systems were found |
| **E1/E4: calibrated litre-years and a contemporary origination bound** | **Not found.** Searched: `"RNA" "effective exposure" "abiogenesis"`; `"origin of life" "liter" "year" rate`; `"origin of life" "rate" "litre" limit`; `"abiogenesis" "upper bound" "rate" "Earth"`; `"abiogenesis" "upper limit" "experiment"`; `"Obelisks" "exposure" "litre"`; `"metatranscriptomic" "origin" "volume" "time" "exposure"` |
| **A9: the exact MMseqs2 version** | **Not found in the methods as read or the archive checked.** Searched: `"ViroidDB" "MMseqs2" "version"` |
| **A11: ten lineages reconstructed from primary studies** | **The full set was not reconstructed.** Searched: `site:cam.ac.uk bivalves transmissible cancer "ten"`; `"transmissible" "cancers" "at least ten"`; `"bivalve" "ten independent" cancer`; `"bivalve" "ten" "independent lineages" cancer primary`; `"Bivalve Transmissible Neoplasia Group" "10"` |
| **A10: agreement with your literal records** | Cannot be assessed without the content of those records. The best-matching publications and the scope of their results were verified |

The exact Block F queries were:

- `RNA polymerase "unexpected product" "self-priming"`
- `RNA polymerase "template-independent synthesis" "contamination"`
- `RNA polymerase "spurious transcription" RNA template`
- `RNA polymerase "artefactual amplification"`
- `"RNA-dependent activity" "polymerase" "contamination"`
- `"self-priming" "T7 RNA polymerase" RNA-Seq 2018`
- `"primer-independent" "RNA polymerase" RNA template artefact`
- `"end-to-end ligation" "RNA" polymerase`

The last query gave no verified additional case of full propagation. Results
concerning ligation alone were not counted as an answer to the question about
inheritance.

---

## Recommended order of work

| Order | Task | Why now |
| --- | --- | --- |
| **1** | **Correct the evidentiary statuses in the register.** L1/L2: level 4 qualification to be verified; A1: co-occurrence of DNA and extension, without direct refutation of the T7 test; A5: no RNA LOD95; A11: a secondary number | Prevents designing further experiments on claims stronger than the sources permit |
| **2** | **Define the Q-022 event and the minimum r\*.** Separate a productive second round, a sustained lineage, and independence of origin | Only then is it known which result is to be positive and which exposure has value |
| **3** | **Construct and validate the distinction between extension and a productive product.** | The earliest point at which the whole project can change direction without costly broad sequencing |
| **4** | **Calibrate recovery, background and detection delay.** Include the whole process and known competent templates added in controlled amounts | Without it, positive reactions may be seeds and negative ones an underpowered assay |
| **5** | **Perform the holo/core comparison in an identical mixture.** | The present comparison of EcorpG with EcorpI confounds the effect of the enzyme with that of the pool and substrates |
| **6** | **Only then measure the event frequency in independent closed reactions.** Report the number of reactions, volumes, times, enzyme batches, q(t), and positive and negative results | Supplies a real denominator and makes a zero interpretable |
| **7** | **In parallel, obtain the full texts of 1973, 1991, 1994 and 2001 and the missing SI of Jain 2020.** | Still a credibility debt; but the whole calibration of the new test need not wait on it |
| **8** | **Develop the sequence signature only after products are identified and function validated.** | At present the L2 product is missing and the choice of L3 products is ambiguous. Building a classifier earlier risks learning features of the enzyme, the selection or the read-out |

**Its closing sentence:** the strongest possible next step is a calibrated test which,
in a defined system with a cellular polymerase, distinguishes extension of the parent
from productive use of a new RNA in a second round and quantitatively bounds initial
competent seeds — because only such a test allows both a single positive result and a
series of zeros to be interpreted as information about the rate of acquisition of
competence.
