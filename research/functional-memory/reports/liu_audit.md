# FM-002 — What a rare chemical seed can and cannot establish

**Research date:** 2026-11-30.  
**Status:** independent theoretical reanalysis and source-code audit.  
**Primary paper:** Yu Liu and David J. T. Sumpter (2018), *Mathematical modeling reveals spontaneous emergence of self-replication in chemical reaction systems*, DOI [10.1074/jbc.RA118.003795](https://doi.org/10.1074/jbc.RA118.003795).  
**Executable analysis:** [liu_reanalysis.py](../analysis/fm002/liu_reanalysis.py); machine-readable results: [liu_results.json](../analysis/fm002/liu_results.json).

## Decision supported by this investigation

The useful research target is a conjunction of three events: **appearance of a seed, establishment of a renewing population, and preservation of a distinguishable inherited organization**. A favorable result for the first two does not supply the third. It also does not show that functional memory caused either event.

The calculations below provide an explicit reason to keep those distinctions. A molecule can appear and even produce a substantial transient population in a model that ultimately loses every lineage. Moreover, increasing the number of synthetic steps can make establishment harder. Chemical complexity therefore cannot be used as a surrogate for progress toward life.

This develops the existing branch's question about acquisition of new competence. It does not redefine chemical growth as life or raise the evidence grade for natural recurrent abiogenesis.

## 1. Sources actually inspected

| Source | Version and access | Reading level |
| --- | --- | --- |
| Main article | Author institutional PDF, [Glasgow deposit](https://eprints.gla.ac.uk/192795/1/192795.pdf); also Europe PMC full-text XML for PMC6295724 | Complete main text and equations, figure captions, Table 1, and visually checked Table 2 |
| Author code | [GitHub](https://github.com/yuernestliu/Self-replication-simulator), commit `0cbebf18e3d632a5d5349bf270b32e8f7abdec1a`; tree `004971b97006634a9abe9aa6be6f2272e74c839c` | Archive inventoried; core simulation, energy/rate, resource, classification and scenario files statically inspected; no MATLAB execution |
| Supplement S1–S10 | Exact filename identified in article XML: `supp_RA118.003795_137897_2_supp_213015_pfzm5m.pdf` | Availability metadata only at time of this report; full text not obtained |

Archive SHA-256: `85ff81669dabab9f91fb1601c6c9bf1f6724d1c73e3132a2fe95ffa9876c8f35`. Individual file hashes are in the JSON. The archive contains no license file; the new analysis does not incorporate its source code.

Access limitations are recorded rather than treated as scientific absence. The PMC main page returned a browser check, but the author-deposited PDF and Europe PMC XML were obtained. Supplement attempts used the PMC article and instance `/bin/` URLs, the linked filename on Europe PMC, the Europe PMC `supplementaryFiles` endpoint, a CDN path reconstructed from the XML identifier, and the legacy/publisher routes. They returned HTML checks, 403, 404, timeouts or 503. This is not evidence that the supplement does not exist.

### Compact source description

The paper uses integer-labeled molecular species, reversible addition/cleavage reactions, stipulated formation energies and activation barriers, an ideal-gas kinetic setting, and replenished food. Its illustrative formose cycle is `1+2→3; 1+3→4; 4→2+2`. Figure 2 starts with one molecule of species 2. A separate multistage example uses rare reactions to activate networks already specified in its reaction set. The larger autocatalytic cycle has twelve additions followed by cleavage. No sequence variants or compartment genealogies are simulated. Table 1 enumerates artificial reaction universes; its self-driven category includes systems that are not self-replicating. The public archive supplies two scenario files and randomly samples energies unless manually overridden.

These facts support an existence-mechanism investigation. They are not a calibrated frequency estimate for chemical pathways in Earth's environments.

## 2. Independent reproduction: seeded amplification works

The new standard-library Python implementation uses the main paper's Figure 2 formation energies, in kJ/mol:

\[
(G_1^\circ,G_2^\circ,G_3^\circ,G_4^\circ)=(220,-760,-970,-1160).
\]

The implementation contains all eight directed mass-conserving reactions for the four-species universe, including the slow `1+1→2` initiation. It refreshes every propensity after each event, clamps food in both directions, and uses the finite-number pair factor `N(N−1)` for identical reactants. This retains the large-number coefficient convention of the paper's `N²` equation. Using `N(N−1)/2` with an unchanged coefficient would adopt a different convention; a universal factor-of-two error is not asserted.

**This is an independent reimplementation, not a run of the archived MATLAB program.**

There were **32 replicates**, with fixed random seeds 20261130–20261161, beginning with one species-2 molecule and running to the stipulated model time `2×10⁻⁷ s`. Across them, **693,295 elementary events** occurred. Every event was checked for integer-mass conservation, nonnegative counts, and consistency of reactor mass with net food import.

| Model time, seconds | Mean species-2 count | Median species-2 count |
| ---: | ---: | ---: |
| 0 | 1 | 1 |
| 2.5 × 10⁻⁸ | 1.59375 | 1.5 |
| 5 × 10⁻⁸ | 3.78125 | 3 |
| 1 × 10⁻⁷ | 39.21875 | 30 |
| 1.5 × 10⁻⁷ | 389.96875 | 279 |
| 2 × 10⁻⁷ | 3701.625 | 2725.5 |

The final 10th–90th percentile interval was 1432.5–6897.9 molecules. The standard error of the final mean across these 32 model replicates was approximately 453.77. This spread is stochastic simulation variability, not uncertainty about a measured environmental process.

The appropriate reproduction claim is **qualitative seeded amplification under the published energy choices**. We did not digitize Figure 2, fit a trajectory to it, or reproduce its random draw. The physical seconds are consequences of stipulated activation barriers and prefactors; they are not a measured formose timescale.

When the initial seed is absent and the initiation reaction is disabled, the zero-intermediate state remains exactly invariant. Self-amplification cannot create its own first seed in that reduced reaction set. Enabling the slow initiation supplies a separate first-event process.

## 3. The initiation bottleneck is separate from amplification

With the stipulated food and solvent counts, the paper's equation gives a mean wait of **53,262.326 seconds, or 14.795 hours**, for the first `1+1→2` event at a 100 kJ/mol barrier. The finite-pair correction gives **53,315.642 seconds**. The event probability during the Figure 2 amplification window is approximately `3.75×10⁻¹²` before any seed has been supplied.

These quantities describe a deliberately specified artificial reactor. They do not estimate an origin rate in nature. Their purpose is to show how strongly an apparently immediate seeded result can depend on an unobserved initiation step.

| Stipulated initiation barrier, kJ/mol | Mean wait from the paper's equation |
| ---: | ---: |
| 80 | 16.694 s |
| 90 | 942.964 s |
| 100 | 53,262.326 s |
| 110 | 3,008,464.737 s |
| 120 | 169,929,868.957 s |

A 20,000-draw check of the exact exponential waiting-time distribution gave a mean of 53,452.746 seconds, with a sample standard error of 377.346 seconds, against the finite-pair prediction of 53,315.642 seconds. We sampled the first-event distribution directly; we did not simulate billions of rejected fast events.

The rate-constant ratio between the stipulated 10 and 100 kJ/mol barriers is approximately **5.852 × 10¹⁵**. Consequently, uncertainty over a barrier cannot be replaced by an impressive-looking growth curve after a seed is supplied.

## 4. New derivation: establishment requires completing a cycle before loss

This section analyzes a separate, explicitly reduced model. Food concentration is effectively constant; lineages do not interact; each molecular intermediate can be removed or degraded at rate `d`. There are `m` successive addition steps, each at effective rate `a`, followed by cleavage at rate `b`. A completed cycle creates two copies of its starting chemical species. No sequence or compositional variants are introduced.

The probability of completing one cycle before losing the lineage is

\[
p=\left(\frac{a}{a+d}\right)^m\frac{b}{b+d}.
\]

At the level of complete cycles, the offspring count is zero with probability `1−p` and two with probability `p`. Its extinction probability satisfies

\[
q=1-p+pq^2.
\]

Choosing the smallest root in `[0,1]` gives the establishment probability in the infinite-bath branching approximation:

\[
P_{\mathrm{est}}=\max\left(0,2-\frac{1}{p}\right).
\]

The threshold is **`2p>1`**. A cycle present in a reaction graph can therefore fail to establish dynamically. A rare successful collision and a growing genealogy are different events.

For the three-step formose core, an additional leak `s` from the first intermediate yields

\[
(r+a+s+d)(r+a+d)(r+b+d)=2a^2b,
\]

where `r` is the leading population growth exponent. This relation gives exactly the same threshold as the offspring calculation. Independent numerical checks verified that adding uniform loss shifts the leading exponent by `−d`.

### Longer cycles have a narrower establishment window in this model

Using `b/a = 1001.001`, corresponding to the initially dilute paper-parameter setting:

| Cycle | Critical `d/a` |
| --- | ---: |
| Two additions, then cleavage | 0.413921259 |
| Twelve additions, then cleavage | 0.059457850 |

In the limit of rapid cleavage,

\[
\frac{d_{\mathrm{crit}}}{a}=2^{1/m}-1.
\]

The two thresholds tend to 0.414213562 and 0.059463094 respectively. Thus the larger cycle requires approximately seven times smaller relative loss in this comparison. This is not a theorem that larger molecules cannot evolve: it isolates a cost that protective compartments, faster chemistry, alternative pathways, or better retention would have to overcome.

| Uniform relative loss `d/a` | Establishment: two additions | Establishment: twelve additions |
| ---: | ---: | ---: |
| 0.05 | 0.897445 | 0.204054 |
| 0.10 | 0.789879 | 0 |
| 0.40 | 0.039217 | 0 |
| 0.45 | 0 | 0 |

These are exact probabilities within the stated branching approximation, not empirical frequencies and not estimates for unlimited time in the full population-dependent-volume model.

### A substantial transient population is not proof of establishment

Nine cases, each with 10,000 Monte Carlo runs, checked finite-frontier hitting probabilities for the exact zero-or-two-offspring process: **90,000 runs and 5,853,436 branch events**. All nine exact finite-frontier probabilities fell within their corresponding Wilson 95% intervals in this fixed-seed run.

At criticality, eventual survival probability is zero, but the probability of reaching an active frontier of 64 lineages before extinction is **`1/64 = 1.5625%`**. The two critical simulation cases gave 1.49% and 1.62%. Even a substantial transient amplification can therefore be a false positive if the declared readout is indefinite establishment.

The threshold-64 event is not relabeled as survival anywhere in the JSON. Its finite-event probability and the eventual extinction result are reported separately.

## 5. Amplification does not yet provide distinct inherited types

The reduced formose core with fixed food conditions is a linear irreducible population system. Its dominant positive eigenmode has normalized composition

\[
(x_2,x_3,x_4)=(0.585494074,\ 0.414092419,\ 0.000413507).
\]

We propagated three different initial states: one molecule of species 2, one of species 3, and one of species 4. By dimensionless time `a t=5`, the greatest total-variation distance from that composition was approximately **`3.49×10⁻⁷`**. At `a t=10`, it was approximately `2.50×10⁻¹³`.

This is a concrete limitation of this core: initial differences in molecular stage are erased as normalized compositions converge. One can call the repeated generation of species 2 replication in the chemical sense, but this calculation supplies no persistent alternatives whose relative propagation could constitute selection among inherited variants.

It does not exclude compositional heredity in other nonlinear networks. It shows why that property must be demonstrated separately rather than inferred from autocatalytic growth.

## 6. What the source-code audit changes

The following are static witnesses with explicit states and calculated propensities. They are not claims that the published figures are invalid; their combined numerical effect on those figures has not been measured.

1. **A guard for identical reactants is applied before deciding reaction direction.** For a valid `4→2+2` event with `N4=1` and `N2=1`, the guard rejects the event because its pair labels are equal. The independent implementation allows it. The corresponding effective cleavage propensity is changed from the low-barrier value to zero in that state. A check deliberately demanding agreement with the archived guard was observed to fail.
2. **Not all rates are refreshed when the total population changes.** A `2+2→4` event changes the common denominator but leaves the reactants of `1+3→4` untouched. The archive's partial refresh leaves the latter rate stale. The supplied one-event witness has a relative error of approximately `−9.99×10⁻⁷`; a cumulative-error magnitude is not inferred from that single event.
3. **Food replenishment does not implement complete clamping.** A `2→1+1` event produces food, but the archive does not remove those two food molecules. That event is negligible at the Figure 2 energy choices, so this general discrepancy is not automatically a material error for that figure.
4. **The distributed defaults do not fix the Figure 2 energies.** The archive defaults to the citric scenario and samples formation energies until the specified directions pass. The commented override must be replaced by explicit paper parameters for a controlled comparison. No Table 2 parameter file is present in this inspected archive.

The reproduction therefore separates the source paper's mathematical framework from the exact distributed implementation. Neither should silently stand in for the other.

## 7. Consequences for the functional-memory branch

### The positive result worth keeping

A network can convert a rare initiating event into rapid population growth without a sequence-copying template. A catalytic precursor pathway can also increase the supply of a later seed's building blocks. These are credible theoretical routes to a newly expressed chemical function under fixed physical laws.

Fixed physical laws and reaction rules do not invalidate emergence. The relevant limitation is more specific: if the complete favorable pathway is stipulated, its operation is conditional on that pathway's availability. The calculation does not tell us how frequently a chemically realistic environment supplies it.

### What has not been demonstrated

The investigated example does not establish that a pre-replication memory state generates a new hereditary organization. Its multistage illustration already contains an early autocatalytic module, and its later large module is pre-specified. It contains no explicit mechanism for inherited variant identity. Nor does it show a natural independent beginning in a modern environment.

A history-dependent pool might increase the initiation rate merely by storing more precursor or persisting longer. That remains a useful mechanism, but it must not be counted twice as a further intrinsic transition advantage. A discriminating analysis should compare the integrated collision exposure, for example `∫N6(N6−1)/(S+N) dt`, along with survival and active time.

### Revised event decomposition

For an independent rare-initiation approximation,

\[
h_{\mathrm{success}}(t)=h_{\mathrm{initiation}}(t)P_{\mathrm{est}}(t),
\qquad
P(R\le T)=1-\exp\left[-\int_0^T h_{\mathrm{success}}(t)\,dt\right].
\]

This expression remains conditional on a specified event and on negligible interactions between emerging lineages. It is not valid without modification when they compete, deplete food, or change their environment. A further gate is required if `R` is defined as acquisition of heritable variant transmission rather than chemical population establishment.

**Recommended next theoretical comparison:** choose one chemically documented candidate module, enumerate both productive and loss reactions under compatible conditions, then ask whether a pre-existing state changes (a) seed supply, (b) the cycle-completion/establishment probability, or (c) persistence of alternative transmitted compositions. These are separate effects with separate negative controls.

## Reproduction commands

From the repository root, reproduce the bundled calculations offline and compare with the captured results without overwriting them:

```sh
python research/functional-memory/analysis/fm002/run_all.py
```

To repeat the optional static audit after independently obtaining the pinned upstream archive, write its output to a new file:

```sh
python research/functional-memory/analysis/fm002/liu_reanalysis.py --source-dir PATH/TO/self-replication-simulator --output PATH/TO/NEW_liu_results.json
```

All stochastic seeds, reaction records, static witnesses, thresholds, replicate outcomes, and source hashes are retained in the output. The offline command preserves the previously captured static audit but does not repeat it. Omit `--source-dir` in the second command to repeat only the numerical analysis, with output still directed to a new file. No laboratory experiment, full MATLAB rerun, or natural origin-rate estimate was performed.
