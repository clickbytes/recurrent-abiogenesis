# Does catalytic activity remember how a mineral surface formed?

Q-032 source check, 30 November 2026. In synthetic metal oxyhydroxides, preparation history can affect oxygen evolution at similar overall iron content. An isotope experiment also shows that iron from solution can replace iron in a working catalyst. The two findings come from different experiments. The open question is whether the activity difference persists in the same tracked object after replacement of the material responsible for it. [Q-032](../../../questions/Q-032.md)

## A measurable effect of preparation history

Ou and colleagues compared iron adsorbed onto a host film at constant potential with iron incorporated when the film was co-deposited. We compared the surface-adsorption and co-deposition groups in each panel at the closest reported Fe/host atomic ratios. Selection used composition alone. All activities below are the authors' means at 300 mV overpotential per **total iron** in the film, including interior iron. Their error bars are one standard deviation across triplicate measurements. [Ou et al., Fig. 3 and methods](https://pmc.ncbi.nlm.nih.gov/articles/PMC10673886/) · [original data, v1](https://doi.org/10.6084/m9.figshare.24197487.v1)

| Host | Fe/host %, surface and co-deposited | Activity per total Fe, s⁻¹, mean ± SD | Ratio of means | Workbook coordinates |
| --- | --- | --- | ---: | --- |
| Nickel | 5.09 and 4.88 | 10.40 ± 1.38 and 5.15 ± 0.244 | 2.02 | Figure 3a, A7:D7 and F2:I2 |
| Cobalt | 2.43 and 2.34 | 0.71 ± 0.078 and 0.23 ± 0.060 | 3.09 | Figure 3b, A2:D2 and G2:J2 |

These are comparisons between films at nearby compositions. Moving iron into less accessible sites changes the fraction of total iron that contributes to catalysis and can explain the difference. The workbook does not follow old and incoming iron in an individual particle. The ratios describe the selected pairs and do not estimate an effect across all compositions.

The [workbook](Raw%20Tabulated%20Data%20from%20Figures.xlsx) is the unchanged file 42460317 deposited by Ou and colleagues under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). The [comparison script](compare.py) compares six surface-adsorption rows with four co-deposition rows for nickel, and four with four for cobalt. The four later nickel rows belong to the cycling phase. Ordinary cell division also reproduces the two reported ratios (`C7/H2` and `C2/I2` on the respective sheets). [Figshare file record](https://api.figshare.com/v2/articles/24197487/versions/1)

## What the isotope and imaging measurements establish

| Primary record checked | Direct observation | What keeps the stronger question open |
| --- | --- | --- |
| Lutterman et al. (2009), Fig. 1 and SI | Labelled cobalt left a film in a cobalt-free electrolyte. On restoring the potential the authors observed “Reabsorption of the cobalt”. | The tracer could return from the film's own dissolved inventory. Fig. 2b measured incoming phosphate on an electrode series with a destructive endpoint. [Paper](https://doi.org/10.1021/ja900023k) · [SI](https://pstorage-acs-6854636.s3.amazonaws.com/4566892/ja900023k_si_001.pdf) |
| Chung et al. (2020), Fig. 2c–f and electrochemical methods | With ⁵⁷Fe supplied in solution, the Fe–Ni film lost its original ⁵⁶Fe and gained ⁵⁷Fe. The electrode retained high oxygen-evolution activity. | Each electrode was dissolved to measure its isotope inventory. The sequence of isotope measurements therefore spans different electrodes. No individual cluster has a trajectory of both isotope occupancy and function under two histories. [Paper](https://doi.org/10.1038/s41560-020-0576-y) · [full text, Fig. 2 and methods](https://canli.dicp.ac.cn/literaturereading/200610xuzhiqiang.pdf) |
| Yang et al. (2026), Fig. 1c–e, Fig. 5 and data availability | Microscopy follows identifiable cobalt hydroxide plates as they restructure. New deposits also form on the surrounding carbon. | Fig. 1c measures current across the electrode. The images alone cannot allocate it between a tracked plate and surrounding deposits. Iron-rich and iron-free electrolytes remain different during the comparison. [Paper and data availability](https://doi.org/10.1038/s41929-026-01636-2) |

## Which records to look for next

One starting point for the local activity measurement is a 2025 single-particle study of nickel hydroxide. The authors report mapping activity on particle edges and faces, alongside an oxygen-isotope experiment. Their tracer follows oxygen exchange. For the iron-replacement question the corresponding search target is that kind of local activity map paired with a metal tracer on the same identifiable plate. Reading level for this lead is the authors' abstract. [Primary abstract](https://pubmed.ncbi.nlm.nih.gov/40173336/)

Prioritise records of individual plates measured after two different preparation histories in a common final electrolyte, at the same potential and elapsed time. Look for a local activity reading, a way to tell fresh active material from the original inventory, and enough information to bound what the remaining old active sites could still do. A difference explained by the surviving original sites or by deposits on the support would give an ordinary materials explanation. A persistent difference after those checks would identify a candidate for chemical memory. Establishing transmission would require evidence from descendants.

This was a targeted pass. Search terms included `oxygen evolution dynamic stability active sites isotope 57Fe 56Fe electrolyte exchange`, `single particle cobalt hydroxide nanoplatelet iron incorporation before after common Fe-free electrolyte` and `Fe-free transferred electrolyte edge sites oxygen evolution cooperative Fe sites`. We checked the cited figures and methods and the Ou workbook. The comparison does not establish the absence of a qualifying record elsewhere or the frequency of origins in nature.

The [follow-up audit](iron-exchange/README.md) checks the Wei supplement, a common-electrolyte comparison, same-grain hematite imaging and iron exchange in natural lake sediment.
