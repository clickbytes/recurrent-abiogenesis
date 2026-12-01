# What began in the observed sample?

Programme review, 1 December 2026. This review records the state of manuscript v4.8 and the functional-memory track through FM-007. Two archive reanalyses, three published image sequences and the fourteen lines of argument ask which observations distinguish incoming material, assembly of a new object, restoration of an old function and acquisition of hereditary capacity. The [seven-claim audit](seven-claims-2026-12-01.md) follows the argument into v5.22.

## Four marine settings

| Setting | What the observations connect | Remaining question |
| --- | --- | --- |
| Near-bottom water | TEP and turbidity covary in Mediterranean samples. Deep-water prokaryotes produced TEP in a separate incubation. | An individual gel may assemble elsewhere, sink and later be resuspended. Currents, sinking flux and sediment comparisons can identify its last journey. First assembly requires an earlier record. [Profiles](https://doi.org/10.3389/fmicb.2016.02159) · [HOTMIX](https://doi.org/10.1016/j.pocean.2019.03.002) |
| Fram Strait | Stations link depth, stain, counts, projected area and bacterial colonization. | Each depth is a separate sample. The profiles lack residence times and individual force trajectories. [Busch et al.](https://doi.org/10.3389/fmars.2017.00166) |
| Sediments and diatom mats | Added labelled EPS was used within 30 hours. Other archives identify FCSP epitopes. | Label in a cell traces material fate. A polymer's contribution to adhesion requires its age and force on one object. [Taylor et al.](https://doi.org/10.4319/lo.2013.58.4.1463) · [FCSP data](https://doi.org/10.1594/PANGAEA.924287) |
| Larvacean houses | One discarded house reached the seabed during a 34.2-minute track. In a separate study the copepod *Temora longicornis* detected and followed chemical trails from sinking houses. | Optical recognition, cargo retention, biological detection of the trail and active filtration are four outcomes in different records. [House track](https://web.stanford.edu/group/arl/cgi-bin/drupal/sites/default/files/public/publications/RifeR%202002.pdf) · [Lombard et al.](https://doi.org/10.4319/lo.2013.58.1.0185) |

### Change the measurement or the time window

Four Fram exports contain 12 depths each. Each arrow compares 2,000 m with the deepest sample at the same station. Units are particles/ml and total projected area in µm²/ml. These are published technical means. Projected area does not measure mass, and depth profiles do not track individual particles. [Code and data](../analysis/marine-gels/) · [Central](https://doi.org/10.1594/PANGAEA.883755) · [Western](https://doi.org/10.1594/PANGAEA.883758) · [Northern](https://doi.org/10.1594/PANGAEA.883759) · [Southern](https://doi.org/10.1594/PANGAEA.883760)

| Station, final depth | TEP count | TEP area | CSP count | CSP area |
| --- | ---: | ---: | ---: | ---: |
| Central, 2,409 m | 212 → 485 | 2,191 → 8,257 | 161 → 231 | 1,797 → 2,596 |
| Western, 2,526 m | 486 → 619 | 7,906 → 9,856 | 131 → 394 | 1,839 → 5,394 |
| Northern, 2,613 m | 470 → 457 | 4,850 → 5,745 | 143 → 252 | 1,217 → 1,763 |
| Southern, 2,284 m | 741 → 954 | 5,035 → 3,173 | 183 → 550 | 1,502 → 705 |

At the southern station both stains yielded more particles with less area. At the northern station the two metrics reversed direction for TEP. The significance of small differences is unresolved.

For C09 droplets we read nine OD600 traces from Machatzke et al., Fig. 6a, comprising three preparations in each of three conditions. The event was the first retained reading strictly below the threshold in the stated 0–20 min interval. [Workbook and provenance](../analysis/fm006/README.md) · [Paper](https://doi.org/10.1038/s41467-026-71024-8)

| Time from start | Below 0.12 | Below 0.20 |
| --- | ---: | ---: |
| Up to 10 min | 0/9 | 1/9 |
| Up to 15 min | 6/9 | 7/9 |
| Up to 20 min | 6/9 | 8/9 |

Starting from the same zero, 0.5-, 1- and 2-minute sampling gave the same counts shown in each row. At two-minute spacing the last eligible reading before 15 min was at 14 min. Cadence changes precision, other phases were untested, and loss of turbidity leaves the fate of an individual droplet unresolved.

In FR2 an optical difference between selection and control was already present before feeding in 8/8 interpretable generations of one run. These generations share history. In the olivine/DHA comparison the concentrations and volumes came from different experiments. A common reported product supports a conditional material balance. Demonstrating transfer also requires matched dose, recovery and recipient conditions. Neither well ancestry nor a shared substrate identifies the individual performing the function. [FR2](../FM-006.md) · [Mineral balance](../analysis/fm006/README.md)

Reproduce the two archive comparisons from the repository root with `python -B research/functional-memory/analysis/observation_windows.py`. [Analysis script](../analysis/observation_windows.py)

## Three known histories seen through different windows

The published figures were rendered and reviewed as a final frame, a final portion and a complete displayed sequence. The reviewer knew the studies. The comparisons describe the information in each view. Classification error rates require independent blinded readers. Authors selected the illustrations, and frames were unevenly spaced.

| Material | Final frame | Final portion | Information in the full sequence |
| --- | --- | --- | --- |
| *Salpingoeca rosetta*, Perotti, S2A, colony 1 | A cell cluster 21 h 40 min after the first frame. | The last two frames show four and eight cells. | The sequence 1, 2, 4, 8 in red-algal medium supports divisions of a founder. Identifying porphyran as the cue required fractionation. The supplied PDF shows six rows, although the legend describes ten representative colonies from three experiments. The panel cannot estimate rosette frequency. [Supplement pp. 4–5](https://ars.els-cdn.com/content/image/1-s2.0-S096098222500819X-mmc1.pdf) · [Article](https://doi.org/10.1016/j.cub.2025.06.059) |
| *Chlamydomonas reinhardtii*, Freeman Rosenzweig et al., Fig. 1A | Fluorescent foci in daughter cells. | From 26 to 58 min, foci change shape and number. | From −22 min a pre-existing focus elongates and signal partitions at division. Other histories in the paper show matrix assembly anew. The marker cannot date each molecule. [Fig. 1 and alternative assembly route](https://doi.org/10.1016/j.cell.2017.08.008) |
| *Odontella aurita*, Song, Burd and Rau, Fig. 5, top row | Two pieces. | The last three frames show necking and separation. | The full series and synchronized shear record identify deformation before breakup. Subsequent function and another cycle are unobserved. [Fig. 5 and methods](https://doi.org/10.3389/fmars.2023.1224518) |

Endpoint counts are compatible with colony growth, organelle reorganization or mechanical fracture. History distinguishes the three. Even the full displayed sequences leave open other questions about the material or later descendants.

## Seven questions with living comparisons

1. **Is it the same object?** The house has a track and the Fram samples have depth identifiers. Score loss of sight, merger, side entry and ambiguous identity separately before extending any trajectory.
2. **Who performs the function?** Red algae supply porphyran, *S. rosetta* develops colonies, and copepods respond to traces from houses. In *Braarudosphaera bigelowii*, the nitroplast fixes nitrogen using host-encoded proteins and divides in coordination with the cell. Record the producer, receiver, functional unit and unit leaving offspring. Porphyran and diatom FCSP are different polysaccharides. [Perotti](https://doi.org/10.1016/j.cub.2025.06.059) · [Lombard](https://doi.org/10.4319/lo.2013.58.1.0185) · [Coale](https://doi.org/10.1126/science.adk1075)
3. **What changed during function?** Catalyst preparations retained activity during isotopically distinguishable iron exchange in FM-007. Destructive composition measurements and activity lack common preparation identifiers. For gels we need paired force and an upper bound on the contribution of the old material. Fractional mass replacement alone gives no such bound. [FM-007](fm007-linked-renewal.md)
4. **Where does renewal come from?** Known routes include cell secretion, assembly from dissolved material and transport of assembled objects. Vesicles from *Prochlorococcus* provide a known producer. Mineral shapes, biogenic iron stalks and spontaneously assembled sulfur fibres illustrate morphological ambiguity. A rock fissure also requires an inflow budget. [K01–K06 comparisons](links-to-living-systems.md)
5. **Where is memory stored?** *Physarum polycephalum* leaves history on its substrate. In another experiment its tube geometry carried evidence of previous stimulation. Suspensions without organisms can record imposed shear amplitudes. Cross previously exposed or fresh objects with previously exposed or fresh substrates under common final conditions. A site-associated effect implicates environmental history. An effect travelling with the object motivates checks on the old core and stress history. [Slime trail](https://doi.org/10.1073/pnas.1215037109) · [Tube geometry](https://doi.org/10.1073/pnas.2007815118) · [Suspension memory](https://doi.org/10.1103/PhysRevLett.113.068301)
6. **What did the descendant inherit?** Altered ciliary orientation can pass through divisions in *Paramecium*. A green alga can rebuild its pyrenoid anew. Does the parental variant predict the function of a physically separate later gel descendant after material replacement, beyond what its location and environment predict? Existing fracture records end too soon. [Beisson and Sonneborn](https://pmc.ncbi.nlm.nih.gov/articles/PMC219507/) · [Pyrenoid](https://doi.org/10.1016/j.cell.2017.08.008)
7. **How often, per what?** Count eligible parent–descendant comparisons for transmission. Environmental origination also needs volume, time and detectability. Eight generations in one plate, 205 mechanical breaks and 48 depth samples have separate denominators. A shoreline study might use independent reflooding episodes observed from onset. [Q-026](../../../questions/Q-026.md) · [Q-031](../../../questions/Q-031.md)

## Fourteen lines of argument in the manuscript

The summary, corrections and competing explanations were read together. This review evaluates inference from the material available at the time. [Fourteen lines](../../../manuscript/00b-the-case-in-fourteen-lines.md) · [Section 19](../../../manuscript/19-strength-of-the-case-limitations-and-conclusions.md) · [Companion](../../../build/companion.md)

| Line | Supported interpretation | Next discriminating observation |
| --- | --- | --- |
| 1. Building blocks today | Synthesis establishes available substrates. | Match dose, recovery and conditions between source and recipient. |
| 2. Onset of inheritance | The short account described spontaneous origin. The later abstract withdrew the claim to have observed the whole path. | Follow precursor, acquisition and subsequent transmission in one history. |
| 3. Other carriers | Inherited protein states and cortical patterns broaden the possible carriers. | Distinguish origin of the variant from origin of its transmission mechanism. |
| 4. Categories and mechanisms | Copying systems and codes also diversify through descent, exchange and dependence. | Reconstruct the histories of trait, apparatus and host separately. |
| 5. Planetary scale | Litre-years give physical scale. The manuscript withdrew their use as independent evidence of a high rate. | Define an eligible opportunity, dependence and detection probability. |
| 6. Detection limits | Sensitivity depends on the endpoint and measurement process. C09 counts change with the threshold. | Follow known reference events from detection to classification. |
| 7. LUCA's neighbours | Reconstructions suggest an ecosystem with partners. Their ancestry remains open. | Identify data that would distinguish extinct relatives from independent origins. [Moody et al.](https://doi.org/10.1038/s41559-024-02461-1) |
| 8. Recurring forms | Convergence, rebuilding and return of an earlier state can reproduce a shape. | Compare lineage and environmental history. |
| 9. Single specimens | An unusual specimen warrants another observation. | Link image, composition and provenance for one sample, then replicate independently. |
| 10. Ages and clocks | The summary excluded bacterial fossil calibrations. Primary analyses have used proposed fossil cyanobacterial akinetes, with contested attribution and dates. Section 13 is more qualified. | Compare calibrations and propagate their uncertainty. [Tomitani et al.](https://doi.org/10.1073/pnas.0600999103) · [Calibration comparison](https://pmc.ncbi.nlm.nih.gov/articles/PMC5873394/) |
| 11. Limits to evolution | Finite states or error costs can limit a specified model. The distribution of all beginnings is unobserved. | Specify the accessible variants, error process and persistence by class. |
| 12. Few simple forms | Motifs or shapes can recur. Similarity alone cannot date ancestry. | Test whether the parent improves trait prediction over a common-environment model. |
| 13. Catalogue selection | Inclusion criteria create absences and may repeat the filters of line 6. | Independently assess rejected entries and artefacts in a defined input sample. |
| 14. Vocabulary | Different meanings change the question. The manuscript withdrew its claim that vocabulary explained a long-running dispute. | Code identical events under the four meanings of “new” and list changes in classification. |

### Nine clues graded highest for discrimination

The v4.8 register had nine entries with `discriminates: 2`. Two (6.1 and 6.6) had empty citation lists. For the other seven this was a check of the card and selected primary descriptions. [Claim records](../../../claims/) · [Generated project brief](../../../build/BRIEF.md)

| Clue | Evidence | Dependency or limitation |
| --- | --- | --- |
| 3.3, obelisks | A newly recognized class of RNA elements. [Paper](https://doi.org/10.1016/j.cell.2024.09.033) | Discovery date gives neither class age nor origin. Missing relatives depend on detection methods, as in 6.6. |
| 4.3, replication machinery | Protein-family comparisons and reconstructions. [Leipe et al.](https://doi.org/10.1093/nar/27.17.3389) | A component can evolve separately within lineages sharing an ancestor. |
| 6.1, detector specificity | Authors' methodological argument, empty citation list. | Establish the scope of each method. Limited sensitivity gives no count of missed entities by itself. |
| 6.5, changed code | A studied exchange barrier in a laboratory system. [Nyerges et al.](https://doi.org/10.1038/s41586-023-05824-z) | The system has a known ancestry. |
| 6.6, rejected records | Authors' generalization about pipelines, empty citation list. | Record the input, filter version and outcomes of rejected entries. |
| 7.1, neighbours of LUCA | Metabolic reconstruction of an early ecosystem. [Moody et al.](https://doi.org/10.1038/s41559-024-02461-1) | Coexistence cannot count origins. Dating depends on line 10. |
| 9.1, *Parakaryon* | One ultrastructural observation. [Card and source](../../../claims/clue-09.01.md) | Another specimen and independent ancestry information are needed. Images were not resegmented here. |
| 10.1, viroid age | Mutation measurements in a defined system and a separate assessment of ancient origin. [Gago et al.](https://doi.org/10.1126/science.1169202) · [Diener](https://doi.org/10.1186/s13062-016-0116-7) | A copying-error rate does not calibrate lineage age. |
| 10.2, bacterial calibrations | Rates vary and calibration is difficult. [Kuo and Ochman](https://doi.org/10.1186/1745-6150-4-35) | Fossil akinete calibrations have been used. Their uncertainty can be examined explicitly. |

## Measurements suggested by other fields

| Field | Question and test |
| --- | --- |
| Astronomy | How many known events does the complete pipeline recover? Kepler compared inserted transits with recovered ones. Label separations, mergers and field-boundary crossings in copies of recordings. [Kepler](https://exoplanet.ipac.caltech.edu/docs/Kepler_Data_Products_Overview.html) |
| Materials physics | Does stress history suffice? Compare past shear at identical final conditions and test whether the effect persists after separation. |
| Taphonomy | Which particles survive preparation? Compare incoming, retained and washed-out fractions during AFM preparation if available. [Archive limitation](marine-gels-2026-12-01.md) |
| Image analysis | How much does a short window conceal? Assign anonymized frame windows to independent reviewers and separate immediate event classification from genealogical interpretation. |
| Survival analysis | Are there more transitions or more opportunities? Record time in view, tracking loss and physical disappearance separately. [FM-Q03](../questions/FM-Q03.md) |
| Geology | Does the date belong to material, assembly of an object or acquisition of a capacity? Assign each marker to the event it actually dates. |
| Metrology | In three of eight Fram station–stain pairs, area and count gave opposite directions. C09 counts changed with window and threshold, and were stable across the tested aligned sampling intervals. |
| Evolution | Does parent identity improve prediction beyond environment? Score independent held-out families with and without the parental trait. |

First validate observation windows and recovery on known histories. Then test memory of object, substrate and residual core using paired function, material provenance and the maximum contribution of old material. Finally test transmission of a variant through a separate lineage, with eligible opportunities counted in the field. Zero detections with unknown sensitivity leave the frequency unestimated.

S1 concerns systems built from constituents of existing life, S2 concerns formation from biosphere-derived material in nature, and S3 concerns material without biological provenance. Activation of an existing capacity by another organism's polymer is a control for interpreting S2. The reviewed histories do not yet follow a characterized precursor into a new hereditary mechanism. The rate of contemporary abiogenesis remains open.
