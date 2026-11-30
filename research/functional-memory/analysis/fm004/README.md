# FM-004 model: events, opportunities, detection, and losses

2026-11-30. This is a theoretical extension of FM-001/002 and the incoming audit, not a fit to empirical concentrations or natural populations.

Reproduce with Node.js (no dependencies):

    node research/functional-memory/analysis/fm004/model.js

[Captured output](results.json) was produced by executing the same JavaScript function in a V8 runtime: 11 analytic consistency assertions and a Monte Carlo comparison (50,000 independent opportunity histories, fixed pseudo-random seed 20261130). The standalone command wrapper was not separately executed with Node. The Monte Carlo checks the conditional no-event formula against random gate paths; it is not an independent chemical simulation. No FM-002 programs or main manuscript build were rerun in this turn.

## A. Already competent, observed parents

Let R be the rate of forming a new verified unit per at-risk parent per favourable day. Do not equate this with the parent project's origination rate r(t) per litre-year. Let a_i(t) indicate that a tracked parent i is present and at risk, g_i(t) indicate a predeclared favourable condition, and q_i(t) be the calibrated probability of detecting and correctly assigning a copy event in the observation scheme. The latter includes any delay, persistence until sampling, assay sensitivity and identity requirement that the detection scheme models. With independent conditional Poisson copy events and independently thinned detection,

    E = sum_i integral a_i(t)*g_i(t)*q_i(t) dt
    P(0 | R,E) = exp(-R*E).

For known E>0, no observed events gives an exact one-sided 95% upper limit -ln(0.05)/E under this model. If E is zero or its lower bound is zero, there is no finite robust upper limit on the favourable-window rate. This says nothing about untested environments. If events depend on age, refractory periods, copying changes the parent, descendants are included, or detection is correlated, use an explicit alternative model, not the Poisson formula.

Synthetic example: 100 persistent parents, 30 days, R=0.01 per favourable parent-day, q=.8.

| Known favourable fraction | E (effective parent-days) | P(0) | 95% upper R (if 0 events) | Days for 95% power at stated R |
| --- | ---: | ---: | ---: | ---: |
| 1 | 2400 | 3.78e-11 | .001248 | 3.745 |
| .1 | 240 | .090718 | .012482 | 37.447 |
| .01 | 24 | .786628 | .124822 | 374.467 |
| 0 | 0 | 1 | not bounded | not bounded |

Power is 1-P(0) for this fully specified positive alternative, not a posterior probability of existence. The known-window example assumes equal exposure every tracked unit; use actual favourable unit-time when available.

## B. A common environmental opportunity can defeat large samples

For stochastic exposure X, P(0)=E[exp(-R X)] (expectation over gate histories), not exp(-R E[X]). By convexity the first is at least the second. More units within one environment do not necessarily supply more independent opportunity histories.

As a limiting example, suppose an environment is favourable for the entire 30-day observation with probability .1 and unfavourable otherwise. Same expected favourable fraction .1. If all 100 parents share the gate, P(0)=.9+.1*exp(-24), approximately .9; if each has an independent gate it is (.9+.1*exp(-.24))^100=.115693. The deterministic fraction case was .090718. If 90% of experiments have no opportunity, the shared-gate probability of a negative result cannot fall below .9 merely by adding more parents to each experiment.

For a more realistic illustrative gate switching off -> on at alpha and on -> off at beta, start with stationary favourable fraction f=alpha/(alpha+beta). Hold the tracked population fixed; no death in this calculation. Write the row vector of no-detection probabilities by environment state. It evolves with killed generator

    Q = [[-alpha, alpha],
         [beta, -beta-h]]

where h=N*R*q is the total detectable copy hazard when all parents share the on state. The initial vector is (1-f,f); P0 is its propagated sum. The two eigenvalues solve u^2+(alpha+beta+h)*u+alpha*h=0; use the initial sum 1 and derivative -f*h to determine their weights. Independent gates use h=R*q for one parent, then raise its P0 to N. The code evaluates both exactly. For shared alpha=.01/day, beta=.09/day, P0=.702366 versus .101631 for independent gates. Monte Carlo returns .70488 (35244/50000; binomial standard error .002045 at analytic P0). With these parameters, zero-opportunity probability .9*exp(-.01*30) is .6667, even before accounting for chance of no event during the open period. This floor can persist even at very large R or N. Independent environmental runs, known window coverage, and calibrated q are more valuable than increasing image counts in a single shared bath. The numbers are illustrative only.

## C. A first established seed is a different event

Let seeds arrive independently at Poisson rate lambda(t) per setting-time; each unestablished seed can undergo its FIRST specified successful regeneration at k(t) or be lost at d(t). Each such first event is detected with probability q(t); the model stops that seed's risk at its first event whether detected or not. It does not count descendants. For known environmental schedule, mean live unestablished seeds n obeys

    dn/dt = lambda - (k+d)n
    M(T) = integral q(t)*k(t)*n(t) dt.

For initially empty setting and independent Poisson arrivals, observed first events are Poisson with mean M. P(0)=exp(-M). With nonempty deterministic initial seeds multiply by their separate no-detection probabilities, not by exp(-their expected count); a Poisson initial pool is a different assumption. For constant rates and q=1 recover incoming M=lambda*k/(k+d)*[T-(1-exp(-(k+d)*T))/(k+d)]. An ideal positive-time curve with positive rates identifies lambda*k and k+d, not lambda,k,d separately; with unknown constant q it identifies q*lambda*k and k+d. The endpoint must be fixed; a successful regeneration is not automatically full propagation, heredity or independent origin.

For exactly one counted added seed, F(T)=integral q*k*exp(-integral(k+d)) dt. Under independence, no environmental effect of seeding, and equivalent seeds, S1/S0=1-F. With q=1 and lambda,k,d=(1,1,2) vs (.5,2,1), at T=1 both unseeded P(positive)=.203680; F=.316738 vs .633475; total seeded positives .455904 vs .708129. S1/S0 only isolates the detectable endpoint success of the added seed. Seed perturbation, correlated shared gates and altered substrate availability invalidate the unqualified ratio. Compare within known gate histories or model joint dependence; do not divide marginal mixtures as if independent.

## D. Timing is not only the fraction of opportunity

Synthetic 30 days with a known favourable 3-day window, k=.5/day when open and zero otherwise, lambda=.1 seed/setting/day throughout, d=.05/day, q=.8. All else matched. If the window is at the start, unseeded P(positive)=.105370; if at the end, .625396. Seeds accumulate before the late window despite loss. A single added seed at time zero instead has detectable success .587600 early versus .152330 late.

For an already-competent parent copying at rate .01 per favourable day and dying at .05/day, the probability of at least one detected event before loss is .022028 early versus .005711 late; an immortal parent instead has the same P0=.976286 for both orders. Here recurrent copy events are independently thinned, death terminates future opportunities, unobserved copies do not alter the tracked parent or add counted offspring. These are separate processes, not different estimates of one parameter. If loss is measured and risk intervals known, condition on observed at-risk exposure; if loss is unobserved, use the competing process.

## E. Boundaries

The models establish possibility of missed events and a design to distinguish parameters; they do not establish that the putative precursors exist or that origins are frequent. No empirical lambda, k, d, R, gate frequency or q is available for K01. Do not use DLS relative units as parents or DHA concentration as a seed count. Do not translate any of these results to an origination rate in nature. Recheck inference if the candidate is a distributed chemical patch rather than a countable unit. Parameter values are deliberately chosen examples, not fitted or claimed plausible in a specific natural setting.

The output also records arithmetic on the incoming audit's DHA values and sensitivity of the FM-002 branching thresholds to b/a. These are labelled separate from the theoretical detection calculations.
