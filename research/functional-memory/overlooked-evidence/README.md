# Archaeology of data and classification — FM-003

**Aim:** to find material suitable for re-examining function, not to announce classification errors or new organisms automatically. A lack of identification may result from image quality, absence of a reference, an inadequate method, decay or an artefact.

## Starting resources

| ID | Resource and access | First work | Limitations |
| --- | --- | --- | --- |
| D01 | [WHOI/IFCB guide](https://whoigit.github.io/whoi-plankton/) and [IFCB dashboard](https://ifcb-data.whoi.edu/) | Check sizes, versions, access to the image set, classes unknown2, detritus, detritus_clear, fiber, mix, bad; select known controls. | The class guide is not itself the full dataset; the number of images and access to the 3.5 million+ mentioned in the conversation need to be pinned to a specific version. The optical range does not allow observation of the nanometre-scale particles of K01 to be assumed. |
| D02 | [IODP Expedition 357](https://publications.iodp.org/proceedings/357/357title.html), [summary](https://doi.org/10.14379/iodp.proc.357.101.2017) | Identify images and maps of veins, fractures and cores, and associated chemical data; the expedition recovered about 57 m of core. | Preserved samples and photographs are snapshots, not a course of development; access to physical samples is governed by the repository's rules and was not obtained. |
| D03 | [Matreux 2024](https://doi.org/10.1038/s41586-024-07193-7), data and code indicated with the publication | Download the version of the data on separation and concentration; reproduce the effect and its uncertainties, set them against losses and the FM-A threshold. | Model fractures; not a measurement of natural abiogenesis. |
| D04 | [ChemOrigins](https://chemorigins.bact.wisc.edu/), [pinned data](https://github.com/brunocuevas/chemorigins-data/tree/a08a1bf72ef8ddd22ea0bb993bd75724fb27f769) | Fill in conditions for a small, source-justified module; use the FM-001/002 audits. | A reaction graph is not enough; absence of an entry is not chemical impossibility. |
| D05 | [PANGAEA](https://www.pangaea.de/) | Find specific datasets on water and mineral chemistry, sediment samples and hydrothermal settings, then record DOIs and sample identifiers. | A portal, not a curated dataset; no specific records have been downloaded yet. |
| D06 | [Wu 2016](https://doi.org/10.1038/srep28817) | First the full text, supplements, source data and a citation search. | Parts of the results and methods were checked; tables of raw measurements were not recovered; renewal of function was not shown. |

## Search terms and areas

unknown particles, unclassified objects, unidentified structures, detritus, abiotic aggregates, unassigned peaks, artifacts, biomorphs, mineral-organic particles, colloids, chemical gardens, self-assembly, history dependence, functional memory, autocatalysis, adsorption, nucleation, phase separation, templating, chemical heredity, nanoparticle growth, serial filtration, vesicle selection.

Search sources in colloid chemistry, mineralogy, geochemistry, microscopy, oceanography, systems chemistry, astrobiology and origin-of-life research. For each query: database, date, exact words, range of years and language, inclusion/exclusion rule, deduplication, number of results and stage of reading. Do not infer the novelty of the project from the absence of a result in a single search engine.

## Blind image pilot (plan, not carried out)

After confirming availability and optics, preselect 200 images from each of five predefined classes: two types of uncertain/debris, non-biological material, a known biological object, and a fifth control class matched to the instrument. The proposal of five classes and 1000 images is a pilot budget, not a computed statistical power. The final classes and counts must be frozen before evaluation, after availability is checked; avoid changing criteria after the results.

1. Record sample identifiers, instrument, settings, resolution, field of view, trigger thresholds, range of detectable sizes and sample preparation.
2. Randomise within classes with a fixed seed; keep cruise, time, sample and batch identifiers. Do not split linked images of the same sample between training and test sets.
3. Hide the classes from the evaluation (keep the original labels in a separate table). Fix the morphological criteria before review: size, shape, boundaries, repeatability, possible artefact; use known controls and an assessment of uncertainty. Do not assign the label “life” on the basis of an image.
4. If algorithmic clustering is used, freeze the method and validate it on separate samples. Report assignment errors and an unresolved class, not a ranking of biological unusualness.
5. Reveal the labels and compare the results. A repeatable object recognised in different independent samples justifies checking data on composition and time; it does not prove the formation of new life.
6. If there are no dynamic data, record that function and origin cannot be resolved, rather than inferring them from the image. If the instrument does not cover the sizes of the objects sought, close this application and look for suitable archives.

### Recording format for each observation

ID | dataset/version | sample/event | original_label | blind_label | detector/size_range | image_or_signal_ref | conventional_explanation | unresolved_reason | available_time_series/composition | proposed_test | source_read_level | status.

Keep positive results, ordinary explanations and all exclusions. Do not collect only suspicious examples. Do not replace source documentation with illustrative images from a search engine.

## Current state and next actions

The register is open; no dataset download, image labelling, digitisation of plots or request for samples was carried out in FM-003. Priority: D06/K01 and D03/K06; D01 is a separate pilot at optical scale; D02/D05 help select samples and link them to natural conditions. D04 remains a mechanistic resource.

See [candidates](../candidates/README.md), [experiments](../experiments/README.md), [source register](../SOURCES-FM003.md).
