## 14. Line 11: most beginnings cannot evolve without limit


Section 3 set out the theory and the measurement. Here the observations are entered in the register.

<!-- claims: thread=T-11 -->

**Upgrade test.** For each class of replicator, compare genome length with the inverse of the measured error rate. For obelisks the prediction is about one error per 1,000 nucleotides copied; the rate has not been measured, and measuring it is the single cheapest test in this paper. Test whether the diversity of prion strains and of viroid-like structures is closed, and whether older clades are more complex than younger ones.

### 14.1 What the line predicts

The table keeps only rows where the two views differ. The claim that each replicator class sits at its error ceiling is predicted by both and does no work here.

|  | If beginnings are frequent and stuck | If beginnings were few and ancient |
| --- | --- | --- |
| Age and complexity | Unrelated: a young clade may be as elaborate as an old one | Correlated: older clades are more elaborate |
| Clade ages | Many replicator clades are young | All replicator clades are old |
| Variant sets | The same few variants recur in unrelated settings | Variants form deep, branching trees |
| Precursors | Some replicons have no precursor *that replicated*, though they may share sequence with a host molecule that did not | Every replicon descends from something that was already a replicator, recognisable or not |

All four rows can be tested on public data or on existing samples. None has been tested.

A first reading of the third row is available, and it is not the one we hoped for. The largest survey of viroid-like circular RNAs found that about nine in ten have no detectable similarity to any known agent, and that the set falls into thousands of small clusters with no tree joining them (clue 11.7). That is what frequent, stuck beginnings predict. It is also what a single old origin predicts, because these replicators make about one error per 400 nucleotides per copy (Gago et al., 2009), and at that rate two descendants of one ancestor can lose detectable similarity far faster than cellular genes do. The row as written does not discriminate for RNA replicons, and we mark it so.

What would discriminate, we thought, is a null model of the kind built for orphan genes. Weisman, Murray and Eddy (2020) asked how many genes without detectable relatives are expected simply because similarity has decayed below the search threshold. About half of the lineage-specific genes of yeasts and flies needed no other explanation, and 10 to 20 percent did. We made the corresponding calculation for replicons. It closes this route instead of opening it, and it shows where the open one is.

**The calculation.** Take two descendants of one ancestor. A fraction *c* of their sites is held fixed by structure, and the rest change neutrally at *k* substitutions per free site per year on each branch, so the distance across the pair is 2*kt*. Under the Jukes-Cantor model their identity after *t* years is c + (1 - c)(1/4 + 3/4 exp(-8kt/3)), and solving for 90 percent gives t₉₀ = −3/(8k) · ln[1 − 0.10/(0.75(1−c))].

| k, substitutions per free site per year | Pair falls below 90 percent identity, c = 0.2 / 0.4 / 0.6 |
| --- | --- |
| 10^-3 | 68 / 94 / 152 years |
| 10^-4 | 684 / 942 / 1,520 years |
| 10^-5 | 6,837 / 9,424 / 15,205 years |
| 10^-6 | 68,371 / 94,243 / 152,049 years |

The second column of this table in earlier versions, "free sites reach chance", was **not a well-defined quantity and is withdrawn.** A free site's probability of agreement is q = 1/4 + 3/4 exp(−8kt/3), which exceeds 1/4 for every finite *t*, so "chance" is approached and never reached and the time depends entirely on the tolerance chosen. With ε = q − 1/4 stated explicitly, the time is 3·ln(0.75/ε)/(8k): at k = 10^-3 that is about 1,016 years for ε = 0.05, 1,275 for ε = 0.025 and 1,619 for ε = 0.01, and a thousand times those figures at k = 10^-6. An earlier version gave a range whose two ends used different tolerances. Past that horizon a pair shares only the identity structure enforces, 0.25 + 0.75c, which is 0.40 to 0.70 across the range of *c* used here.

**Two corrections to what this table rests on.** First, *k* is now measured, which earlier versions said it was not. A fifteen-year series in hop gives 6.7 to 9.6 x 10^-4 substitutions per site per year for a hop isolate of hop stunt viroid and 7.2 x 10^-4 to 1.1 x 10^-3 for a grapevine isolate; for hepatitis delta virus the published figures are 4.55, 2.60 and 1.11 x 10^-3 for the hypervariable, antigen-coding and self-cleaving regions respectively, and a later within-host series gives 1.2 to 9.5 x 10^-3 falling as the sampling interval lengthens. These are population measurements inside a host rather than neutral-site clocks over millennia, so carrying them across is an added assumption — but they put the relevant rates at the **fast end** of the table, which makes the horizon shorter rather than longer: centuries to a few thousand years.

Second, **the 90 percent threshold is borrowed from the taxonomy of viroids and was never calibrated as a threshold for detecting common ancestry.** It is where a survey files two sequences separately, not where ancestry becomes undetectable.

Version 3.4 can put numbers on that, and they are worse than the qualification suggests. **Version 3.6 verified both halves and corrects the attribution of the first.** The quotation is real and reads "**An arbitrary level of less than 90% sequence similarity**" — but it is from the *Viroids* chapter of the ninth report, page 1225 of the 2012 printing, not from the taxonomy code, and this paper had been citing it as the code. The cluster numbers come from ViroidDB: 9691 deduplicated sequences, clustered with at least 75 percent mutual coverage, giving **226 clusters at 70 percent identity and 958 at 95** — a factor of 4.24 from a setting, not from the world.

The full threshold series is better for this argument than the two endpoints were:

| Identity threshold | 70% | 75% | 80% | 85% | 90% | 95% |
| --- | --- | --- | --- | --- | --- | --- |
| Clusters among 9691 sequences | 226 | 224 | 252 | 311 | 458 | 958 |

**It is not monotonic.** Raising the threshold from 70 to 75 percent *reduces* the number of clusters. A series that does not increase with stringency cannot be a nested hierarchy, so these clusters are not coarse and fine views of one branching structure — which is a stronger statement than calling the threshold arbitrary, and it is made by the published numbers rather than by us. Cluster counts nevertheless travel down this literature as counts of families, of lineages, and in earlier versions of this paper of beginnings. D-0008 already bars counting as an estimator of origins; this is the measurement showing why, and it is the cheapest item in the audit that produced it.

**What the formal question turns out to be, and it is two questions.** An audit of this literature, recorded in Supplement I, settles something earlier versions ran together. Under a model where two independent origins draw free bases from the same stationary distribution, the probability that a free site agrees is exactly 1/4; under common ancestry it is q(t) > 1/4 for every finite *t*. **The two distributions therefore differ at any finite time, so the question is not formally undecidable in the way we implied.** What decays is not the difference but the power to detect it: the Kullback-Leibler divergence for a pair of sequences of *n* free sites goes as n·exp(−16kt/3), so for any test of fixed size the power approaches the size as the branch lengthens. There is no test of uniformly high power against all branch lengths. Equality holds only in the limit of an infinite branch.

A second and sharper result cuts the other way, and it is the one that matters. **The total historical number of origins is formally non-identifiable in this observation scheme, even with perfect sequence data**, because origins that left no descendants in the sample can be added without limit and the distribution of the observed descendants is unchanged. That is a different quantity from the number of roots represented by the RNA we can sample today, and this paper has not kept the two apart. The first is unanswerable in principle from extant sequence; the second is answerable in principle and hard in practice.

**A second mechanism for the same absence, recorded in version 5.0, and the two have been argued as one.** Everything above explains missing precursors by divergence: the signal decays, with a horizon short enough that one old origin produces young-looking clades. That is a problem of statistics, and in principle more or better sequencing is its remedy. **Removal is not a problem of statistics and no amount of sequencing fixes it** — a precursor that was consumed leaves no sequence to diverge. ~~The measured loss rates this project holds, 5.72 hours for a free ribosomal RNA fraction in natural water against 30.70 in artificial, are short beside any interval at which anyone samples.~~ Endo et al. measured loss of an extracellular ribosomal marker, with a 5.72-hour half-life in the 50% seawater treatment. Section 9.1 accounts for the time between release and collection (corrected 1 December 2026). Q-033 asks which of the two dominates, and the paper cannot presently say.

Two further limits belong with them. If independent origins may have arbitrary position-specific preferences, mean identity alone cannot separate the models at all. And *k* and *t* enter the formula only as a product, so no identity measurement constrains either without the other.

**What follows for this paper.** The horizon stands as a sensitivity analysis, which is what it is: the expected identity of a pair as a function of assumed rate and time. It is not a proof that recurrence is undetectable, and we withdraw that reading. What it does establish is that **counting — of register records, of unannotated clusters, of first detections — yields no estimator of the number of independent origins.** Line 11's scatter argument, the cluster criterion withdrawn in version 1.9, and any future argument of that shape fail for this reason and not for want of data.

**What follows against us.** One origin can produce the observed scatter with ease. To yield 4,400 clusters over the roughly 140 million years of flowering plants, the hosts of the classical viroids, each lineage need split once in about 17 million years. Over ten thousand years it need split once in about 1,200. The criterion first written here in version 1.9, that recurrence would be supported if the clusters outnumber what one origin could produce, cannot be met by any data set. We withdraw it. Clue 11.7 stays at zero.

**What follows for the search.** The horizon cuts both ways. The standard view's statement that every replicon has a precursor, recognisable or not (fourth row of the table above), is untestable beyond the horizon and testable inside it: a replicon that arose from a host sequence less than about 1/*k* years ago should still resemble that sequence. So a replicon with no precursor is informative only if it is also known to be young. That is the positive reason for recency that Class I requires (Section 1.1), and there is one way to have it without assuming it: to see the replicon appear in a series of dated samples from the same host or site. Such series are public. The survey that found the obelisks drew on one of about a hundred people followed for about a year (Zheludev et al., 2024).

The test is this. Among circular RNAs absent from the early samples of a series and present in the later ones, how many have no precursor in the DNA or RNA of the same samples, in a search whose recovery of known precursors has been measured? Arrival from outside the sampled host cannot be excluded by this design, so a hit is a candidate under Section 2.1 and not a finding. This replaces the cluster count as the sharper form of step 2 of the programme, and it gives step 10 a first version that needs no new sampling.

### 14.2 Why this line is the centre of the paper

Without it, the hypothesis faces an objection it cannot answer: if heredity keeps arising, why is everything simple still simple after four billion years? The answer is that most hereditary systems are not merely simple but incapable of being otherwise, and that this is a measured property, not a rhetorical move.

The cost of the answer is that it makes the hypothesis less exciting. The entities it predicts are not hidden lifeforms. They are viroid-like RNAs and self-propagating protein folds, of the kind already in the catalogues, whose ancestry nobody has checked.
