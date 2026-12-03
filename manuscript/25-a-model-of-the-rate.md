## 25. A model of the rate


Section 1.1 restates the question as a bound on *r(t)*, and Section 24.4 records that the paper supplies no model of what *r* depends on, so that *r* is a label rather than a quantity and the intermittent reading cannot be tested against any epoch. This section supplies the missing form. It is our own construction from published inputs, it contains no new data, and its purpose is to make the disagreement quantitative rather than to settle it.

### 25.1 The factorisation

Write the expected number of originations in a region over an interval as

*N = n · v · p · T*

where *n* is the number density of suitable microsites, *v* their mean volume, *p* the rate of origination per unit volume of suitable microsite, and *T* the interval. Then *r*, the rate per litre-year of the whole region, is *n · v · p*. The factorisation matters more than the arithmetic: it separates three quantities that the literature conflates and that have entirely different evidential standing.

| Factor | What is known | What is assumed |
| --- | --- | --- |
| *n · v*, the suitable fraction | Total fluid volumes are measured. The upper oceanic crust holds about 2.7 x 10^19 litres (Section 8.1) | Which fraction is suitable is unknown, and Section 8.1 already concedes that volume is not suitability. This is the factor that makes the scale argument symmetrical and therefore weak |
| *p*, the rate per suitable litre | Nothing. No experiment has produced an origination from a natural sample, so no value and no upper bound exists for any setting | Everything. All disagreement about whether life still arises is disagreement about *p* |
| *T* | Measured, for every epoch | Nothing |

The first consequence is deflationary and belongs here rather than in a critic's hands. The scale argument of Section 8.1 compares *v · T* for the planet with *v · T* for the laboratory and leaves *n* and *p* untouched. It therefore shows only that the laboratory record places no bound on *p*. It is an argument about ignorance, correctly stated, and nothing more.

### 25.2 The biosphere enters twice, with opposite signs

Section 8.3 argues that the biosphere both supplies the materials of a new beginning and consumes its products, and does not say which dominates. In the factorisation this is explicit. Let *p₀* be the rate in a setting with no life in it, and write

*p = p₀ · (1 + S) · (1 − C)*

where *S* is the enrichment of the setting by biological debris — free nucleotides, polymerases, vesicles, membranes, reducing equivalents — and *C* is the probability that a product is consumed, outcompeted or diluted before it propagates. Both lie between 0 and 1 except that *S* is unbounded above.

This is where the standard view and this paper actually differ, and the difference is now a number rather than a disposition. The standard view holds, in effect, that *C* approaches 1 wherever *S* is large, so the product *(1 + S)(1 − C)* is small everywhere: rich settings eat their products and empty settings have nothing to work with. Darwin's remark of 1871 is exactly this claim. This paper holds that the two factors do not track each other closely enough for the product to be small everywhere, and that the cell-free fraction of a debris-rich setting is the case where *S* is large and *C* is low, because what consumes a new replicator is cells and that fraction has none.

Three things follow that are worth more than the algebra.

**A limit on this parameterisation, from the audit of Supplement I.** The product is measurable in principle and the factors are not separable from it. If a graded series yields R = p/p₀, then C = 1 − R/(1+S), so **every value of S has a C consistent with the same measurement**; separating them needs both stages observed on the same unit against a stated reference. Worse for the form of the equation: **if p₀ is identically zero, no finite S describes a route that exists only because the biosphere does** — and that is precisely the route S2 proposes, a replicator assembled from biological debris that could not assemble without it. The multiplicative form therefore cannot represent the paper's own central claim, and version 2.6 records this as a defect in the model rather than patching it. What the form does support is a bound on the product, which is still the quantity the dispute turns on.

**The dispute is empirical and the measurement is specified.** A graded series of settings, from sterile brine through hot sediment to biofilm, searched with one detector, traces the product *(1 + S)(1 − C)* as a function of biological density. The shape of that curve is the answer.

~~**The factors now have measured values, for the first time in this paper.**~~ **The factors now have values from published measurements, three of them qualified below (corrected in version 5.202, task T-0170).** For supply: dissolved ATP in the upper ocean around 138 pM in summer and 57 pM in winter at one station, with a pool turnover of one to two days; free nucleosides in reef waters in the tens of picomolar; extracellular ATP in a granular biofilm at 0.48 µM, three orders of magnitude above seawater; dissolved RNA at 51 µg per litre in a bay and 54 to 193 µg per litre in the porewater of its sediment; cell-free ribosomal RNA at about 2 x 10^5 copies per millilitre in the euphotic zone; membrane vesicles at about 6 x 10^9 per litre in coastal water. For loss: extracellular DNA turning over in 29 to 93 days in sediment and under half a day in the water above it; environmental DNA with a signal half-life near 26 hours; added double-stranded RNA in soil with a half-life of 15 to 28 hours by chemical and biological readout alike.

**What those concentrations do not yet say (added in version 5.202, task T-0204).** The extension reactions of `rnatemplated2025` ran, by the reading of the verification audit (`sources/audit/verification-2026-11-30.md`, a secondary reading of the paper), at 1 mM of each nucleotide in the test with DNA present and at 4 mM in the RNA-only assays. The highest concentration of free ATP outside cells held here is 0.48 micromolar in a granular biofilm, three to four orders of magnitude lower, and in the upper ocean it is 138 picomolar, about seven. Whether any polymerase extends anything at those concentrations is not in the records. The claim that debris outside cells is where the second step (S2) can happen therefore rests on a number that the measured factors above do not supply; what concentration the enzyme needs is a new task, T-0329.

~~One of those measurements is a direct observation of the coupling this section is about. The same ribosomal marker, followed in natural water, in a tenth of that water and in artificial water, decayed with half-lives of 5.72, 18.71 and 30.70 hours — loss slows as biological density falls, by a factor of five across the series. That is the *C* side of the curve, measured, with one detector, across a gradient. Nobody has measured the other side on the same gradient, and the sign of the product is still unknown.~~

**What the three qualified figures are (version 5.202, from the comparison of version 5.35, N-01, N-03 and N-04 of `manuscript/NUMBERS.json`).** The 138 and 57 picomolar of dissolved ATP are this paper's audit's arithmetic and not figures of the source: the source gives pools of 13.8 and 5.7 micromoles per square metre in the upper 100 metres, and the audit divided them by the thickness of the layer. The tens of picomolar of free nucleosides hold for one nucleoside, adenosine (23.9 to 58.4 pM at the surface and 28.6 to 70.3 pM at reef depth); the others are lower (inosine 3.44 to 13.0 pM at reef depth, thymidine 0 to 16.7, xanthosine 0 to 6.33, guanosine 0 to 39.0) and a zero in a table that includes non-detections is not proof of absence. The 0.48 micromolar of extracellular ATP is the figure of a reactor for the biological removal of phosphorus, with sludge inoculated with microbes, and the audit says the source sets no value for a natural marine biofilm; three orders of magnitude above seawater is this paper's own comparison with the derived 138 picomolar (0.48 micromolar is about 3,500 times that). The source of the first two was read by the audit in full and is not held here.

**Correction, 1 December 2026.** Endo et al. added purified ribosomes to 50% natural seawater, 1% natural seawater and artificial seawater. Under the same light and temperature conditions, the extracellular ribosomal marker had fitted half-lives of 5.72 h in 50% natural seawater, 18.71 h in 1% natural seawater and 30.70 h in artificial seawater. Dilution changes the chemical matrix as well as microbial abundance. This measures a gradient in marker loss. The contribution of consumption and the supply of functional material on this gradient remain unresolved. [Endo et al., Table 1](https://doi.org/10.1111/1462-2920.70164)

**And the cell-free fraction is not established as a low-loss setting.** The paper has treated sub-0.22-micrometre filtrate as the place where nothing eats a newcomer. Filtrate retains active enzymes, one experiment found the marker persisting at least ten days in it, and the artificial control water still contained some 3.65 x 10^2 cells per millilitre. The matched comparison that would settle it — whole water against filtrate, scored for loss of a replicator before propagation — has not been done. If it falls monotonically with density, Darwin was right; if it peaks at intermediate density, this paper's reading of Section 8.3 is right; if it is flat, both are wrong. This is question Q9, and version 2.2 adds that it is the only question in the paper whose answer discriminates between the two views *regardless of which way it comes out*.

**A structural defect in this parameterisation, found in version 4.0 and not yet repaired.** Writing the biosphere-assisted rate as *p₀(1 + S)(1 − C)* makes it a multiple of the biosphere-free rate. So **if *p₀* is zero, the assisted rate is zero whatever *S* is** — and the paper then cannot express the possibility it exists to examine: that the remnants of an existing biosphere make origins possible which bare chemistry cannot reach. The formula forbids S2 wherever S3 fails, by its algebra and not by any evidence. A repair means an additive term that does not vanish with *p₀*, which is a reformulation and so a decision; D-0020 records the defect and declines to make the repair in the same version that found it.

~~**S3 and S2 are the same formula with different values.** Strength S3 asks about *p₀*; strength S2 asks about *p₀(1 + S)(1 − C)* with *S* large. They are not two claims of different boldness but one quantity evaluated in two settings.~~ **Withdrawn in version 4.0 for the reason in the paragraph above:** that identity is a property of the formula and is exactly its defect. Until the model is repaired, S2 and S3 are to be read as separate claims with separate rates, and every bound in the table below as a bound on S3 alone.

**Intermittency gets a mechanism.** *r* falls to zero if any factor does. *n · v* can fall to zero when a setting disappears; *C* can approach 1 when the biosphere becomes dense and ubiquitous; *S* can fall when productivity collapses. So a gap requires no special event, and the four readings of Section 1.1 correspond to four histories of these factors rather than to four metaphysical positions.

### 25.3 What the model forbids

A model that permits everything is worth nothing, so this one is stated with its prohibitions.

1. **It forbids the scale argument as support.** With *n* and *p* unknown, no volume comparison can raise the probability of origination. Clue 5.1 is therefore downgraded from the paper's own argument to a statement about the laboratory record, and version 2.2 makes that explicit.
2. **It forbids reading a null result as a bound on *p* without the suitable fraction.** A negative search in a setting bounds *p* only for that setting, and only above the detection floor. The commitment in Section 20.5, that a negative result would make S2 disfavoured, is retained but narrowed: it bounds *p* in cell-free debris, which is the one setting the paper names.
3. **It forbids the claim that an empty niche is a favourable niche.** *C* near zero is worthless if *S* is also near zero, which is exactly the situation in the sterile brines of Section 20.6. The paper has used those pools as a setting where nothing would eat a newcomer without noting that nothing would feed one either.
4. **It forbids treating the Bayesian argument of Section 2.5 as bearing on the present.** That calculation estimates *p₀* on a sterile planet. It says nothing about *(1 + S)(1 − C)*, and the paper has already conceded this in words; the model shows why no amount of strengthening the calculation would change it.

### 25.4 Bounds per epoch, honestly empty

The point of a rate is that it can be bounded in each epoch, and the table below is what the literature currently supports. It is mostly empty, and the emptiness is the result.

| Epoch | *n · v* | *(1 + S)(1 − C)* | Bound on *r* |
| --- | --- | --- | --- |
| Before about 4.2 Ga | Large; no life to occupy it | 1 by definition | None, and the Bayesian argument of Section 2.5 favours *p₀* being high |
| 4.2 Ga to the oxygenation of the surface | Unknown | Unknown; a sparse biosphere, so *C* presumably below the present value | None |
| Oxygenated Earth to the present | Unknown | Unknown; *S* at its maximum and *C* at its maximum | 95 percent bound of about 3 over the effective exposure, which for most classes of possible life is near zero (Section 9.1) |
| The present, in the cell-free fraction | Measurable with existing methods | Measurable with existing methods | None. Section 20 would supply the first |

Not one cell of this table contains a number that constrains the hypothesis. That is the strongest statement this paper can make in its own favour and the weakest kind of statement there is: the question has not been closed because it has not been asked quantitatively. Section 22 lists what would fill the last row, and nothing in the paper would fill the rows above it.
