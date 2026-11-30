# Evidence ledger — prior report and new theory

Date: 2026-11-30. The initial source is the attached Polish report *Pamięć funkcjonalna przed replikacją matrycową* (13 pages, research_memory_before_replication_2026-11-30.pdf), read for this branch. The entries below reproduce the report's source identities, reading levels and limitations in English. They are **not a claim of fresh full-text retrieval** in FM-001. The report and its separate earlier raw-data archive are not embedded in this commit. No original data were downloaded or reanalysed in FM-001; the new calculation is an independent theoretical counterexample.

| ID | Source / persistent link | Prior report reading level and relevance |
| --- | --- | --- |
| S01 | Nowak & Ohtsuki (2008), [Prevolutionary dynamics and the origin of evolution](https://doi.org/10.1073/pnas.0806714105) | Primary full-text sections on dynamics and selection; SI not audited. Kinetic selection before template replication is not cumulative adaptation. |
| S02 | Vasas, Szathmáry & Santos (2010), [Lack of evolvability in self-sustaining autocatalytic networks](https://doi.org/10.1073/pnas.0912628107) | Core full-text sections and abstract; SI not audited. Negative result for analysed models, not universal impossibility. |
| S03 | Vasas et al. (2012), [Evolution before genes](https://doi.org/10.1186/1745-6150-7-1) | Core construction, results, conclusions; SI not audited. Compartment reproduction assumed. |
| S04 | Iván, Szilágyi & Szathmáry (2026), [Bistability of compartmentalized autocatalytic systems at the dawn of hereditary variation](https://doi.org/10.1073/pnas.2621400123) | Abstract, significance, data statement and README; full article/SI not read. Reproducing compartments assumed. |
| S05 | Lu et al. (online 2023; volume 2024), [Small-molecule autocatalysis drives compartment growth, competition and reproduction](https://doi.org/10.1038/s41557-023-01276-0) | Abstract, public extended-data descriptions and data/code statement; not full paid text or raw images. Constructed droplets and externally imposed division. |
| S06–07 | Sokolskyi & Baum (2026), [vesicle selection paper](https://doi.org/10.1021/acs.langmuir.6c00275), [Dryad data](https://doi.org/10.5061/dryad.fbg79cp99) | Indexed primary methods/results/legends/conclusions; dataset README and filenames; raw XLSX unavailable. No new effect estimates. |
| S08–09 | Robinson et al. (2022), [formose network](https://doi.org/10.1038/s41557-022-00956-7), [pinned code/data](https://github.com/huckgroup/formose-2021/tree/9d62d331cb96728c2ded7d0455872a462de300c4) | Primary abstract, metadata, derived tables and selected processing code. Environment response, not an identified memory effect. |
| S10–11 | Cuevas-Zuviria et al. (2025), [ChemOrigins](https://doi.org/10.1098/rsfs.2025.0034), [pinned data](https://github.com/brunocuevas/chemorigins-data/tree/a08a1bf72ef8ddd22ea0bb993bd75724fb27f769) | Author-hosted full article and 380 condition records in prior audit. Missing field is not chemical impossibility. |
| S12–13 | Nunes Palmeira et al. (2026), [growth and genetic heredity](https://doi.org/10.1371/journal.pbio.3003544), [model code](https://github.com/raquelnpalmeira/first_growth_then_information) | Primary core methods/results/discussion and selected MATLAB code; original simulations not rerun. Basal copying is already available; with zero baseline the multiplicative amplification cannot create copying. |
| S14–15 | Sokolskyi et al. (2024), [messy chemistry preprint](https://doi.org/10.1101/2024.08.03.606486), [Dryad archive](https://doi.org/10.5061/dryad.hhmgqnkrt) | Indexed primary abstract and dataset README; full archive not reprocessed. |
| S16 | [GARD simulation archive](https://doi.org/10.5281/zenodo.56534) | Dataset description; not entire archive. |
| S17 | [Organic autocatalytic networks with bistability and oscillation](https://doi.org/10.1038/nature19776) | Prior report's example of nonbiological dynamic organisation. Consult primary source before using quantitative details. |
| S18 | [Parent repository at fork](https://github.com/clickbytes/recurrent-abiogenesis/tree/bd855fe1d60835e2fca60d9b71c4f8a99d73204e) | Main definition and acquisition-of-competence section; no change to main thesis. |

## Inherited observations, not newly reproduced here

The prior report audited 380 condition annotations (121 empty conditions) at the pinned ChemOrigins commit; 112 formose experiment metadata records at the pinned commit, with zeros potentially introduced during matrix initialisation and six listed series IDs absent; an explicit multiplicative copying rule in the PLOS model; and ideal dilution arithmetic for the vesicle protocol. These are provenance-preserving leads, not independent confirmations. The prior report's denominator is annotation or metadata record, not an independent experiment; no raw measurement effect is estimated from them. The original report remains the source of the audit counts until the data and code are imported or reproduced.

## FM-001 contribution

New source: the branch's own derivation and tested Python code. Parameters are chosen to construct a counterexample; there are no measured rates or natural specimens. The counterexample does not discredit any of the cited experiments, but precludes treating renewal and output differences alone as sufficient proof of abiogenesis.

## FM-002 addition — 2026-11-30

Fresh primary-source reading, original-source downloads and independent numerical reanalyses are recorded in [SOURCES-FM002.md](SOURCES-FM002.md). The [current synthesis](FM-002.md) and [four executable modules](analysis/fm002/README.md) do not retroactively change the reading levels or execution claims of FM-001 above.
