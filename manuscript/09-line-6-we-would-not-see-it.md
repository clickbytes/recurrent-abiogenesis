## 9. Line 6: we would not see it


That no second form of life has been found is true. How much that weighs depends on what our methods could have found.

~~&#91;Figure not drawn: the matrix is the authors' judgement of 6 classes against 8 methods, and no record of its 48 cells exists in this document set\]~~

~~**Figure 4.** Detectability matrix. Dark cells: the method registers the class. Pale cells: partial signal, or a shape without identity. Empty cells: the method is blind. Our judgement, not a measurement.~~

**Figure 4 withdrawn in version 5.63, on the author's decision.** The matrix was the authors' judgement of 6 classes against 8 methods, and no record of its 48 cells exists in this document set; it was never drawn. The sentence below no longer cites it.

A second lineage built on DNA would show up in shotgun sequencing as abundant sequence with no relatives and no ribosomal genes, and nothing of the kind has been reported at cellular abundance. Anything built differently yields no reads at all. Rungs 1 and 2 of Section 3 fall entirely in the blind rows.

<!-- claims: thread=T-06 -->

**Upgrade test.** Add a defined artificial entity, for example vesicles containing mirror-image nucleic acid, to a real sample and record at which stage of a standard pipeline it disappears. Count labelled particles and compare with particles that yield assignable reads; the labelling and sorting methods for this are established and the comparison has not been reported in this form (Supplement G.2). This is step 8 of the programme and the only step that could convert this whole line from argument into measurement.

### 9.1 What the silence constrains

For each class of possible life, an upper bound on its rate of origin follows from the effort that could have detected it. With zero detections and an effective exposure E in litre-years, the 95 percent bound on the rate is 2.996/E, the Poisson value this paper has been rounding to 3/E.

**The rounding was never the problem, and version 3.4 says what is.** No search in this literature, including every one this paper proposes, has ever reported its effective exposure. Without E the expression yields nothing, so the paper has **no upper bound on the rate of origination in any setting whatever** — not a weak one, none. That is a stronger admission than the one this section has been making, and it is why Q-026 asks for E of every search ever run before any further search is designed.

**Version 3.6 adds what E has to contain, because the obvious construction of it is wrong.** Writing E as volume times time times a single sensitivity assumes that an event is as likely to be caught whenever it happens. It is not: an event near the end of the observation has less chance of reaching a confirmed endpoint than one near the start. The honest form carries a per-reaction probability q(t) that an event at time t yields a confirmed detection before observation ends,

> E_eff = Σ ∫ V(t) q(t) dt,  and  r₉₅ = 2.996 / E_eff for zero events,

where q must absorb survival of the product, time to detectability, recovery, and correct attribution — not analytical sensitivity alone. Two consequences follow and both cut against this paper. If r varies in time, zero events bound a **weighted integral** of r, not r at any particular moment, so no finite search can bound "the rate today" as such. And if q is zero for some class of possible systems, the search yields **no finite bound for that class at all**, however large V and T are. The field this paper should be copying is one that reports exposure as a matter of course: a dark matter search states 4.2 ± 0.1 tonne-years from 280 live days, with a detector response model beside it.

**Version 3.9 has the first actual number of this kind, and it is not a bound on the rate. It is a bound on the argument.** E cannot be computed for any published search, because none reports q. So the audit asked the inverse, which the stated volumes and durations do support: what would q have to be for zero events to bound even one event per litre-year? Since q is a probability, an answer above 1 means no detection efficiency whatever could rescue that search.

| Survey | Exposure, litre-years | q required |
| --- | --- | --- |
| 159 samples of 10 litres, 15 minutes of filtration each | 0.045 | **66** |
| One ocean station, 10 litres over 48 hours | 0.055 | **55** |
| The same station's whole 100-litre mesocosm | 0.548 | **5.5** |
| A 10-litre concentrate over 12 hours | 0.014 | **219** |
| The same at 100 litres | 0.137 | **22** |

Every one is impossible, and bounding one event per litre-year at a perfect q = 1 would need **at least 2.996 litre-years** of exposure — orders of magnitude beyond any of these. Two large surveys were left out of the table because no exposure can be formed for them at all: they aggregate millions of public datasets with no common volume and time, which is itself the finding. `analysis/exposure.py` computes the table.

**What limits this, stated before anyone else states it.** None of these searches had zero events by this paper's definition, because their endpoint was sequence detection and not an acquisition of replication competence. The figures therefore bound the *form* of the argument rather than the rate: they show that the published search effort is nowhere near the scale at which a null result would mean anything, which is a different and more useful statement than a bound. The choice of surveys was purposive, by scale and by whether metadata existed.

~~And version 5.0 can put a ceiling on q, from three numbers this paper has held since version 2.6 and used for one curve. Measured half-lives of a free ribosomal RNA fraction against microbial density are 5.72 hours in natural water, 18.71 diluted and 30.70 artificial. For a product that is not maintained — which is what a newly competent molecule is before it propagates — the chance of still being present when the sample is taken is an upper bound on q whatever the instrument:~~

**Correction, 1 December 2026.** Endo et al. measured the first-day loss of a 16S rRNA marker from extracellular ribosomes. The 22 °C light treatments contained 50% natural seawater, 1% natural seawater and artificial seawater. The table extrapolates first-order decay to the indicated marker ages.

| Half-life | 1 hour | 24 hours | 7 days |
| --- | ---: | ---: | ---: |
| 5.72 h, 50% seawater | 0.886 | 0.055 | 1.4 × 10⁻⁹ |
| 18.71 h, 1% seawater | 0.964 | 0.411 | 0.0020 |
| 30.70 h, artificial | 0.978 | 0.582 | 0.023 |

~~Set that against the required q of 5.5 to 219 from the table above. The shortfall for an unmaintained product at weekly sampling is about 4 × 10⁹, and this section has already said that where q is zero for a class of systems the search yields no finite bound for that class at all. So the published searches do not fail because their volumes are small. For a transient product they could not have worked. `analysis/exposure.py` computes it.~~

At a fixed age of 168 hours the 5.72-hour model leaves 1.44 × 10⁻⁹ of the initial signal. If release occurs uniformly between samples, the mean remaining fraction at the next sample is (1 − exp(−kΔ))/(kΔ), with k = ln(2)/5.72 per hour. This gives 0.3251 for a day and 0.04912 for a week. Evidence about event timing, recovery, detection threshold and attribution would be needed to convert either calculation to a field detection probability. The exposure requirement above still applies. [Endo et al., Table 1](https://doi.org/10.1111/1462-2920.70164) · `analysis/exposure.py`.

~~A replicating lineage is maintained against decay and is not bounded this way, so the ceiling applies precisely to the window before propagation — which is the window the hypothesis most needs to see into. The three figures are for ribosomal RNA in a biologically active matrix, they are the only measured ones this project has, and Q-033 records both facts.~~

One priority claim is also withdrawn. Version 3.4 presented the rate framing as this paper's own. **Chen and Kipping analysed in 2018 what a hypothetical laboratory bound would imply for inference about abiogenesis**, so the idea is not new; what is still missing from the literature, and this is the part that holds up, is any such bound actually measured.

For DNA-based systems in sequenced habitats E is large and the bound is meaningful: a second DNA-based cellular lineage at appreciable abundance is close to excluded. ~~For the lower rows of Figure 4,~~ For the classes that the methods named in this section do not register, E is near zero and no bound exists. The record is silent about them, which is different from saying they are absent.

This line carries ~~three of the nine~~ ~~two of the eight~~ none of the ~~six~~ five clues with discriminating power ~~2, and it is where the case is strongest~~ 2. **Version 5.31: clue 6.6 was the third, and its source read in full supports neither half of what it asserted.** **Version 5.203: the other two were clues 6.5 and 6.1, regraded to partly discriminating in versions 5.143 and 5.146. This paragraph went on counting two of eight, and calling the line the place where the case is strongest, until it was set against the grades on 3 December 2026.** It is also the line that proves the least: showing that a search would have missed something is not evidence that the something is there.

### 9.2 The ceiling and the blind spot are the same fact twice

Two arguments in this paper were developed separately and turn out to be one. Line 11 says that an entity on rung 3 is capped at roughly one to a few thousand nucleotides, because its copying fidelity allows nothing longer. This section says that genome pipelines discard short contigs with no marker genes and no database match.

Put together: the hypothesis predicts new hereditary entities of exactly the size that assembly and annotation handle worst. That is not a coincidence of two separate weaknesses. It is one property of the subject matter seen through two instruments, and it means the search effort for the predicted entities is lower than the search effort for life in general by a margin nobody has measured.

The same coupling cuts the other way, and the paper should say so. If small unplaceable sequences are systematically discarded, they are also systematically unexamined for precursors, so the standard explanation has had no more opportunity to be tested than ours has.
