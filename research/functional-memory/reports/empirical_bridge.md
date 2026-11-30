# Empirical bridges from chemical organization to new competence

Date: 2026-11-30. Research audit for `research/functional-memory-before-template-replication`.

## Finding

The strongest new lead is **a switch between non-replicating and replicating organization accessible to the same chemistry**, followed by **local capture of the benefits of an acquired function**. These are separable problems. A system can cross a replication threshold without showing that its earlier history helped it cross; an already replicating system can acquire useful chemistry without explaining the first acquisition of replication.

The literature and data below support mechanisms for both transitions. They do not demonstrate a full trajectory from a naturally occurring, non-hereditary chemical seed to an independently originating contemporary hereditary system. That statement is limited to the sources reviewed here, not a claim that an exhaustive search of all literature found none.

## Ranked experimental leads

### 1. An organized non-replicator and a replicator can be alternative states of the same building-block chemistry

Jin et al., JACS 2024, DOI [10.1021/jacs.4c09114](https://doi.org/10.1021/jacs.4c09114), demonstrate a dynamic disulfide library that produces a folded 15-unit macrocycle or a fibrous, self-replicating hexamer. Agitation and pH change the dominant state. A supplied photoacid permits light-controlled switching. A foldamer can appear before the replicator; once the autocatalytic path becomes accessible, the replicator can consume material from the foldamer pool. Switching is reversible. The study explicitly leaves beneficial catalytic function of the foldamer for future work.

**Our inference:** replication can be an acquired organization-dependent competence rather than an attribute of every initial component. But the experiment does not establish that a functional memory in the foldamer caused replication to emerge, nor that the foldamer's information was inherited. It could be a competing material reservoir. The crucial next theoretical comparison is whether an organized precursor increases *the rate of first successful replicator establishment under the same final environment*, relative to an unorganized pool with matched composition and material exposure.

This result also prevents a teleological reading: extra energy can favor the non-replicating state, and a smaller oligomer can be the replicator. Neither molecular size, added energy, nor elapsed time is a universal progress coordinate.

Reading level: final author-hosted full text and SI. [Full text](https://huc.cup.uni-muenchen.de/site/assets/files/1674/jacs2024_33395.pdf), [SI](https://huc.cup.uni-muenchen.de/site/assets/files/1674/ja4c09114_si_001_sup2.pdf). Numeric raw time-series tables were not located in this pass; SI contains plots and characterization. No image-derived values were used as new measurements.

### 2. A useful function must return enough benefit to its carrier

Liu et al., Nature Catalysis 2025, DOI [10.1038/s41929-025-01409-3](https://doi.org/10.1038/s41929-025-01409-3), show selection among synthetic replicator variants with different photocatalytic capacities. Fibres activate supplied thioflavin T; light-driven oxidation produces precursors. Local precursor retention allows producing fibres to benefit preferentially. Isotope experiments and microscopy address this locality. Flow provides continuing resources and nonselective removal; a ruthenium photocatalyst control supplies oxidation without the same fibre binding. Mechanical agitation assists the fibre elongation/fragmentation replication mechanism.

**Our inference:** the central bridge may be **retention of a function's benefits**, not an obligatory lipid membrane. A surface, fibre-associated reservoir or condensate can provide local association. In a precursor model, compare the ratio of local use to exchange/loss. Faster production that feeds every competitor equally need not favor the producing organization. This paper studies variants of already replicating assemblies; it does not supply the first non-replicator-to-replicator transition.

Reading level: final publication abstract/metadata, full 2024-v2 author preprint, final 2025 SI (especially kinetic model), five final source-data workbooks, and entire archived MATLAB code. The final main PDF from Groningen returned HTTP403; do not label the preprint as the final full text. Final SI differs in figure numbering from the archived code comments.

#### New numerical reanalysis of the public final source tables

We parsed the OOXML directly using the Python standard library and recalculated ratios from peak areas rather than copying stored ratio columns. Cached and recalculated ratios agree within `1e-12` relative tolerance.

| Readout | ThT condition | Control | Ratio of the two means | Actual analysis unit |
|---|---:|---:|---:|---|
| Fig.4e, hexamer/trimer peak-area ratio | 1.234738 ± 0.294390 | 0.501607 ± 0.094916 | 2.461563 | 6 labelled repeats per condition |
| Fig.5e, `1_6 / 1_4 4_2` peak-area ratio | 0.463029 ± 0.134978 | 0.238970 ± 0.024011 | 1.937603 | 3 labelled repeats per condition |

Values after ± are between-repeat sample SDs, not standard errors. Every treatment value exceeds every control value in each dataset. These are compositional enrichment measures, not replication-rate increases and not probabilities of abiogenesis. We did not reprocess chromatograms, refit their peak integration, or treat longitudinal samples as independent experiments.

An optional exact label-permutation reference exposes the small-sample limitation: under independent, exchangeable, **unpaired** run labels, two-sided difference-of-means p-values are `2/924 = 0.0021645` and `2/20 = 0.10`, respectively. Random allocation and absence of shared-batch dependence were not established. These conditional calculations are robustness references, not replacements for the authors' analysis. With three runs per group, complete separation still cannot produce a two-sided exact p-value below 0.10 under that design. The directional observation remains positive.

The result supports function-dependent enrichment within replicating chemistry. It supplies no estimate of spontaneous replication acquisition in precursor systems.

#### Code boundary audit: this particular model cannot answer origin from zero replicators

The deposited `FAMonomers5d.m` explicitly omits nucleation and supplies three replicator types initially. It sets

`h_i = H_i / sum(H)`

and uses `kox_i * (1 + h_i)` for oxidation coefficients and `kelong * h_i` for elongation coefficients. Scaling all `H_i` by the same positive factor leaves these coefficients invariant. We evaluated scaling factors `1, 10^-3, 10^-6, 10^-12`; the initial total hexamer concentration moves from `0.0333333 mM` to `3.33333e-14 mM`, but elongation coefficients remain approximately `[100, 800, 100]`. At exactly zero replicators the normalization is `0/0`. This is an algebraic audit, not a MATLAB rerun.

Final SI Table2 instead displays concentration-dependent elongation laws with an explicit `[H_i]` factor; Table3's stated `kelong` units agree with the normalized code's order, not the displayed third-order expression. Do not silently combine those two models. The code is useful for its specified conditional composition question; extrapolating it to zero-seed emergence or absolute extinction is unsupported. The experimental evidence for selection is independent of this limitation.

Additional unresolved alignment flag: SI Table5 reports building-block fractions 76.6% and 69.8% for block1. Reweighting the five species explicitly listed in the final Fig.5c/d workbooks yields 75.6906% and 66.9731% **within that five-species subset**. This may reflect a version or subset distinction. We do not assert an error in the complete experimental result and did not replace the published values. Resolving it requires the exact calculation inputs behind Table5.

Reproduction from the repository root: `python research/functional-memory/analysis/fm002/empirical_reanalysis.py` prints the recalculated JSON, using the bundled inputs located beside the script. `python research/functional-memory/analysis/fm002/run_all.py` compares the calculations with the captured results without overwriting them. Inputs and hashes are recorded below.

### 3. Small RNA provides a concrete acquired copying competence, but the threshold remains demanding

Gianni et al., Science 2026, DOI [10.1126/science.adt2760](https://doi.org/10.1126/science.adt2760), identify the 45-nucleotide QT45 polymerase ribozyme after laboratory selection from random-region libraries, mutagenesis and further selection. QT45 catalyses both complementary-strand synthesis and its own strand synthesis using activated short RNA substrates. The headline yields are approximately 0.2% after 72 days; complementary-strand copying with random triplets has reported 94.1% per-nucleotide fidelity. Authors explicitly describe the efficiency and fidelity as insufficient for established self-sustained replication. Their mutational landscape measures primer-extension enrichment, used as a proxy in replication modelling.

**Our inference:** this supplies an experimentally grounded candidate for a function a chemical environment could help discover or sustain. It does not show that the selection apparatus, RNA feedstock preparation or primer/template handling could be omitted. The random libraries included fixed structural components and underwent laboratory amplification/selection; library size is not an estimate of an abiotic origination rate. The compact motif also has strong mutational sensitivity, so shorter does not automatically mean easily evolvable.

Reading level: full accepted manuscript, final abstract, data manifests and README descriptions. [Accepted manuscript](https://discovery.ucl.ac.uk/id/eprint/10222270/1/EMS212593.pdf). [Dryad](https://doi.org/10.5061/dryad.6hdr7sr9n) lists 139.94 GB of raw sequencing; [Zenodo version DOI](https://doi.org/10.5281/zenodo.13891380) is cited in the paper (concept DOI 13891379). No sequencing archive was downloaded or reanalysed. A useful future pass would reanalyse genotype-dependent function and error robustness before treating enrichment scores as replication rates.

### 4. New chemistry emerges from assembly without requiring that catalysis itself was the selection target

Ottelé et al., Nature Catalysis2020, DOI [10.1038/s41929-020-0463-8](https://doi.org/10.1038/s41929-020-0463-8), show catalytic functions of self-replicator fibres absent or much weaker in their precursors. Assembly changes the lysine microenvironment; retro-aldol and FMOC-cleavage chemistry result. The latter generates a product that assists precursor production. This is co-option of a physical organization, not demonstration that the initial replication ability evolved from a non-replicative precursor.

Van Esterik et al., Angewandte Chemie2026, DOI [10.1002/anie.202506986](https://doi.org/10.1002/anie.202506986), extend the same class of assemblies to acyl-hydrazone **bond formation**. Activity rises as fibres form. Precursor controls and lysine-related analyses support an assembly-dependent effect;17 substrate pairs were screened. Active-site counts are uncertain, and kinetic parameters are appropriately labelled apparent. Productive feedback of these new bond-forming products on replication was not established in this study.

**Our inference:** co-option can create a newly usable reaction channel without a newly evolved enzyme sequence. In our theoretical branch, a threshold change in assembly or partitioning can switch an already chemically permitted reaction from negligible to consequential. Count a new *effective competence*, not a new physical law. Distinguish gaining a measurable reaction from gaining a reaction that maintains its own enabling conditions.

Reading levels: 2020 author preprint's main sections and selected methods/SI, plus final metadata; 2026 final full text. The 2026 raw-data statement says corresponding-author request; no raw spectra obtained. Do not present it as an openly downloaded reanalysis dataset.

### 5. A cofactor can complete a feedback loop, but one must account for the cofactor's origin

Monreal Santiago et al., Nature Chemistry2020, DOI [10.1038/s41557-020-0494-4](https://doi.org/10.1038/s41557-020-0494-4), couple a synthetic replicator to a supplied photocatalytic cofactor. Binding increases activity, thiols are converted into disulfide precursors, and replication accelerates. The publication makes a concrete case for functional integration in noncanonical chemistry. The cofactor and replicating building blocks are supplied; their spontaneous joint formation is not demonstrated.

Reading level: final abstract and abstract/introduction of the author preprint. The entire preprint and SI were available through the reader but were not audited in this pass. [Author preprint](https://s3-eu-west-1.amazonaws.com/itempdf74155353254prod/10002122/Emergence_of_Light-Driven_Protometabolism_upon_Recruitment_of_a_Photocatalytic_Cofactor_by_a_Self-Replicator_v1.pdf).

### 6. The 2021 coacervates show coupled formation and proliferation, with externally implemented division

Matsuo and Kurihara, Nature Communications2021, DOI [10.1038/s41467-021-25530-6](https://doi.org/10.1038/s41467-021-25530-6), form peptide droplets from designed thioesterified cysteine precursors. DTT reduction and benzyl mercaptan are material parts of the system. Five repeated feeding/extrusion cycles follow initial formation. Division uses syringe extrusion; preformed RNA is introduced in the protection-from-lipid-dissolution experiments. Growth, phase separation and useful retention are demonstrated; inheritance of newly generated variants is not.

Reading level: final full text, final SI and selected peer-review exchanges, plus source ZIP inventory and selected workbooks. [PMC full text](https://pmc.ncbi.nlm.nih.gov/articles/PMC8463549/).

New source audit: the 36,998,766-byte ZIP contains 34 nonmetadata data files: 27 XLSX and 7 text files. This count excludes directories and macOS metadata. We inspected Fig3c, Fig3d, Fig5b, Supplementary Figure18 and selected additional workbook cells; we did not analyse all worksheets or raw MS traces. Fig5b stores six cycles of diameter/SD summaries; Supplementary Figure18 contains three generations × five labelled trial counts, not a parent–offspring genealogy. The plain kinetic headers require reconciliation before fitting: Fig3d labels time in hours while entries extend to 1440, and its concentration header is `[Mpre]/mM` although the paper varies DTT. Do not silently fix these labels or fit them as verified units.

The published peer-review file is useful: it records the challenges about autonomous division, evidence for autocatalysis and scattering interpretation, along with author replies and added controls. A sigmoid alone does not identify autocatalysis; the complete evidence should include interventions and material accounting. No new kinetic fit is claimed here.

### 7. Selection can reduce diversity, and limited heredity requires explicit evidence

Eleveld et al., Nature Chemistry2025 (online November2024), DOI [10.1038/s41557-024-01664-0](https://doi.org/10.1038/s41557-024-01664-0), report exclusion when replicator quasispecies share resources similarly and coexistence when they partition resources. This provides a concrete counterweight to the assumption that progress necessarily expands diversity. Reading level: final abstract and selected SI sections; final public numeric source workbooks downloaded but not reanalysed.

Eleveld et al., Chem2025, DOI [10.1016/j.chempr.2024.11.012](https://doi.org/10.1016/j.chempr.2024.11.012), demonstrate partial sequence/composition fidelity and condition-dependent selection among synthetic macrocyclic replicators. Their source distinguishes ring-size transmission from sequence/composition inheritance: earlier mixed-building-block systems could transmit the former without the latter. Reading level: final full-text main article, not all SI. [PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC12062194/).

**Our inference:** the bridge criterion should separately measure propagation, heritable differences and selectable function. A system with fewer dominant products can be more selectively organized, and a growing collection can carry very little transmissible information.

## Two concrete theoretical directions supported by these results

1. **Acquisition versus persistence of replication.** Use competing organized states and explicit nucleation, growth, loss and material exchange. Determine when a non-replicating precursor changes first-establishment probability under a common final environment. Keep initial seed presence bounded, distinguish switching in a pre-existing reaction space from adding a rule, and include the possibility that the precursor inhibits or consumes the emerging replicator. Jin2024 is the strongest experimentally specified structural analogue found here.

2. **Retention of benefit and the transition to selectable function.** Couple a new reaction to local precursor availability, with explicit exchange between organizations. Compare equal total catalytic productivity with different localization. A competence is useful to the organization only when its products, energy savings or persistence benefit are sufficiently associated with that organization's future propagation. Liu2025 provides measured controls and data, while its archived model requires a separate absolute-abundance formulation to address emergence.

Neither direction requires calling the precursor alive. They formulate measurable bridges while leaving the repository's natural-recurrence claim unchanged.

## Provenance and reproduction boundary

The three small analysis inputs are bundled in [`../analysis/fm002/empirical_sources/`](../analysis/fm002/empirical_sources/). The larger research downloads remain identified by URL and hash in the download manifest; they are not included in this repository.

| File | Availability here | Bytes | SHA256 |
|---|---|---:|---|
| `FAMonomers5d.m` | Bundled |4405|`6c4cbf4a7c704e804c35e5bddbd100ede6db5a19b381bf89c18cbd7deecbab9a`|
| `41929_2025_1409_MOESM9_ESM.xlsx` | Bundled |17533|`24ba5549cbe97e6e43d4ac5d77aa9bad3c3ff1a18845999843ea66d52572c0af`|
| `41929_2025_1409_MOESM10_ESM.xlsx` | Bundled |15402|`6c517d70dea874056c0ace34b486c1cf7966df16f914741d237662fce0c114fd`|
| `41929_2025_1409_MOESM1_ESM.pdf` | Manifest only |7190422|`7679626d2e8814c44b7c14453e565034a9242ddbae85347f00672b4f3e807dd5`|
| `41467_2021_25530_MOESM7_ESM.zip` | Manifest only |36998766|`5caff8bdf821f484b693db5d7af6e91c199c26609b094d00619e42d05a461ce3`|

The complete [supplement-download manifest](../analysis/fm002/empirical_sources/download_manifest.json) records URLs, bytes and hashes. The MATLAB archive's MD5 also matches Zenodo's published `8fdd5a351dbbec8db95e70770454a5f7`. Source code licence on Zenodo: CC BY4.0. No specific licence was found in the two numerical source-data workbooks; the code's licence is not attributed to those workbooks.

Supplement file URLs were extracted from the public publisher HTML, then downloaded directly. Failed access to final main-text PDFs is recorded above. No contact with authors occurred. No wet-laboratory work, full MATLAB simulation or raw sequencing analysis occurred.

### Search log (bounded evidence, not a systematic-review claim)

Primary-source searches were run on2026-11-30, including the exact DOIs of the original three leads and:

- `"Selection for photocatalytic function through Darwinian evolution" pdf`
- `"s41929-025-01409-3" PMC`
- `"Light-Mediated Interconversion between a Foldamer and a Self-Replicator"`
- `"Competitive exclusion among self-replicating molecules curtails" full text`
- `"self-replicators" "self-sort" "steric zipper" 2025`
- `origin life chemical pre-replicative emergence acquired replication experiments 2025 2026` (730-day search window)
- `"coacervate" "heritable" "2025" "2026"` (730-day search window)
- `"non-replicating" "self-replicating" "2026" chemistry` (365-day search window)
- `"QT45" "polymerase" data`
- `"A small polymerase ribozyme" pdf`

The author's publication list was also examined as a primary index. Secondary news reports and reviews were used, if encountered, only for discovery, not to establish the experimental claims above.
