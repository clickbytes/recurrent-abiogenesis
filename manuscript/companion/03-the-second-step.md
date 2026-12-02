## 3. The second step: one model outlasts its material, as a population

### 3.1 Four models read for it

Four rows of the table are droplets, and the first reading entered three of them as keeping a function. Read for the number of Section 1.2, they say less.

**Droplets in rainwater** keep a distinct identity for as long as they keep their RNA. The number is one by construction: that is retention. **Two-polymer droplets through five cycles of drying and wetting** regain the capacity to concentrate a tracer, and a fresh mixture of the same composition does as well; no droplet is followed from one cycle to the next. The property belongs to the composition, and the number is not defined for an object. Both were first taken from the second manuscript's account, and have since been checked in their primary texts and available supplements (Agrawal and others 2024; Fares and others 2020). In **droplets carrying supplied DNA that does not copy**, the DNA changes how long a droplet lasts and how it recovers; whether a droplet outlasts its own material has not been computed for them.

That leaves one model in which material is truly consumed and made again.

### 3.2 The droplets fed with a fuel

Tena-Solsona and others (2018) drive a mixture of simple carboxylic acids out of equilibrium with a condensing agent. The anhydride that forms is destroyed by water within minutes, unless it separates into droplets, where water does not reach it. Fuel is added every hour, and the anhydride that forms droplets survives the hour between additions while its competitors do not. In the paper's own words, "the key mechanism of product selection is the protection by the product-specific formation of a droplet population, which survives the starvation periods".

Does a droplet outlast its own molecules? The paper does not ask, and the answer follows from its constants (`analysis/droplet_turnover.py`). In its model, hydrolysis acts only on the anhydride in solution, which sits at its solubility. With the rate constant and the solubility of its Supplementary Table 3, 1.8 x 10^-3 per second and 0.8 mM, the anhydride is lost at a constant **5.2 mM an hour** for as long as droplets exist, whatever the size of the pool. The pool peaks at about 7 mM after the first addition of fuel and about 10 mM after the next. For these two peak scenarios the mean total pool over an hour is 4.4 or 7.4 mM. Dividing by the flux gives **51 to 86 minutes** per mean pool. The corresponding chemical lifetime in solution alone is 9 minutes. Over three hours the predicted loss of 15.6 mM represents **2.1 to 3.5 mean pools** while droplets remained present in successive samples. These estimates include dissolved anhydride. A molecular residence time inside one droplet would require an exchange measurement.

On the number of Section 1.2 this is the first row of the table that holds the strong form of the second step.

### 3.3 What that figure rests on

Reading the paper through, after the figure was computed, found two things it rests on that the paper did not measure. A third was known.

**The solubility is fitted.** "The solubilities of the anhydrides could not be determined empirically due to their short half-life. Instead, we determined them by fitting the kinetic model to the HPLC data." The loss of 5.2 mM an hour is a rate constant times that solubility, and the model that fits it is the one in which hydrolysis acts only on what is in solution. The figure is computed inside the model whose assumption it would need to test.

**No droplet was followed.** The micrographs are of fresh portions of the reaction: "We replaced the solutions every 5 min." What the paper reports, that "Refueling the experiment did not increase the number of droplets, but increased the radius of the existing droplets", is a statement about the number and the size of droplets in successive portions. **What outlasts its material is the droplet phase of a vial. Whether any one droplet does was not observed.**

**Every molecule is taken to be as likely to leave as any other.** A droplet with a core that never exchanges would keep part of its first material throughout.

And the property that persists is the droplets' being there. A flame does as much. The paper's data are "available from the corresponding author upon reasonable request" and are not deposited, so the calculation uses the constants of its supplement and cannot be redone from measurements.

### 3.4 The natural objects have not been asked

A marine gel is the natural object for which the question is sharpest, because its material does exchange: its polymers pass between the assembled and the dissolved state. Whether any property of one gel persists through that exchange remains unmeasured in the studies reviewed here. The compendium's track on this looked for a record of one natural gel keeping a measured function after a measured turnover of its active material, and found none. What such a record would have to show is fixed (decision D-0031): the turnover measured by a label, so that what persists is not the original material; samples of different histories brought to the same conditions and still differing; the interval between transfers varied; and the criterion written down before the result is seen.
