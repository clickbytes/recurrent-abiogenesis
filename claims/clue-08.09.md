---
id: "8.9"
kind: clue
thread: T-08
certainty: A
discriminates: 0
strength: none
status: recorded
statement: found
no_conjecture_because: "A long laboratory run in which fitness keeps rising, a case of evolution without a ceiling in Line 8. A measurement, and not a premise of any what-if."
introduced: v1.7-or-earlier
cites: [lenski2023, barrick2023, wiser2013, ltee2015sustained]
sources:
  - "Lenski 2023"
  - "Barrick et al. 2023"
---

## What was observed

~~In the long-term evolution experiment with Escherichia coli, fitness has continued to rise for more than 75,000 generations, and the data fit a power law rather than an asymptote.~~ **Narrowed in version 5.202 (task T-0044) to what the sources held state.** In the long-term evolution experiment with Escherichia coli the experiment has reached 75,000 generations (`lenski2023`) and 77,000 (`barrick2023`); a fit of mean fitness to a power law is reported to 50,000 generations, where fitness "appears to increase without bound, consistent with a power law" (`wiser2013`), and to 60,000, where the power-law model fits the new data better than the hyperbolic model (`ltee2015sustained`). No source held reports a fit beyond 60,000 generations or says that fitness is still rising at 75,000.

## How it reads under the hypothesis

Rung 4 has no visible ceiling: once a lineage can evolve without limit, it keeps going indefinitely.

## The standard explanation

An experiment in one constant environment; the power law is an extrapolation.

## Grade

Certainty ~~**A**: undisputed in the literature~~ **B**: published and not contradicted, resting on one experiment. **Regraded from A to B in version 5.202 (task T-0044):** the narrowed statement rests on one experiment and on a model comparison between a power law and a hyperbolic model. Discriminating power ~~**1**: both views predict it but predict different further consequences~~ **0**: both views predict it equally. **Regraded from A1 to A0 in version 5.143** (question Q-030): the clue names no further consequence on which the two views differ, which is the condition of the grade it held (marked in version 5.142), and its own section on what would end it says: "It bears on the last rung only."

## Against the source

Compared in version 5.24 with the abstract of `lenski2023`. Found: the experiment has reached 75,000 generations. Not in the abstract: that fitness is still rising, and the power law. `barrick2023` was identified in version 5.93 as a paper of methods (J. Vis. Exp. 198, e65342). Its abstract says the experiment has run "for more than 35 years and 77,000 bacterial generations" and describes how fitness is measured; it does not say that fitness is still rising, nor name a power law. **Neither source held supports the second half of this clue,** which is a correction owed: the fits to a power law that a search found are to 50,000 and to 60,000 generations, in papers this repository does not hold.

**Version 5.202 (T-0044):** `wiser2013` and `ltee2015sustained` were read as abstracts on 3 December 2026 by a Europe PMC search (resultType=core); the 2017 paper on 60,000 generations in Nature, which the task had named, has no power-law statement in its abstract and is not cited. The statement is found in what was read; whether the 75,000-generation papers say fitness is still rising is not.

**Figures checked on 3 December 2026 (version 5.203, task T-0192; a pass that marks and does not correct).** `ltee2015sustained` is now held: "we perform competition assays using population samples from 40 000, 50 000 and 60 000 generations" and "Consistent with the previous study, the power-law model fits the new data better than the hyperbolic model." Found. The source prints its thousands with a space, which the check of figures now matches.

## What would end it

It ends if fitness reaches a ceiling in a longer run or in a changing environment. It bears on the last rung only.

**Version 5.143:** the clue was regraded from A1 to A0. It does not meet the condition of the grade it held, and this section says what it bears on.
