# Autocatalytic transition audit and SDAS reanalysis

Date: 2026-11-30. Scope: theoretical research for the functional-memory branch. No laboratory work; no natural abiogenesis rate estimated.

## Principal conclusion

The most useful bridge is **history-dependent activation of a chemically specified regenerative subnetwork**, followed by a separate test of whether its new organization can propagate with transmissible differences. The strongest immediately auditable database example is the seed-dependent autocatalytic system (SDAS) framework of Peng, Linderoth and Baum (2022). Its published abiotic network can be reproduced and stress-tested today.

Our new analysis supports the published stoichiometric bookkeeping, but reveals a sharper distinction between having an autocatalytic flux certificate and being able to invade from arbitrarily small concentrations. In the published first-tier abiotic network, the latter property fails under a precisely specified mass-action model with positive losses. This is a conditional mathematical result about the recorded network, not a measurement of its real chemistry.

## 1. Primary literature: what is established

### 1.1 Blokhuis, Lacoste and Nghe (2020)

[Universal motifs and the diversity of autocatalytic systems](https://doi.org/10.1073/pnas.2013527117) derives stoichiometric criteria and five classes of minimal autocatalytic cores. It explicitly separates these from kinetic viability, calculated through branching processes in dilute regimes. Coupling selectively exchanging compartments can create an autocatalytic core where the single-compartment representation has none. This supplies mathematical tools for identifying a prospective transition; it does not identify a natural origin event or demonstrate heredity. The [2021 SI correction](https://doi.org/10.1073/pnas.2118230118) moves a misplaced arrow in Figure S4. Reading: full main text and correction; supplementary proofs not independently re-derived.

### 1.2 Peng, Linderoth and Baum (2022)

[The hierarchical organization of autocatalytic reaction networks and its relevance to the origin of life](https://doi.org/10.1371/journal.pcbi.1010498) identifies subnetworks activated by a temporary seed and stoichiometrically able to replenish all their constituents from a specified food supply. Lower-tier products can supply higher-tier networks. The authors explicitly call SDASs topological rather than kinetic features; they do not model thermodynamics or reaction rates. The abiotic network omits slow formaldehyde dimerization and the nuclear-decay reactions, removes duplicates and unspecified stoichiometries, and adds formose reactions. Eight additions are marked as personal communications in S1. The biochemical comparison relies largely on enzyme-catalyzed reactions; its feedback examples are conditional analogies. The authors find only two tiers and no abiotic example of higher-tier species catalyzing ultimate-food assimilation. Reading: main text including methods; S1, S3, S5, S8, S9; S1/S2 Python archives. We verify a subset of their results below rather than rerunning their LP/MILP optimization.

### 1.3 Nandan, Nghe and Unterberger (2026)

[Autocatalytic cores in the diluted regime: classification and properties](https://doi.org/10.1007/s00285-026-02357-7), published 21 February 2026, relates minimal dynamical cores in the dilute regime to the five stoichiometric classes. This is a restricted low-concentration result with sufficiently small degradation. Its uniqueness results concern positive stationary states of specified reversible core extensions; the positive-degradation case leaves type II with at least three catalytic loops unresolved, with additional exceptions for partially vanishing degradation. It is not a theorem that every chemical network is monostable, that stoichiometric autocatalysis survives arbitrary losses, or that an exactly empty system spontaneously creates its own seed. Reading: full main sections 1–6 and selected appendix examples; SI proofs not independently audited. The precursor theorem is [Unterberger and Nghe (2022)](https://doi.org/10.1007/s00285-022-01798-0), read through its abstract and the 2026 paper's precise restatement.

### 1.4 Hordijk, Steel and Kauffman (2022)

[Autocatalytic Sets Arising in a Combinatorial Model of Chemical Evolution](https://doi.org/10.3390/life12111703) proves a structural probability result for a model where species continually accumulate and catalysis is independently assigned with probability p. At fixed positive p, growing the set without limit makes complete catalytic coverage overwhelmingly likely. It includes no molecular depletion, rate constants, condition compatibility or inherited lineage assay. Thus it motivates a search algorithm, not a quantitative origin probability. Its species-creation rules already assume persistent innovation. Reading: full text, including algorithm and proofs; custom software not retrieved. Own logical clarification: the probability that **all** reactions form an RAF is a lower bound on the probability that **any** RAF exists, because the first event implies the second. The article's sentence calling it an upper bound should not be imported into our work.

### 1.5 Adam et al. (2021): provenance of the abiotic network

[Radiolysis generates a complex organosynthetic chemical network](https://doi.org/10.1038/s41598-021-81293-6) combines reactions from solid, liquid and gaseous phases, assuming they can coexist within diffusion range. Its methods explicitly omit kinetic coefficients. Those assumptions are important: a path through the database need not be a realizable one-pot sequence. Phase-specific feasibility and transport need separate treatment. Reading: main text, especially methods; its original spreadsheet was not separately audited in this pass. The SDAS data are a later curated subset, so their different counts do not themselves indicate an error.

### 1.6 Additional resource with a different purpose

[Peng et al. (2023), Assessment of Stoichiometric Autocatalysis across Element Groups](https://doi.org/10.1021/jacs.3c07041) assembles comproportionation-based candidate cycles across many elements. It may provide relatively small modules for condition-aware modeling and strong abiotic negative controls. Its abstract emphasizes that spatial/temporal separation can be essential. Reading: abstract and introductory material only; no independent audit of its catalogue. This is a secondary priority behind the directly reproducible SDAS dataset.

## 2. Data actually obtained

Downloaded directly from the PLOS supplementary-file endpoint on 2026-11-30:

| Supplement | Included file or retrieval record | Purpose |
| --- | --- | --- |
| S1 Table | `../analysis/fm002/sdas/raw/pcbi.1010498.s006.xlsx` | Abiotic reactions and stoichiometry |
| S3 Table | `../analysis/fm002/sdas/raw/pcbi.1010498.s008.xlsx` | Published first-tier singleton-seed screen |
| S5 Table | `../analysis/fm002/sdas/raw/pcbi.1010498.s010.xlsx` | Forty published autocatalytic flux witnesses |
| S8 Table | `../analysis/fm002/sdas/raw/pcbi.1010498.s013.xlsx` | Published second-tier singleton-seed screen |
| S9 Table | `../analysis/fm002/sdas/raw/pcbi.1010498.s014.xlsx` | Second-tier reaction set |
| S1 Python Script | ZIP not bundled; URL and hash in `../analysis/fm002/sdas/manifest.json` | Machine-readable reaction table and closure code; factual input included separately as `Abiotic_AdamFormose.txt` |
| S2 Python Script | ZIP not bundled; URL and hash in `../analysis/fm002/sdas/manifest.json` | LP code, inspected but not executed |

Exact download URLs, byte sizes and SHA-256 hashes are in `../analysis/fm002/sdas/manifest.json`. That manifest records all seven supplements inspected during research; the five XLSX files and the factual reaction table extracted from S027 are bundled. The download/OOXML extraction code is `../analysis/fm002/sdas/fetch_and_inspect.py`; its default verification and `--extract` mode run offline. It does not modify source workbooks. Independent analysis is in `../analysis/fm002/sdas/audit_sdas.py`; outputs and per-reaction certificates are in `../analysis/fm002/sdas/results.json`. All essential calculation/extraction code uses the Python standard library. Original authors' code was inspected separately and was not used as the calculation implementation.

The S1 spreadsheet has eight columns: serial, reaction category, reaction ID, reactant names and coefficients, product names and coefficients, note. There are no temperature, pH, concentration, rate, solvent or phase-condition columns. This is an observation about this supplement, not a claim that the underlying experiments lacked these data. The code's text input labels its rate column `Dummy_rate_const`; all 717 entries equal 0.01. They must not be interpreted as measured kinetics.

## 3. Independent computational results

### 3.1 Topological and stoichiometric reproduction

Our parser found **717 directional reactions and 277 named entities**, matching the published counts. The spreadsheet stoichiometry matches the S1 Python archive's text reaction table exactly.

The food set is the authors' five entities `{H2, CH4, NO, FeS2, vVIS}`. Network expansion was implemented with true reactant hyperedges: all reactant species must already be available. It does not replace a multireactant reaction by independent pairwise edges.

| Initial availability | Total species | New species relative to preceding tier | Accessible reactions |
| --- | ---: | ---: | ---: |
| Five food entities | 5 | 0 | 0 |
| Food plus OH | 96 | 91 | 220 |
| First-tier closure plus glycolaldehyde, `C2H4O2` | 110 | 14 | 255, hence 35 new |

The second-tier additional reaction set is exactly the 35-reaction list in S9. Each of the 12 published supported first-tier seeds produces the same first-tier closure; all 13 supported second-tier seeds produce the same second-tier closure. These checks reproduce **closure**, not the LP classification for every negative candidate seed.

We independently multiplied all 40 published S5B integer flux vectors by the reaction stoichiometry. Every vector gives strictly positive net production for every involved internal species, excluding the five foods. The table contains ten 10-reaction witnesses and thirty 11-reaction witnesses. We did **not** recompute the optimization establishing minimum cardinality or exhaustive enumeration.

All ten reactions in S5A balance elements under the explicit molecular formulas. A conservative formula-only screen can fully parse 436 of 717 reactions, and all 436 balance. The remaining 281 are omitted from this check because their naming includes charged, excited, nuclear, group or other special notation. No claim of full charge, energy or all-dataset mass validation follows from this subset result.

### 3.2 Dependence on a deliberately omitted slow reaction

As an explicitly labeled sensitivity analysis, we add the missing edge:

`2 H2CO -> C2H4O2`.

Starting from the first-tier closure without adding any second-tier seed now reaches **exactly the same 14 additional species** and all 35 original second-tier reactions, plus the one added reaction. The second-tier external-seed requirement disappears from the graph.

This is not a claim that dimerization is fast or geochemically effective. It shows why a binary topology cannot distinguish a forbidden reaction from an extremely slow reaction. The relevant quantity becomes the first-arrival rate of a viable seed under specified conditions, followed by its establishment probability. A slow route may be negligible on laboratory timescales and relevant over long exposures, or may be defeated completely by competing losses; these alternatives need kinetics.

### 3.3 Dependence on the energy supply

Adding `vUV` to the original five foods, with no external chemical seed and no added reaction, produces a closure of **162 species and 428 reactions**. It contains the entire published first tier but not the entire second tier. This is another topological sensitivity experiment. No UV flux or wavelength-dependent rate was specified, and the graph result does not establish concentrations, persistence or natural feasibility. It shows that the first tier's seed dependence is relative to the chosen energy/food boundary.

## 4. New conditional result: the published first tier cannot linearly invade from zero under mass action with losses

This section is our derivation from the supplied reaction table, not a claim attributed to the authors.

### 4.1 Assumptions

1. The five food entities remain fixed at positive concentrations or fixed effective activity; photon availability is folded into effective reaction constants.
2. The 91 remaining species in the first-tier closure are dynamical variables.
3. Every listed directional reaction follows elementary or effective mass-action kinetics with finite nonnegative constants.
4. There are no unlisted source reactions, outside influxes of internal species, or additional energy channels.
5. Each internal species has a positive first-order removal rate, representing dilution and/or degradation.

These assumptions are a specific dynamical interpretation of the network. They are not supplied experimental measurements. Especially, radicals, heterogeneous phases and radiation chemistry need more careful kinetic models before physical claims can be made.

### 4.2 Exactly what the program finds

Of the 220 first-tier reactions:

- **36** have exactly one internal reactant molecule and contribute to the Jacobian at zero internal concentrations.
- **184** require two or more internal reactant copies and have zero first derivative at zero.
- **0** are basal production reactions involving food alone.

The 36 linear channels form **88 strongly connected components** among 91 internal species. The only components with more than one species are `{H,HNO}`, `{OH,HNO2}` and `{O,NO2}`. No linear channel produces more than one member of its own strongly connected component per single internal reactant consumed.

`results.json` records every linear channel, its internal products, all component memberships and the exact integer coefficient contributing to each diagonal block's column sum. The maximum such coefficient is zero. Catalysts present on both reaction sides are counted on both sides; they are not silently removed from the reaction order.

### 4.3 Proof

Near zero, write the deterministic dynamics as

\[
\dot x = (M-D)x + O(\lVert x\rVert^2),
\]

where `M` is the mass-action Jacobian without removal and `D=diag(d_i)` with each `d_i>0`. The zero state is an exact equilibrium because there are no food-only source channels.

The off-diagonal entries of `M` are nonnegative. Ordering species by strongly connected components makes `M` block triangular, so its spectrum is the union of the spectra of its diagonal blocks. Consider one such block. Each contributing reaction consumes exactly one internal molecule and returns at most one molecule to that same block. Its block-column-sum contribution is therefore `k_eff * (n_returned - 1) <= 0`. Summing reactions preserves the inequality. Products in downstream components do not change diagonal-block eigenvalues.

After subtracting positive removal, every diagonal block has column sums at most `-min_i(d_i)<0`. Gershgorin's theorem applied to the transposed block, or the induced one-norm bound, places all eigenvalues strictly in the left half-plane. Therefore the zero state is locally asymptotically stable. This holds for any finite positive effective rate constants, without fitting them.

Consequently, the existence of the positive stoichiometric flux witnesses does not imply that an arbitrarily dilute perturbation will amplify. A finite-amplitude excursion, basal forcing, an expanded food/energy set, or a different physical organization is necessary to escape this local obstruction. We have not shown that any such change is sufficient.

### 4.4 Verification and limits

The independent program correctly rejects the no-growth certificate for `F+X -> 2X` and for a two-step linear amplification cycle `F+X -> Y; Y -> 2X`. It accepts the nonamplifying cycle `X <-> Y`. A separate hyperedge test confirms that `A+B -> C` cannot run with A alone.

An additional NumPy 2.3.5 eigenvalue cross-check on the 91-by-91 matrix, using three illustrative pseudo-rate assignments, finds maximum real eigenvalue zero to floating-point tolerance without loss, and -0.2 with uniform loss 0.2. These assignments are **not measured kinetics**. The rate-independent certificate does not require NumPy or these numerical checks.

Local deterministic stability does **not** establish that one molecule can never start a finite-volume stochastic cascade. A single molecule has finite concentration in a finite compartment; rare trajectories and transient amplification may matter. It does not establish global extinction, exclude a distant stable positive state, determine a minimum seed dose, or rule out an alternative physical model. These remain open.

### 4.5 Water as a chemostatted solvent

The prescribed food set does not contain water. Because treating water as an initially absent internal species could be physically inappropriate for aqueous chemistry, we repeated the calculation with `H2O` added to the food set. This changes the baseline to six species and zero accessible reactions. An OH seed still gives the same 96-species, 220-reaction closure, but with **90** internal species. There are now **45** linear channels, **175** nonlinear channels and **85** strongly connected components. The nontrivial components are `{COO(-),COOH}`, `{H,HNO,HNO2,OH}` and `{NO2,O}`. Again no linear channel amplifies its own component, so the same loss-dependent local-stability certificate holds. The result therefore does not hinge solely on treating water as internal. Exact identifiers are preserved: the radical `OH` is not equated with hydroxide `OH(-)`.

Local stability allows transient increases in some species, and its basin can be parameter-dependent. We derive no universal minimum seed concentration.

## 5. Consequences for the branch

### 5.1 What to retain

The user's intuition can be formulated without requiring a modern genetic replicator at the beginning. A chemical state may prepare conditions for a new regenerative module. A later module can change which substrates are useful, alter loss or retention, or provide catalysts. Such changes can be real functional novelty even though the laws of chemistry and the allowed reaction rules are fixed.

### 5.2 What still requires a separate demonstration

An activated module is not automatically heredity. We must specify how two distinguishable organizations reproduce or reseed comparable environments, how their differences persist under material replacement, and how new variations change propagation. A finite set of attractors can support limited inherited variation; it does not by itself demonstrate an indefinitely expandable evolutionary repertoire. Increased molecular diversity and graph size do not settle either question.

The SDAS calculations support the existence of potentially regenerative organization in the curated reaction space. They do not supply the rate of generating its seed, its kinetic persistence, transmission fidelity, or an independent modern origin. Existing autocatalysis at an early stage is compatible with template replication arising later, but it would be misleading to describe every such model as entirely 'before replication' if replication is being used in the broad sense of self-amplification.

### 5.3 Two immediate theoretical priorities

**Priority A: initiation and establishment of a selected real module.** Use the independently verified first-tier/second-tier scaffold but replace binary presence by a small kinetic model. Treat basal glycolaldehyde production, side reactions, dilution, transient concentration and compartment exchange separately. The present local-stability certificate makes seed amplitude and basal forcing concrete variables to study. First seek compatible rates and conditions in the primary papers behind the few required reactions, not rates for every database edge.

**Priority B: transmission of a gained function.** Compare seeded and unseeded systems under the same later environment, then ask whether the newly maintained module changes a prespecified output and can be transmitted in aliquots or daughter compartments after controlling for simple material carryover. In a theoretical implementation, offspring formation, seeding and measurement need explicit rules rather than labels. Laboratory implications can remain proposals until the kinetic and causal models are coherent.

## 6. Search and reproducibility record

Primary queries included `Blokhuis Lacoste Nghe Universal motifs diversity autocatalytic systems 2020 PNAS full text 2013527117`, `Hordijk Steel Kauffman 2022 Life 1703 adjacent possible autocatalytic networks`, `autocatalytic network origin heredity self replication kinetic viability 2025 2026 Nghe Blokhuis`, `chemical reaction network autocatalysis stoichiometric kinetic accessibility seed initiation hysteresis 2024 2025`, and `ChemOrigins 2025 2026 prebiotic chemistry database conditions autocatalytic`.

The 2026 search also identified [Enumeration of Autocatalytic Subsystems in Large Chemical Reaction Networks](https://doi.org/10.1021/acs.jctc.5c01979). Only metadata/abstract were inspected; it is not used to establish our result. Its main showcase involves contemporary metabolic networks, so faster core enumeration would not solve missing prebiotic rate/condition information.

To verify the included workbooks, their cell extractions and all four FM-002 analyses without network access, run from the repository root:

```sh
python research/functional-memory/analysis/fm002/run_all.py
```

This checks captured results without overwriting them. To regenerate only the five SDAS JSON cell tables from the included original workbooks, still offline:

```sh
python research/functional-memory/analysis/fm002/sdas/fetch_and_inspect.py --extract
```

Running that extraction script without flags verifies the workbook hashes and existing cell tables without changing them. Its optional `--download` flag retrieves all seven original supplements, including the two unbundled code archives; it is not required for reproduction. `audit_sdas.py` can also be run directly to recalculate and overwrite its `results.json`. The exploratory NumPy eigenvalue cross-check was performed during research; the exact proof and repository reproduction do not require that optional numerical check.
