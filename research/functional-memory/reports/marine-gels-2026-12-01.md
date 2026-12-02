# Marine gels from the surface to the seabed

1 December 2026 · K02 follow-up to [FM-007](fm007-linked-renewal.md)

**Does an individual natural gel retain its adhesion after replacement of the polymer responsible for it?** The archives reviewed here identify gel constituents, measure forces on individual particles and track a descending structure. They do not link those observations before and after exchange in a single gel. Two positive results change how to interpret an anonymous particle collected near the bottom. Deep-water prokaryotes can contribute to the local gel pool, and a recognizable structure made by an animal can reach the seabed.

## 1. Where did the near-bottom gel come from?

Northwestern Mediterranean profiles reached 2,300 m. Transparent exopolymer particle (TEP) signal correlated with turbidity in mesopelagic and bathypelagic samples (r = 0.54, 23 water-sample observations). In turbid near-bottom layers, TEP concentrations increased without a corresponding increase in particulate organic carbon. Polymer coatings or adhesion among mineral grains could contribute. Each observation integrated many particles. [Ortega-Retuerta et al., results and discussion](https://doi.org/10.3389/fmicb.2016.02159)

On the separate HOTMIX cruise, western Mediterranean water incubations showed net TEP production attributed to prokaryotes. The bathypelagic sample yielded 0.7 µg xanthan-gum equivalents per litre per day, in units of staining response. The contribution of this route to particles seen on the first cruise remains unknown. [HOTMIX methods and results](https://doi.org/10.1016/j.pocean.2019.03.002)

| Possible history | Discriminating field observation |
| --- | --- |
| Sinking from above | Intercept the particle above the bottom layer and follow its descent. Composition matched across separate samples gives weaker evidence. |
| Sediment resuspension | Align the turbidity change with near-bottom currents and compare particles with surface sediment and sinking material. Mineral content alone gives no direction of motion. |
| Local assembly | Follow dispersed material becoming a gel within a tracked parcel and identify its source. Locally secreted polymer can subsequently assemble without further cell action. |

These routes can occur in sequence. The last transport event and the first place of assembly have different observational requirements. Amino-acid isotope compositions from sediment traps at 150 and 250 m and the sediment beneath illustrate source discrimination at the level of mixed organic material. [Sediment-trap and core study, abstract](https://www.sciencedirect.com/science/article/abs/pii/S0016703723006178)

## 2. What changes with the stain in Fram Strait?

We reread four 2015 profiles from Busch et al., each covering 12 depths. At each station, 2,000 m is the sampled level immediately above the deepest observation. This exploratory spatial comparison uses published technical means. Alcian blue primarily reveals acidic polysaccharides (TEP), and Coomassie stain reveals protein-containing material (CSP). The stains were applied separately. A particle can contain both classes. [Microscopy methods](https://doi.org/10.3389/fmars.2017.00166)

| Station | Deepest sample (m) | TEP/ml, 2,000 m → deepest | CSP/ml, 2,000 m → deepest | Bacteria/µm² at deepest level, TEP / CSP |
| --- | ---: | ---: | ---: | ---: |
| Central | 2,409 | 212 → 485 | 161 → 231 | 0.1 / 0.2 |
| Western | 2,526 | 486 → 619 | 131 → 394 | 0.1 / 0.8 |
| Northern | 2,613 | 470 → 457 | 143 → 252 | 0.1 / 0.2 |
| Southern | 2,284 | 741 → 954 | 183 → 550 | 0.3 / 5.9 |

Deepest-sample counts were higher for CSP at all four stations and for TEP at three. At the northern station the sign depended on the stain. At the southern station CSP were less numerous than TEP but carried more bacteria per unit area. Without uncertainty for each comparison, the small northern TEP difference has no established significance. Bacterial availability, growth and contact time can all influence colonization. Predicting later adhesion from an individual particle's history needs a trajectory and a force measurement.

Busch, Endres, Iversen, Michels, Nöthig and Engel (2017), CC BY 3.0. Run `python research/functional-memory/analysis/marine-gels/fram_profiles.py` from the repository root. [Data and script](../analysis/marine-gels/) · [Central](https://doi.org/10.1594/PANGAEA.883755) · [Western](https://doi.org/10.1594/PANGAEA.883758) · [Northern](https://doi.org/10.1594/PANGAEA.883759) · [Southern](https://doi.org/10.1594/PANGAEA.883760)

## 3. Sediment, diatom mats and the age of an adhesive polymer

Taylor et al. reported microbial use of the entire added pool of labelled extracellular polymeric substances (EPS) within 30 hours in their sediment. Carbon enrichment in bacterial biomarkers was detectable by six hours. The denominator was the added EPS pool. The mass balance cannot apportion the adhesive force of an old core in one gel. Miyatake et al. followed carbon fixed during photosynthesis in a natural mat into secreted carbohydrates and bacterial biomass, using pieces of sediment as the sampling units. [Taylor et al.](https://doi.org/10.4319/lo.2013.58.4.1463) · [Miyatake et al.](https://www.vliz.be/imisdocs/publications/264043.pdf)

Antibodies to a fucose-containing sulfated polysaccharide (FCSP) detected this constituent in particulate material during a diatom bloom. PANGAEA 924287 contains date, fraction, extraction and BAM1–BAM4 antibody signals. In the separate coastal sediment archive 979912, BAM1 signal belongs to a sample and core depth interval. The headers establish a common marker across distinct sample identifiers. An old polymer can retain the same epitope. [Vidal-Melgosa et al., Fig. 1 and methods](https://doi.org/10.1038/s41467-021-21009-6) · [Bloom archive](https://doi.org/10.1594/PANGAEA.924287) · [Sediment cores](https://doi.org/10.1594/PANGAEA.979912)

Bar-Zeev et al. measured force on a thin conditioning film. The atomic force microscopy (AFM) probe stuck or broke on thick patches. Yamada et al. linked images and adhesion for individual marine particles. Their scans are indexed by acquisition date. Rinsing may preferentially retain strongly attached particles, raising the observed lower end of adhesion. No polymer-age measurement accompanies the scan. [Bar-Zeev et al., Fig. 3](https://doi.org/10.1073/pnas.1203708109) · [Yamada et al.](https://doi.org/10.1029/2026GL122474) · [AFM file inventory](https://zenodo.org/records/18847316)

A decisive record would link the force before and after exchange, the amount of old active constituent remaining and an empirical upper bound on the force that residue can supply under the measured conditions. If the measured force exceeds that bound after accounting for both uncertainties, quantify the contribution of ready-made polymer supplied by water or cells. This separates replacement of material from a history-dependent organization. [FM-007 criteria](fm007-linked-renewal.md)

## 4. How long does a discarded larvacean house remain recognizable?

Rife and Rock followed one sinking house by underwater vehicle for **34.2 minutes**, ending at the seabed. The track starts after descent had begun, so it sets a lower bound on recognizability. Neither abandonment nor ultimate disintegration was timed. Cargo retention and continued descent are distinct from active filtration by an animal pumping water in an occupied house. [Rife and Rock, Table 1 and Fig. 4](https://web.stanford.edu/group/arl/cgi-bin/drupal/sites/default/files/public/publications/RifeR%202002.pdf) · [Katija et al., filtration measurements](https://pmc.ncbi.nlm.nih.gov/articles/PMC5415331/)

The **six hours** in Silver et al. are a calculated transit time over an average 200 m at an assumed 800 m/day. Mechanical persistence after abandonment would require a known departure time and a repeated functional readout such as retention of previously identified cargo. [Silver et al., 100–500 m layer](https://doi.org/10.4319/lo.1998.43.3.0498)

## Seven questions for an individual structure

| Question | Existing observation | Discriminating measurement |
| --- | --- | --- |
| Identity | One house was tracked during descent. Fram profiles identify water samples. | Track one gel across exchange, recording mergers, breakup and loss of visibility. |
| Function | AFM measures adhesion on selected particles. FCSP has a chemical marker. | Link a change in the constituent to force under comparable probe contact on the same particle. |
| Exchange | The reviewed records lack paired active-polymer age and adhesion. | Bound the maximum force of the residue and carry both measurement uncertainties. |
| Source | Animal secretion, diatom polysaccharide production and deep microbial TEP production are documented. | Distinguish imported material, cellular secretion and local assembly from simpler precursors. |
| Memory | Stress history affects model marine-snow mechanics. | Compare histories at the same endpoint conditions after accounting for shear, core, supply and colonization. |
| Inheritance | Model aggregates break into fragments. | Follow parent, fragment and the next cycle, testing function against fresh assemblies in the same water. |
| Frequency | Sample, scan and break counts have different denominators. | Count independent eligible transitions, observation time, tracking losses and detection probability. An environmental rate additionally needs volume-time. |

Song, Burd and Rau documented trajectories up to breakup and counted 205 breaks across their materials. Those events supply a mechanical comparison. Transmission of function through the next cycle was outside the observation window. [Fig. 5 and methods](https://doi.org/10.3389/fmars.2023.1224518)

**Scope.** Searches covered the four marine settings, gel adhesion, AFM, isotope tracing, FCSP and abandoned houses. We reanalysed four Busch tables, checked fields in two chemical archives, inspected the AFM file description and read the indicated methods, results, figures or abstracts. The missing paired measurement refers to these sources. The relevant questions remain [controls](../questions/FM-Q10.md), [origin of material](../questions/FM-Q13.md) and [fragment fate](../questions/FM-Q21.md).
