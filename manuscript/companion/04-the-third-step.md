## 4. The third step: a difference is carried, and fades

### 4.1 The experiment

One row of the table holds a measurement of something passed on outside a cell. Sokolskyi and Baum (2026) kept populations of vesicles, made of decanoic acid and decanol, in the 96 wells of a plate. At each transfer 48 wells each founded two wells of a new plate; a recipient well of 200 microlitres took 80 from its donor, and fresh amphiphile was added. Donors were taken at random on one plate, the drift arm, and by their turbidity on another, the selection arm, for ten transfers or twenty. The paper found the selected lines more turbid than the drift lines, and concluded that vesicle populations respond to selection without genetic molecules.

It deposited every reading and every map of which well founded which. That is what makes the analysis below possible, and it is rare.

The paper's own account of what it found is sober, and it should be read before the analysis that follows. "However, the response to selection seen was immediate and short-lived. There is no evidence, even after 20 generations, that new heritable variation emerges, suggesting a lack of the open-endedness that characterizes biological evolution." Its claim is this: "it is striking that the FR experiments demonstrate nontrivial heritability, where information passes from parental to offspring generations by means other than simple carryover". And its word *heritability* is defined as "the slope of the linear regression between parent and offspring traits", which in the terms of Section 1.2 is the fraction of a difference that survives one transfer. Whether a difference is still there two transfers on is not something the paper computes.

### 4.2 The instrument

A well passes part of its contents to two wells. If what it passes is only material, a difference between two wells is diluted at every transfer. If something is passed that is made again in the recipient, it is not. So the quantity is **the resemblance of two wells of one plate, as a function of the number of transfers back to their most recent common ancestor.** Two wells of one plate are read at the same time, which removes the differences between plates and days. Pairs of wells with no common ancestor in the record are the baseline.

The program (`analysis/vesicle_memory.py`) was run first on constructed plates. Where a recipient carries half of its donor's deviation, distant relatives resemble each other minus 0.05 times as much as sisters. Where a family value is made again in every recipient, 0.83 times.

The prediction was written and committed before the deposited files were opened: that resemblance would fall with every transfer back and be gone by the fourth.

### 4.3 A difference between wells is gone at the second transfer back

The drift arm of the three fed and resuspended series, plates of transfers five to ten: the correlation of two wells' readings, by the transfers back to their common ancestor.

<!-- table: Q-036 #1 @ Version 5.85: the result. A difference between wells is gone at the second transfer back -->

Sisters resemble each other at 0.36 to 0.45. Cousins, two transfers back, at 0.13, minus 0.10 and 0.05. Everything further is at the level of wells with no common ancestor. In the selection arm it is the same. The prediction held, more sharply than it was put.

One part of it failed. It expected that part of the resemblance of sisters would be their position on the plate. There is no such effect, and the paper says why: "wells were randomized to control for position effects". The prediction was written without knowing that.

### 4.4 Sixteen series

The same deposit holds thirteen further series, in which the fresh amphiphile is supplied as dissolved monomers or as vesicles made the day before, and the donor well is or is not mixed by pipette before it is divided. A second prediction was written before any of them was opened, and all three of its parts failed.

<!-- table: Q-036 #1 @ Version 5.86: the second pass. Sixteen series, a prediction that failed in all three parts, a correction, and a ceiling -->

**No difference between wells is stable in any of the twelve series of a day's generation.** That is what stands. Sisters resemble each other only where the wells are resuspended before they are divided, though a donor's reading is carried into its recipients in all four kinds of series; the paper reports that the response to selection is much lower when the resuspension is left out.

In one short series the resemblance does not fall with depth (the last row). It was kept for a time as the place to look for a difference that outlasts its material. Read through, the paper says that this series "omitted the usual 24 h incubation; instead, transfers were conducted sequentially using food vesicles prepared the day before", and that in that protocol "turbidity does not change during incubation in the UU setup". Its material was not replaced, and it is no place to look. Five of the sixteen series have unlabelled sheets and are read by position, on the deposit's statement that the columns run in order.

### 4.5 What is carried

One series has a reading of every well after it has received its share and before it is fed. That reading is the carried material itself. So the path from a donor to its recipient can be cut in two.

<!-- table: Q-036 #1 @ Version 5.90: the result of the fifth pass. What passes from donor to recipient is the material moved -->

Once the reading before feeding is held fixed, the resemblance of a recipient to its donor falls from 0.29 to 0.03. FR2 therefore shows little residual linear association after adjustment for pre-feeding turbidity. This optical measurement leaves other properties of the transferred material unresolved. Sisters are twice as alike before feeding as after it: they are two shares of one mixed well, and the day's incubation adds what they do not share. A second property, the ratio of a dye's emission at two wavelengths, is barely shared even by sisters and is not inherited stably either. The conditional turbidity result concerns FR2. The dye result concerns FR3, on fewer plates than anticipated.

What the material then does in the recipient, whether the old vesicles simply remain or shape the vesicles that form from the fresh amphiphile, as the paper argues, is not told apart by this. Both run through the same carried material.

### 4.6 The fraction that survives is about the fraction that is moved

This was noticed on reading the paper through, after every result was in, and is exploratory. A recipient takes 80 of its 200 microlitres from its donor; the paper speaks of offspring being more turbid "simply because 40% of their volume came from the parental well". The slope of a recipient's reading on its donor's, in the drift arm of the three fed and resuspended series, is 0.35, 0.32 and 0.53: a mean of 0.40.

That does not show that dilution is all there is. Turbidity does not simply add in this system; the paper shows it rising on resuspension and moving through the first hours of an incubation. And the paper's argument against carryover is a comparison this analysis cannot make from inside one protocol. Where the fresh material is supplied as vesicles made beforehand, the same 40 percent is carried, and there the selected lines are significantly above the drift lines in 9 generations and below them in 5, against 19 and none in the fed and resuspended protocol. Dilution gives the size of the effect in the fed protocol and does not give its absence in the unfed one. Something in the feeding with dissolved amphiphile is needed, which is the paper's point. In the three day-long fed and resuspended series the two-back correlation averages 0.001. This result constrains the duration of well-level resemblance under those conditions.

### 4.7 A ceiling on selection

Let a recipient keep a fraction *b* of its donor's deviation, the rest being new at every transfer, and let a line be selected at every transfer by a differential *S*. Its lead over an unselected line obeys *D(t+1) = b (D(t) + S)*, and settles at

*D\* = S b / (1 - b)*.

With *b* equal to one the lead grows by *S* at every transfer and has no ceiling. With any *b* below one it has. For the three fed and resuspended series *b* is 0.35, 0.32 and 0.53 and *S* is 0.083, 0.088 and 0.087 absorbance units, so the ceiling is 0.045, 0.041 and 0.099; the observed lead from the third transfer on is 0.049, 0.031 and 0.070, with no trend. The formula was derived after the results were seen. It does less well elsewhere: it over-predicts the series in which the fresh material is supplied as vesicles.

This gives the third step a consequence beyond the vesicles. **A population can respond to selection and still be unable to accumulate**: its response has a ceiling fixed by how much of a difference survives one transfer. That is a quantitative form of a system that begins and stays where it is, and it is what the paper reports in its own words as a response that was immediate and short-lived. It is not the limited heredity of the main paper's Section 3.1, which is a limit on the number of possible types. It is a second sense, a limit on fidelity for a trait that varies continuously, and the two should not be run together.

### 4.8 What this cannot show

The unit is a population in a well and not a vesicle. The measure is turbidity, and a difference carried in something that turbidity and one dye do not see would not appear. A stable difference between wells, had one been found, could have been a contaminant that grows or a slow physical state as readily as an inherited composition. Pairs of wells are not independent, since a well is in 95 pairs, so no p-value is attached to any correlation and the series are shown side by side instead. One person made every transfer: "Since different pipetting styles can affect the turbidity of vesicle populations, all transfers were done by the same person, the lead author." And the paper's supplement, which holds its own figures for these series, was not read.

**What it leaves standing is the instrument.** Resemblance against generations back measures how long a difference remains detectable. Interpreting that interval as reconstruction requires a separate bound on physical carriage. Here it is about one. No natural object of the table can be asked, because none has a genealogy recorded.
