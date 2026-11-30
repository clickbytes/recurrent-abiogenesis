# FM-007 source and archive audit

Audit date: 2026-11-30. This is a targeted search for linked identity, active-material age and function, not an exhaustive systematic review. The [machine-readable search/provenance record](analysis/fm007/search-and-provenance.json) preserves the query strings and access notes from all four tracks. Reviews were discovery aids only. Numerical reanalysis was restricted to Chung Fig. 2.

`I` below means identity at the stated organisational scale; `M` means old/new function-bearing material; `F` means the same functional observable through the relevant interval. `Partial` describes the information available, not a probability of life. Distinct experiments are not joined by inference.

## Natural gels and biological comparisons

### N01 Reichhardt 2025

*Non-disruptive matrix turnover is a conserved feature of biofilm aggregate growth in paradigm pathogenic species*. [DOI 10.1128/mbio.03935-24](https://doi.org/10.1128/mbio.03935-24); [primary full text](https://pmc.ncbi.nlm.nih.gov/articles/PMC11898600/).

**Read:** full text, figures and methods; supplement listing, not a full SI audit. **Unit:** bacterial aggregate. **I:** tracked in Fig. 1B. **M:** partial. **F:** maintenance and functional fragments tested separately.

Lectins stain Psl at 72 and 96 h, with observation through 120 h. Old fluorescence loss admits lectin detachment, Psl loss or photobleaching. Separate experiments retain aggregate maintenance without new Psl/CdrA production and support functionality of processed CdrA. Fig. 1B follows one aggregate; Fig. 1D uses six images. Fig. 2 has one biological replicate and an unresolved 27 + 4 + 12 versus final 45 h discrepancy. No raw image archive was identified; SI is `mbio.03935-24-s0001.pdf`.

**Project inference:** a valuable control for residual material and stain ambiguity, with known cellular provenance. Neither disappearance of a color nor a separate functional fragment assay closes the linked molecular-history test.

### N02 Al-Wahaibi 2023

*Isolation and Staining Reveal the Presence of Extracellular DNA in Marine Gel Particles*. [DOI 10.3390/gels9030251](https://doi.org/10.3390/gels9030251); [full text](https://www.mdpi.com/2310-2861/9/3/251); [SI](https://www.mdpi.com/article/10.3390/gels9030251/s1).

**Read:** full text and all three SI pages; pages 1–2 inspected visually. **I:** individual images, no linked renewal trajectory. **M:** composition, not age. **F:** perturbation, not function after replacement.

Stains locate eDNA, cells and glycoproteins in natural marine particles. SI narrows the main-text nuclease generalisation: natural particles did **not** change during 18 h with MNase; salt inactivation is the authors' explanation. S1 shows 0–24/120 h snapshots, S2 0/48 h particle-area distributions, S3 DNA-addition distributions at 0/120/240 h. These are not repeated functional assays of one gel. The downloaded ZIP contains a three-page PDF, no raw trajectories; data availability is declared not applicable.

**Project inference:** include eDNA among candidate structural constituents, without treating its presence as novel heredity. The supplement prevents coding every nuclease condition as positive disruption.

### N03 Bellinger 2009

*Significance of diatom-derived polymers in carbon flow dynamics within estuarine biofilms determined through isotopic enrichment*. [DOI 10.3354/ame01287](https://doi.org/10.3354/ame01287); [primary PDF](https://www.int-res.com/articles/ame2009/55/a055p169.pdf).

**Read:** abstract, sampling/fractionation/isotope methods and relevant results, especially pp. 171–174. Independent cores were sampled destructively at 4/12/24/48 h. Isotopes track extracted carbon pools and cellular markers; the experiment does not pair single-gel cohesion before and after renewal. No separate raw archive was found in the inspected material.

**I:** absent for a longitudinal gel. **M:** pool-level synthesis/transfer. **F:** missing paired gel function. **Use:** isotope-method comparison. Changing the unit from a pool to an object would manufacture the missing link.

### N04 Vidal-Melgosa 2021

*Diatom fucan polysaccharide precipitates carbon during algal blooms*. [DOI 10.1038/s41467-021-21009-6](https://doi.org/10.1038/s41467-021-21009-6).

**Read:** relevant primary results, methods/data availability and PANGAEA record schemas; numerical tables not reanalysed. Specific fucose-containing sulfated polysaccharides provide a carrier lead, without age labels or a single-gel function trajectory.

- [PANGAEA.924287](https://doi.pangaea.de/10.1594/PANGAEA.924287): microarray profiles across 21 dates, four material/size pools and extraction classes. HMWDOM and POM signals were independently scaled to maximum 100; values below 5 arbitrary units were censored. Do not compare their amplitudes as absolute concentrations.
- [PANGAEA.924264](https://doi.pangaea.de/10.1594/PANGAEA.924264): relative monosaccharides, 19 samples including two technical replicates. Destructive hydrolysis loses polymer organisation.
- ENA `PRJEB28156`; PRIDE `PXD019294`: cellular degradation potential, not gel autonomy.

**I/M/F:** not jointly supplied. **Use:** select a concrete polymer and environment. [BCO-DMO 985786](https://www.bco-dmo.org/dataset/985786), DOI `10.26008/1912/bco-dmo.985786.1`, is a separate 2019 Western North Atlantic resource, not the original 2016 dataset; the inspected record displays not validated.

### N05 Sichert 2026

*Synergistic degradation of fucoidans in the ocean*. [DOI 10.1038/s41586-026-10980-z](https://doi.org/10.1038/s41586-026-10980-z), published 26 August 2026.

**Read:** primary results, selected methods/data availability and Zenodo metadata; no raw rerun. Complementary bacterial degraders, including 127 community combinations, achieve reported degradation up to 97.1%. Brown-algal fucoidan is not interchangeable with every diatom FCSP. This measures substrate degradation, not renewal of a tracked gel.

Archives: [LC–MS 10.6069/r2z3-7b10](https://doi.org/10.6069/r2z3-7b10), [analysis code](https://github.com/EnvSysMicroLAB/Sichert2025_Fucoidan), [Zenodo.19591477](https://doi.org/10.5281/zenodo.19591477). Genome annotations, utilization loci and community profiles do not directly measure the function of a gel. **Use:** environmental controls; persistence can depend on absent or present consumers.

## Synthetic gels and active compartments

### S01 Rovers 2024

*Using a Supramolecular Monomer Formulation Approach to Engineer Modular, Dynamic Microgels, and Composite Macrogels*. [DOI 10.1002/adma.202405868](https://doi.org/10.1002/adma.202405868); [full text](https://pmc.ncbi.nlm.nih.gov/articles/PMC11636168/); [SI DOCX](https://pmc-oa-opendata.s3.amazonaws.com/PMC11636168.1/ADMA-36-2405868-s002.docx).

**Read:** full text/methods, §2.5 and SI S6. **I:** gel images, no documented day-2/day-7 ID pairing. **M:** UPy-Cy3/Cy5, not direct cRGD age. **F:** cell selectivity in a separate readout.

S6 reports maximum normalized fluorescence fractions 0.10→0.14 and 0.19→0.31. These are not fractions of replaced cRGD or polymer. The main text proposes ligand exchange by analogy to dye exchange. Fig. 5B's n=5 does not define replication for S6. Source data are available on request; the public SI supplies no matched ligand-age trajectories. Raw-image recovery could resolve tracking but cannot create an unmeasured ligand label. **Use:** closest screened microgel platform for a carrier-specific extension.

### S02 Nakashima 2021

*Active coacervate droplets are protocells that grow and resist Ostwald ripening*. [DOI 10.1038/s41467-021-24111-x](https://doi.org/10.1038/s41467-021-24111-x); [SI](https://static-content.springer.com/esm/art%3A10.1038%2Fs41467-021-24111-x/MediaObjects/41467_2021_24111_MOESM1_ESM.pdf).

**Read:** full text, SI and rendered S4 (page 4). PyK supplies ATP for ATP–K72 droplet growth. **I:** individual growth trajectories distinguish fusion. **M:** no age balance for PyK. **F:** growth under feeding.

FRAP S4 bleaches a stripe inside a **passive** droplet (3 mM ATP, 20 µM K72). Recovery can arise inside that same droplet; it is not evidence of whole-carrier replacement. SI lists average detected counts 78/84/40 for movies 9/10/11, not independent preparations. Public source movies/data/code are advertised; the data ZIP transfer was interrupted and its contents were **not** audited. **Use:** tracking reference and FRAP geometry control. Correct author attribution is Nakashima, not Donau.

### S03 Fernandez-Castano Romera 2018

*Strain-Stiffening in Dynamic Supramolecular Fiber Networks*. [DOI 10.1021/jacs.8b09289](https://doi.org/10.1021/jacs.8b09289); [full text](https://pmc.ncbi.nlm.nih.gov/articles/PMC6302312/).

**Read:** full text, figures 5–9 and methods; SI not audited. Reactive BA-AC monomers redistribute between fibres over 0/1/4/7 days **before** covalent crosslinking and modulus measurement. Separate experiments measure the same gel's mechanical recovery after shear. HDX labels exchangeable NH protons, not molecular-backbone age; HDX has three independent experiments, while self-recovery replication was not established from its caption.

**I/F:** same gel in the recovery experiment. **M:** not linked to that recovery. **Use:** carrier–function relation and a warning against joining pre-gel exchange to post-gel recovery as one trajectory.

### S04 Srivastava 2025

*Adaptive catalytic compartments emerge from synergistic integration of DNA nanostructures and transient coacervates*. [DOI 10.1039/D5NH00519A](https://doi.org/10.1039/D5NH00519A); [publisher full text](https://pubs.rsc.org/en/content/articlehtml/2025/nh/d5nh00519a).

**Read:** indexed full text, Fig. 3–5 methods and indexed SI fragments; direct SI retrieval returned 404. PHMB–ATP droplets concentrate GQ-DNA/hemin for ABTS oxidation. ATP removal and resupply cycle the compartment and activity; reported second/fourth activity levels are about 92%/66%. No removal/age balance for the initial DNA/hemin was shown. Three technical replicates in Fig. 4 must not be assigned to Fig. 5f without support. Data availability points to paper/SI.

**I:** population cycles, not one droplet. **M:** renewed coacervating ATP; no age balance for GQ-DNA/hemin. **F:** ensemble reaction. **Use:** function restored by renewed surroundings; not necessarily renewed catalyst. ATP here is also a compartment-forming constituent, not merely a generic fuel.

## Inorganic methodological controls

### C01 Chung 2020

*Dynamic stability of active sites in hydr(oxy)oxides for the oxygen evolution reaction*. [DOI 10.1038/s41560-020-0576-y](https://doi.org/10.1038/s41560-020-0576-y); [accepted full text](https://www.osti.gov/servlets/purl/1632277).

**Read:** full accepted text, publisher SI, source Fig. 2 XLSX and official figure. **I:** electrode preparation, not one nanocluster; destructive terminal assay. **M:** external 57Fe against predominantly initial 56Fe. **F:** oxygen-evolution current. The public workbook lacks specimen IDs joining composition and activity. [Reanalysis and source file](analysis/fm007/README.md).

At 1.7 V versus RHE, preparations operated with/without 0.1 ppm Fe. Terminal isotope ICP-MS dissolved the electrode in 0.1 M nitric acid. Methods specify nominal 56Fe/57Fe inputs 92/2 and 3/95.5; the workbook does not reconstruct all corrections/normalisation. Fig. 3 separately relates activity to Fe coverage. Authors interpret the evidence as dynamic active-site exchange. Our stricter residual-carrier inference remains conditional; this does not negate their ensemble mechanism.

[Correction DOI 10.1038/s41560-020-0638-1](https://doi.org/10.1038/s41560-020-0638-1) changes activity-stability factors in Figs. 1/4 and their source files, not Fig. 2. It is separate from the workbook-dispersion observation in our analysis.

### C02 Wang 2023

[DOI 10.1021/jacs.3c03481](https://doi.org/10.1021/jacs.3c03481).

**Read:** indexed primary main text, Fig. 6 and methods; SI/instrument data not audited. Low-loading carbon-paper electrodes used 1 ppm 57Fe and 5 mA, then destructive ICP-MS at 10/20/30 min. Reported 57Fe/56Fe changes from 0.023 to 0.080/0.112/0.103. A no-current soaking condition tests passive uptake. The advertised 130 h stability assay used different loading and is not the same isotope trajectory. **Use:** independent protocol and uptake control, not a complete-carrier replacement fraction.

### C03 Mohammadi 2020

[DOI 10.1021/acscatal.0c01944](https://doi.org/10.1021/acscatal.0c01944). **Read:** publisher abstract and SI listing only. Reported cobalt-inventory stabilization can coexist with functional deterioration. No age-resolved cobalt history was established in this screen. **Use:** total material retention is insufficient for retained function. No numerical claim is imported from unread methods.

### C04 Kuai 2025

[DOI 10.1038/s41929-025-01342-5](https://doi.org/10.1038/s41929-025-01342-5). **Read:** abstract/data availability only; numerical files not analysed. Authors propose cooperation between dissolved Fe species and solid catalytic centres. **Use:** define the organisation's boundary and solution contribution. This is not a refutation of C01 or an old/new-carrier test.

## Reconstituted biological and fuel controls

### B01 Colin 2023

*Recycling of the actin monomer pool limits the lifetime of network turnover*. [DOI 10.15252/embj.2022112717](https://doi.org/10.15252/embj.2022112717); [full text](https://link.springer.com/article/10.15252/embj.2022112717).

**Read:** full primary results, relevant methods, Fig. EV1 and data availability. NPF-coated beads move in closed microwells as actin assembles, disassembles and recycles. FRAP checks well closure, not molecular age of an externally renewed functional carrier. Estimated cycling depends on velocity and modelling assumptions. Data are available on request, with no external deposition identified.

**Use:** positive comparison for recycling-supported network turnover and motility. Reuse of old monomers can rebuild a new polymeric organisation; it must not be mislabeled fresh-material import or dismissed as absence of renewal. The particular active-material history required here remains unmeasured.

### S05 Heckel 2021

*Chemically Fueled Volume Phase Transition of Polyacid Microgels*. [DOI 10.1002/anie.202014417](https://doi.org/10.1002/anie.202014417); [primary text](https://pmc.ncbi.nlm.nih.gov/articles/PMC8048534/).

**Read:** primary introduction and relevant results, not full SI/data audit. EDC-driven anhydride formation/hydrolysis cycles a crosslinked polyacid material and transient encapsulation. No dated old/new polymer balance was established in this screen. **Use:** reversible state activation, distinguished from replacement of the carrier.

## Additional screened leads and access boundaries

These records were not promoted to complete linked cases. Reading was limited to the primary abstract unless otherwise specified.

| Source | Why retained only as a lead/control |
| --- | --- |
| [Poulsen 2023, 10.1111/jpy.13287](https://doi.org/10.1111/jpy.13287) | A diatom surface-protein localization revises an adhesive assignment; no renewal trajectory established. |
| [Moerdijk-Poortvliet 2017, 10.1002/lno.10648](https://doi.org/10.1002/lno.10648) | Five-day biochemical isotope pools; indexed results also read. Living-cell photosynthesis is not gel function. |
| [Underwood 2004, 10.1111/j.1529-8817.2004.03076.x](https://doi.org/10.1111/j.1529-8817.2004.03076.x) | EPS production labeling, not one tracked functional gel after exchange. |
| [Lawrence, PMID 10099452](https://pubmed.ncbi.nlm.nih.gov/10099452/) | Solute diffusion FRAP, not matrix-carrier renewal; bibliographic year not independently checked. |
| [Coastal DOM/microgel exchange, PMID 29278788](https://pubmed.ncbi.nlm.nih.gov/29278788/) | Ensemble particle sizes do not establish an individual molecular history. |
| [Diatom AFM, 10.1046/j.1529-8817.2003.02163.x](https://doi.org/10.1046/j.1529-8817.2003.02163.x) | Adhesion-force lead, including freshwater species; no age criterion established. |
| [Ray 2011, 10.1016/j.ijbiomac.2011.01.019](https://doi.org/10.1016/j.ijbiomac.2011.01.019) | Freshwater cyanobacterial mucilage composition, no linked renewal assay. |
| [Heinen–Walther 2019, 10.1126/sciadv.aaw0590](https://doi.org/10.1126/sciadv.aaw0590) | Text screened: mechanical applications discussed prospectively; no linked functional-renewal assay established. |
| [Catalyst, 10.1038/s41467-021-26281-0](https://doi.org/10.1038/s41467-021-26281-0) | Accessed portions did not establish the required age-resolved exchange. |
| [10.1038/s41557-025-01993-8](https://doi.org/10.1038/s41557-025-01993-8); [10.48328/tudatalib-1129](https://doi.org/10.48328/tudatalib-1129) | Isotope spectroscopy of state/valence is not automatically an old/new-material pulse chase. |
| [Actin fragmentation, PMID 21613547](https://pubmed.ncbi.nlm.nih.gov/21613547/); [10.1038/s41598-020-62942-8](https://doi.org/10.1038/s41598-020-62942-8); [10.7554/eLife.01433](https://doi.org/10.7554/eLife.01433) | Discovery-level actin leads; no complete joined-data audit or new calculation. |

The freshwater screen was less extensive than the marine shortlist. Some direct PMC/publisher requests returned sign-in redirects, bot challenges, 403 or 404; indexed primary text or public author manuscripts were used when available. No access restriction was bypassed. Author-request-only data were not obtained and no author was contacted. Previously audited K02, CoPi, Machatzke and Chen records remain available in FM-005/006; they were not counted as new positive cases here.
