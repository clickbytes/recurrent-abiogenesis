# FM-001 — From chemical history to a candidate precursor of heredity

**2026-11-30. Theoretical working note; not a claim of observed abiogenesis.**

## 1. What changes and what does not

The original manuscript (§1.1, §1.4 and §27) asks whether new hereditary systems arise, and increasingly focuses on acquisition of replication competence. FM-001 asks whether *antecedent organisation* can make such a transition more likely. This extends the object of investigation without weakening the criterion for counting an origin. Non-template heredity is already possible in principle; the harder question is acquisition of transmission, not simply the absence of a genome.

Use separate descriptors, not ranked levels:

- H: causal history dependence under the same subsequent environment;
- N: renewal of a state during measured turnover of its constituent material;
- F: change in a pre-specified function, measured independently of mass or optical artefacts;
- C: intervention on an identified internal renewal dependency;
- T: transmission of distinguishable states to new units, with material carryover and common environmental attraction controlled;
- V: new transmitted variation and differential propagation;
- O: an origination event satisfying the parent project's independence, heredity and recency criteria.

H, N, F and C can be tested without defining offspring. T and V require units and transmission. O requires provenance. These dimensions need not form a single sequence, and loss of function or competence is possible. No inference from H alone to O is valid.

## 2. Nested, falsifiable claims

**H-M (precursor mechanism).** In a specified chemistry, history can establish different organisational states that persist during measured renewal and produce different pre-registered functional outputs, through a causally necessary internal feedback. This is compatible with ordinary chemical kinetics. A single positive example establishes possibility only.

**H-B (bridge).** In a specified ensemble of starting material and settings, a state satisfying H-M causally changes the probability of acquiring a *new* transmissible hereditary organisation relative to matched alternatives. It is not enough that the state lasts longer, accumulates more material, or already reproduces. A specific transition and the null must be fixed in advance.

**H-N (natural recurrence).** The relevant precursor-to-heredity transition occurs independently in a defined contemporary natural setting. This requires field or natural-sample evidence; neither H-M nor H-B in a model establishes it.

The term “functional” denotes a measurable output, not adaptation, fitness or progress. A new molecular species is not necessarily a new function; a new function is not necessarily a new system. The theoretical programme must not assume a process that it claims to derive.

## 3. First counterexample: bistable renewal without an explicit template or lineage

Consider a well-mixed open chemical pool of constant total material, normalised to one. Let x be the active fraction; the remainder is inactive. All material leaves at unit rate and is replaced by fresh inactive material. Inactive material can convert to active material through a background term b and a saturating-by-depletion cooperative positive feedback term g*x^2. The dimensionless phenomenological equation is

    dx/dt = (b + g*x^2)*(1-x) - x,   0 <= x <= 1.

The boundary derivatives point inward. The total pool stays constant; this is not a closed thermodynamic system. Conversion and feedback are stipulated, not derived from real molecular chemistry. Energy, detailed reaction stoichiometry and microscopic feasibility are not modelled. There is no explicit template-copying operation, reproduction of compartments, or population genealogy, although the feedback regenerates the active state.

Choose b = 1/14 and g = 250/63. The exact factorisation is

    dx/dt = -(250/63)*(x-1/10)*(x-3/10)*(x-3/5).

This choice intentionally constructs three fixed points; it is not fitted and does not estimate how frequent bistability is. The low (1/10) and high (3/5) states are stable; the middle (3/10) is unstable. Initial histories on opposite sides of the separatrix can persist under identical later parameters and total material. They need not have identical active composition: x is exactly the state carrying the difference.

Define an output J = (b + g*x^2)*(1-x), the active-material production flux. At equilibrium J = x. The high state therefore has six times the flux of the low state, but nothing in the model establishes that this flux increases fitness, survival of an autonomous unit or propensity to originate heredity.

Under ideal non-selective outflow, with no label returning and no isotopic effect, the fraction of originally present material is L(t) = exp(-t). This is a stipulated tracer law independent of state. After t = ln(1000), only 0.1% of the original material remains, while the two steady states still differ by 0.5 in active fraction.

Removing the feedback (g = 0) produces a unique equilibrium b/(1+b) = 1/15. The difference between the two histories relaxes as 0.5*exp(-(1+b)*t); at t = ln(1000) it is about 0.000305. Reinstating feedback need not recover the high state if the intervention crossed the separatrix. This is hysteresis, not evidence for a biological repair process.

All these statements are checked by [analysis/model.py](analysis/model.py) and the captured [output](analysis/results.txt). The numerical integration is a cross-check of the algebra, not a simulation of a particular laboratory system.

### What the counterexample costs us

History, material renewal, functional-output differences, and sensitivity to a feedback perturbation can coexist in a simple stipulated chemical model with no lineages and no mechanism for acquiring heredity. The conjunction is thus insufficient to establish life or the existence of a bridge to heredity. Calling the high state “life” would merely relabel bistability. The example is not evidence that H-B is impossible; it establishes that H-M does not imply H-B. The original hypothesis is neither established nor refuted by this result.

An instantaneous snapshot cannot in general identify the history that produced x. Conversely, conditioning on the complete present chemical state may erase a statistical association with past history while the memory is real and encoded in that state. Do not require unexplained non-Markovian dynamics or reject memory because ordinary chemistry explains it. The comparison is between explicit mechanisms and controls, not chemistry versus something nonchemical.

## 4. The decisive theoretical target: transition rather than resemblance

Specify an event R: the first demonstrable acquisition of a new self-propagating organisation with distinguishable transmissible variants, absent at the start above a stated detection floor. For the main thesis a further test of parentage and natural origin is required. Distinguish:
- the **occurrence of a chemical precursor**, its residence time, and its detection;
- the **first crossing** into R, counted once for an identified organisation or process;
- the **persistence or spread** of that organisation after R.

For a fixed setting, matched inputs and observation window T, define p_R(m,T) = P(R by T | intervention establishing state m). The causal contrast is Delta(T) = p_R(high,T) - p_R(low,T). It must not be estimated by comparing incomparable environments or selected survivors; initial pools, total exposure, detection, material carryover, and state-specific death must be modelled. If the high state merely lasts longer, report the residence-time contribution separately from changes in the transition hazard per unit at risk. Neither is known yet.

If a constant transition hazard k_R and loss hazard d apply independently, the cumulative probability of R before loss and time T is

    P_R(T) = k_R/(k_R+d) * (1-exp(-(k_R+d)*T)),

for k_R+d > 0, and zero when both are zero. This is an elementary competing-risk model, not an empirical estimate. It shows why greater persistence can increase the observed number of crossings without changing the intrinsic transition hazard. Conversely H-M can hold with k_R = 0. Do not insert k_R > 0 merely to force the desired result: a microscopic model of acquisition must identify which new reaction or coupled function supplies the transition.

Keep precursor formation rate, transmission acquisition rate and natural origination rate separate. A model can constrain a mechanism conditional on its parameters; only an appropriate sampling denominator and measured detection/survival can constrain the original rate per suitable litre-year. A lack of observed transitions does not establish exact zero.

## 5. Strong and weak null models

| Model | What it can explain | What would distinguish a stronger claim |
| --- | --- | --- |
| Passive carryover / slow relaxation | History dependence with old material; a long transient | Measured renewal and a difference exceeding the matched carryover model |
| Fixed bistable kinetics (FM-001) | History, renewal, state-dependent output, feedback perturbation | Evidence of acquiring transmissible variation or an explicit novel competence mechanism, rather than switching between pre-existing attractors |
| Environmental forcing and retention | Repeated state recreation by the apparatus, gradient or mineral | Common readout, matched input and controls for reservoir/adsorption and apparatus |
| Propagation of rare pre-existing units | Apparent origin and subsequent amplification | A tracked precursor, bounded initial seeding and genuinely new transmission route |
| Functional precursor with a bridge (H-B) | A change in the incidence of newly acquired heredity under matched inputs | Prospective comparison of first events, exposure, losses and initial states |

No finite set of positive precursor measurements proves open-ended evolution. A candidate may be useful even if all its possible states are limited. Adaptation is not an assumed direction.

## 6. Theory-first next iteration

Build a minimal reaction-network model with independently specified material turnover, state persistence and a mechanism by which a new coupled function could appear. Compare against (i) fixed topology, (ii) passive persistence, (iii) changes in topology that do not transmit and (iv) a genuine new transmission route. Avoid treating a preprogrammed copying step as an emergent result; state every allowed reaction and what is assumed. Require mass balance, explicit energy source, degradation and a sensitivity analysis over plausible ranges, rather than choosing a trajectory after seeing it. If no chemically justified transition can be constructed, retain the negative result.

Before applying a model to nature, compare it with the existing formose controls and recover missing metadata for one small, source-grounded reaction module from ChemOrigins. An edge in a database is not a rate constant or proof of a functioning cycle. This is a later empirical calibration task, not a condition for starting theoretical analysis.

## 7. Optional laboratory validation (conceptual, not a protocol)

A laboratory collaboration could compare matched chemical histories with a common subsequent environment, independently measure turnover and a predeclared function, and intervene selectively on the proposed renewal mechanism. A further test would track first acquisition and transmission of a variant, with initial seeds and contamination bounded. First establish which state and function are measured; use independent preparations as replicates and controls for material retention, input forcing and measurement artefact. The exact chemistry, parameters and safety review are decisions for the laboratory. No such experiment has been conducted by this branch.
