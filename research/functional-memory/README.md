# Functional memory before template replication

**Branch research programme, current iteration FM-007 — 2026-11-30. Research notes and reproducible analyses. No peer review of the branch results.**

This programme develops the original question of [Recurrent Abiogenesis on Earth](https://github.com/clickbytes/recurrent-abiogenesis/tree/master): is life still arising, and did it ever stop? It moves the search upstream, to processes that may precede hereditary propagation. It does not redefine ordinary chemistry as life or replace H0a, H0b, S1–S3, or the main manuscript's origination-rate question.

## Question

Can a non-hereditary chemical system acquire an internally renewed functional state that makes a subsequent transition to a genuinely new heritable system more likely, without assuming that transition in the model?

The working candidate is **functional memory**: a history-dependent organisation that renews its material and supports a specified function. This is a precursor criterion, not a sufficient definition of life. Template copying, reproduction of compartments, transmission of chemical composition, and persistence of a single organisation are distinct phenomena. No universal ladder or inevitable progress is assumed.

## Read and reproduce

| File | Purpose |
| --- | --- |
| [English](FM-007.md) · [Original](FM-007-PL.md) | Same-object/material/function audit, original isotope-workbook reanalysis and a carrier-specific next step. |
| [FM-007 methodological report](reports/fm007-linked-renewal.md) | Separates co-observed exchange/function from excluding the residual-old-material explanation; minimum linked record. |
| [SOURCES-FM007.md](SOURCES-FM007.md) | Natural, synthetic, biological and inorganic comparisons, reading levels, archive limits and supplement corrections. |
| [analysis/fm007/README.md](analysis/fm007/README.md) | Original Chung Fig. 2 XLSX, checksummed reanalysis, conditional identifiability illustration and retrieval record. |
| [FM-007-PLAN.md](FM-007-PLAN.md) | Search protocol recorded after initial discovery and before quantitative reanalysis. |
| [FM-006 droplet, microgel and mineral results (English)](FM-006.md) | Preparation-level thresholds, natural microgel responses and the verified mineral supplements. |
| [FM-006 population transfer and droplet results](FM-006-PL-EN.md) · [Original](FM-006-PL.md) | A complementary analysis of pre-feed vesicle turbidity and observed founder counts, with overlapping C09 workbook measurements. |
| [K02 follow-up on individual marine gels](reports/k02-single-gel-renewal.md) | Natural gel attachment, repeated recovery of one fibre, and a nine-particle time-series comparison. Identifies the missing measurement of active polymer replacement. |
| [Master v4.5–4.8 cross-audit](reports/master-cross-audit-2026-11-30.md) | Last Chance Lake as a field setting, the model transfer threshold and the neutral distribution of surviving founders. |
| [Connections to living cells](reports/links-to-living-systems.md) | Living producers, habitats and functional counterparts for K01–K06 and C09, including the algal pyrenoid and the evidence needed to establish a lineage. |
| [FM-006 calculations](analysis/fm006/README.md) · [Sources](SOURCES-FM006.md) | Reproduce the per-trace, per-station and DHA calculations and inspect the scope of each source. |
| [English](FM-006-PLAN-EN.md) · [Original](FM-006-PLAN.md) | Original work order for FM-006. |
| [English](VARIANTS.md) · [Original](VARIANTS-PL.md) | Taxonomy of precursor pathways, alternative explanations, rare/conditional propagation and testable scenarios. |
| [English](FM-005.md) · [Original](FM-005-PL.md) | Synthesis: renewal, rare division, finite pools and functional noncopying carriers. |
| [analysis/fm005/README.md](analysis/fm005/README.md) | Reproducible finite-state model, 10,000 stochastic paths, partition sensitivity and exact sequence motif arithmetic. |
| [reports/maintenance_sources_fm005.md](reports/maintenance_sources_fm005.md) | Prior theory and source controls, nonreplicating carrier evidence, retrieval gaps. |
| [English](FM-004.md) · [Original](FM-004-PL.md) | Prior results: rare events, shared opportunities, endpoint definitions and mineral/K01 audits. |
| [measurement-and-falsifiers.md](measurement-and-falsifiers.md) | Measurement contract, denominators, controls and prospective falsifiers. |
| [analysis/fm004/README.md](analysis/fm004/README.md) | Rare and conditional event models, exact results and 50,000-history check. |
| [reports/mineral_bridge_fm004.md](reports/mineral_bridge_fm004.md) | DHA compatibility, conditional mass balance and missing measurements. |
| [reports/k01_audit_fm004.md](reports/k01_audit_fm004.md) | Main-text K01 audit; ordinary-chemistry control, unresolved supplements and source data. |
| [SOURCES-FM004.md](SOURCES-FM004.md) | Verified scope, inherited audit values and access failures. |
| [FM-004-PLAN.md](FM-004-PLAN.md) | Incoming audit, rare/conditional propagation distinction, ordered next work. |
| [English](FM-003.md) · [Original](FM-003-PL.md) | Research plan: overlooked precursors, experimental questions, archive and classification audits, and next work order. |
| [English](candidates/README-EN.md) · [Original](candidates/README.md) | Six candidate classes, reference controls, conventional explanations, controls and per-object assessment template. |
| [English](experiments/README-EN.md) · [Original](experiments/README.md) | Proposed experiment questions E01–E25 and partial prior-study crosswalk; not completed experiments. |
| [English](overlooked-evidence/README-EN.md) · [Original](overlooked-evidence/README.md) | Six source/archive leads, blind image-pilot design and provenance schema. |
| [SOURCES-FM003.md](SOURCES-FM003.md) | Source identities, verified excerpts, reading limits and retrieval gaps. |
| [FM-002.md](FM-002.md) | Completed technical synthesis: initiation, loss-limited establishment, empirical bridges and two next theoretical priorities. |
| [English](FM-002-SYNTHESIS.md) · [Original](FM-002-PL.md) | Complete synthesis from the research conversation, preserving findings, interpretation, limitations and next priorities with durable source links. |
| [SOURCES-FM002.md](SOURCES-FM002.md) | New primary-source reading ledger, pinned data, execution limits and gaps. |
| [analysis/fm002/README.md](analysis/fm002/README.md) | Four reproducible analyses, source tables and captured results. |
| [reports/](reports/) | Detailed autocatalytic-network, Liu–Sumpter and empirical audits. |
| [THEORY.md](THEORY.md) | Definitions, nested hypotheses, exact counterexample, stronger bridge criterion and prospective falsifiers. |
| [QUESTIONS.md](QUESTIONS.md) | Open questions, stopping rules, theory-first work order and inherited unresolved tasks. |
| [SOURCES.md](SOURCES.md) | Source ledger and inherited audits; distinguish prior report from new results. |
| [analysis/model.py](analysis/model.py) | Standard-library Python; exact equilibria, stability and numerical checks of an illustrative model. |
| [analysis/results.txt](analysis/results.txt) | Captured output of the model, with synthetic—not empirical—parameters. |

From the repository root:

```sh
python research/functional-memory/analysis/model.py
python research/functional-memory/analysis/fm002/run_all.py
node research/functional-memory/analysis/fm004/model.js
node research/functional-memory/analysis/fm005/model.js
python research/functional-memory/analysis/fm006/audit.py --check
python research/functional-memory/analysis/fm006/vesicles.py --check
python research/functional-memory/analysis/fm007/reanalyse_chung2020.py
python life.py work --fm
```

## FM-006 exists as two executions of one plan

`FM-006-PL.md` and `FM-006.md` are not translations of each other. Both were carried out from the same work order, on different branches, and both were kept when the branches were integrated in v5.1 (D-0024 of the main record). They overlap on one analysis, the droplet-turbidity thresholds of source C09, and differ in the rest: the Polish execution holds the vesicle population-transfer analysis, the English one the natural-microgel responses, the mineral supplements and a citation review.

**The overlap, compared number by number at integration.** Nine traces from panel 6A, two thresholds each: first sampled fall of OD600 below 0.20 and below 0.12.

| | Agreement |
| --- | --- |
| All eighteen threshold times (three G8N14G8, three G10A20, three N30, at both thresholds) | **identical** in both executions, including the three right-censored values at 0.12 and the one at 0.20 |

**Two differences, recorded as findings and not reconciled here.**

1. **"Final OD600" names two different readings.** The Polish execution gives 0.1759, 0.1628 and 0.2404 for the three G8N14G8 traces, read at the end of the labelled 20-minute window. The English one gives 0.1588, 0.1542 and 0.2357 "at a nominal 30 min", obtained by extending the half-minute cadence over twenty further readings that carry no time labels. Each is labelled where it stands; set side by side they look like a disagreement and are not one, but only one document says which reading it means.
2. **The two disagree about what the workbook holds beyond 20 minutes.** The Polish execution states that panel 6A ends at 20 minutes and that recovering the instrument export to 30 minutes would settle how the summary panel codes its times. The English execution reports that the same traces have twenty further unlabelled readings in the workbook and uses them. Both cannot be a complete description of one file. Which is right is checkable against the workbook, whose hash both executions verify, and has not been checked in this pass.

## Iteration log

- FM-001 (2026-11-30): opened this research track from master commit `bd855fe1d60835e2fca60d9b71c4f8a99d73204e`; distinguished precursor dynamics from origin of life; constructed and checked a bistable renewal counterexample. It narrows the inference rather than establishing a new origin. Direction: against the sufficiency of the proposed precursor criterion; neutral on whether contemporary abiogenesis occurs.
- FM-002 (2026-11-30): reconstructed a 717-reaction dataset and 40 supplied flux witnesses; derived a conditional dilute-state stability certificate; ran an independent seeded-growth model and 90,000 branching trials; recalculated two final experimental source tables; identified foldamer/replicator switching, mineral history and a source-grounded initiation module as concrete targets. Direction: strengthens conditional mechanisms and rejects several shortcuts to heredity; no empirical update to the natural origination rate.
- No laboratory work, new natural observations, or empirical rate estimates are claimed. Laboratory tests are prospective and optional for this theory-first programme.
- FM-002 documentation (2026-11-30): archived the complete Polish synthesis as `FM-002-PL.md`, alongside the previously committed technical report, audit reports, code and analysed source data. Documentation only; no new calculation or change in evidentiary standing.

- FM-003 planning (2026-11-30): documented the proposed observation/classification track alongside FM-A/FM-B. Added six object classes, twelve experimental questions, source/archive leads, assessment template and work order. No new empirical discovery or calculation; first priority is the K01 source audit, with K06/FM-A in parallel.

- FM-004 results (2026-11-30): defined measurement endpoints, derived known/intermittent opportunity and loss-aware first-event models, ran 50,000 gate-history checks, compared mineral protocols and completed bounded K01 main-text audit. K01 retained as ordinary-chemistry control. SI and raw-data gaps remain open; no change to independent-origin evidence.

- FM-005 (2026-11-30): finite constituent-pool model, matched passive persistence control, rare imposed partition and repeated-cycle growth criterion; 10,000 stochastic paths and exact iid motif arithmetic. Chen et al. 2026 establishes prior theoretical precedent; Machatzke et al. 2026 provides a nonreplicating functional-carrier test system. No new empirical source data or independent-origin case. Earlier retrieval gaps remain open.

- FM-005 conceptual supplement (2026-11-30): catalogued independent axes of precursor origin, form, maintenance, functional change, propagation, transmission and detectability, including failure/recovery alternatives. Planning only; no new empirical inference.

- FM-006 plan (2026-11-30): systematic comparison of real systems against the variant catalogue; priorities K02, mineral chemistry and noncopying functional carriers. Planned only, no new results.

- The preparatory audit at commit `65b209a` checked the FM-001 transfer threshold, neutral founder-count distribution and exposure arithmetic against master v4.8 (`cd4fc58`). Its planning status describes the snapshot reviewed at that time. [Cross-audit](reports/master-cross-audit-2026-11-30.md)

- FM-006 completed (2026-11-30). The vesicle archive shows a pre-feed turbidity difference in all eight interpretable FR2 generations and 17, 15 and 13 surviving founder families in three drift runs. The parallel analysis measured pH-dependent changes in natural microgels and verified the mineral source and recipient conditions. Both reports analysed the same C09 workbook. Renewal of the material mediating two causally linked functions remains unresolved. [Population transfers](FM-006-PL.md) · [Droplets, microgels and minerals](FM-006.md)

- K02 verification (2026-11-30). Independently checked the reported attachment and fibre observations and reproduced all nine values in the Alcolombri comparison from the original workbook. Clarified that the repeated fibre response does not itself measure material age. The current publisher and PMC workbooks have identical checksums; the depth correction does not change this time-based comparison. The next archive must link the same organisation, function and old/new active material. FM-Q10 remains open. Direction: against the sufficiency of functional recovery as evidence of renewal; neutral on independent origins. [Verification](reports/k02-single-gel-renewal.md#independent-verification-and-next-comparison--2026-11-30).

- FM-007 (2026-11-30): audited linked object identity, active-material age and function. Reproduced an original isotope/functional comparator, identified tracer and sample-linkage limits in close gel systems, and defined the residual-material test without requiring complete replacement. Natural-gel renewal, historical memory and independent origin remain unestablished by these data. [Results](FM-007-PL.md). No main-register regrading follows from this work.

## Integration policy (branch-local decision FM-D001, 2026-11-30)

Preserve the accepted definitions and records on master. Do not count precursor observations as originations or merge them into the main evidence register without a separate author-reviewed decision. Record negative outcomes and reading levels. Preserve the earlier programme's unfinished comparisons; they remain open, not superseded. The branch can fail independently of the original thesis.

This branch keeps its provisional material under this directory rather than changing the generated manuscript, registered claims, or global question graph. Any future integration requires the repository's normal record, regrading and build checks. Do not treat this programme as evidence for S2/S3 until its empirical bridge to independently originating heredity is demonstrated.

## FM-D002 — Separate the three gates (2026-11-30)

Retain FM-D001. Distinguish initiation, establishment under losses, and transmission of distinguishable functional variants. Fixed physical laws and an explicitly specified reaction space do not preclude emergence of new organization; the relevant question is which competence is assumed and which is generated by the dynamics. FM-001's warning about assuming copying must not be read as requiring new physical laws or an unbounded reaction space.

Prioritize two theoretical subtracks: **FM-A**, history-conditioned initiation and establishment of a regenerative module; and **FM-B**, local retention and transmission of an acquired function. Their success/failure criteria are stated in FM-002. Preserve null results and do not promote a finite bloom, unique chemical attractor, stored catalyst or already seeded replicator into evidence of a new natural heredity.

## FM-D003 — Search functions, not unclassified life (2026-11-30; provisional branch-local choice)

Retain FM-D001 and FM-D002. Extend candidate selection to nonliving structures, natural reaction environments and observations whose original research question was different. A correct nonbiological classification may coexist with a useful precursor mechanism. Unknown, unclassified and discarded observations do not constitute evidence of independent origin. Require ordinary chemical and biological alternatives, acquisition/renewal of a specified function and (for the main claim) a separately demonstrated hereditary origin. Register E01–E12 as proposed questions; audit prior experiments before claiming novelty. No change to master or its evidence grades.

## FM-D004 — Distinguish non-observation, rarity, and acquisition (2026-11-30)

The branch covers functional renewal with no observed copying, delayed first establishment, and rare or condition-dependent copying of established units. They require separate measures and controls. Adopt parent D-0021 as a boundary on inference; no competence count is promoted to an independent-origin count. FM-004 planning records incoming audit and ordered tasks; new results will be reported separately. Earlier questions remain open.

## FM-D005 — Use measured opportunities and independent settings (2026-11-30)

Do not infer absence from observation time alone, count particle units as descendants, or treat a common environmental gate as independent per object. Distinguish origin, establishment, activation and copying. Retain K01 as a negative morphological control, with unmeasured functions open. Source audits must record inaccessible SI rather than closing an empirical question by assertion. See FM-004 results and measurement contract.

## FM-D006 — Persistence, renewal and reproduction are different mechanisms (2026-11-30)

Distinguish old-carrier retention, newly regenerated active constituents, continuous function, resumed function, and independently functional descendants. Molecular autocatalytic renewal can be assumed without template replication or compartment division; do not represent it as absence of all molecular copying. FM-005 division is imposed and its growth threshold cannot establish acquisition or origin. Match passive and active persistence in controls, track the actual functional carrier, and require subsequent survival and transmission beyond fragmentation. Cite Chen et al. and related work as prior art, not novel discovery by the branch. Append all results, code, negative outcomes and unanswered tasks to this research branch in each completed iteration, as requested by the author in this conversation.

## FM-D007 — Separate variant axes (2026-11-30; provisional branch-local organisation)

Use the local catalogue in VARIANTS-PL.md to compare trajectories rather than assert one universal sequence. Record unknown separately from absent; distinguish renewal of constituents from replication of a unit, and frequency from acquisition or origin. Catalogue variants are neither independent evidence nor new life categories. Preserve previous FM-A/B/C tasks and FM-D001–006.
