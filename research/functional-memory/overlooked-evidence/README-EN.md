# Re-examining archived data and classifications — FM-003

Find material suitable for re-examining function. An unidentified object could reflect image quality, a missing reference, an unsuitable method, decomposition or an artefact. A classification error or new organism requires independent evidence. [Polish original](README.md)

## Initial resources

| ID | Resource and access | First task | Limitations |
| --- | --- | --- | --- |
| D01 | [WHOI/IFCB guide](https://whoigit.github.io/whoi-plankton/) and [dashboard](https://ifcb-data.whoi.edu/) | Check object sizes, versions, image access and classes unknown2, detritus, detritus_clear, fiber, mix and bad. Select known controls. | The class guide covers only part of the archive. The 3.5 million-plus figure and access reported in conversation require a specific release. Optical coverage cannot be assumed to include K01 nanoparticles. |
| D02 | [IODP Expedition 357](https://publications.iodp.org/proceedings/357/357title.html), [summary](https://doi.org/10.14379/iodp.proc.357.101.2017) | Identify images and maps of veins, fissures and cores with linked chemistry. About 57 m of core was recovered. | Fixed samples and photographs are snapshots. Access to physical samples follows repository rules and had not been obtained. |
| D03 | [Matreux 2024](https://doi.org/10.1038/s41586-024-07193-7), data and code identified in the publication | Retrieve a versioned separation and concentration dataset, reproduce the effect and uncertainty, compare with losses and the FM-A threshold. | Model fissures. No measurement of natural abiogenesis. |
| D04 | [ChemOrigins](https://chemorigins.bact.wisc.edu/), [pinned data](https://github.com/brunocuevas/chemorigins-data/tree/a08a1bf72ef8ddd22ea0bb993bd75724fb27f769) | Recover conditions for a small source-supported module, using FM-001/002 audits. | A reaction graph is insufficient. A missing entry leaves chemical feasibility open. |
| D05 | [PANGAEA](https://www.pangaea.de/) | Identify datasets for water/mineral chemistry, sediment samples and hydrothermal environments. Record DOIs and sample identifiers. | Portal only. No individual records were retrieved in FM-003. |
| D06 | [Wu 2016](https://doi.org/10.1038/srep28817) | Start with full text, supplements, source data and a citation search. | Parts of the results and methods were checked. Raw measurement tables were not recovered and functional renewal remains undemonstrated. |

## Search terms and fields

unknown particles, unclassified objects, unidentified structures, detritus, abiotic aggregates, unassigned peaks, artifacts, biomorphs, mineral-organic particles, colloids, chemical gardens, self-assembly, history dependence, functional memory, autocatalysis, adsorption, nucleation, phase separation, templating, chemical heredity, nanoparticle growth, serial filtration, vesicle selection.

Search colloid chemistry, mineralogy, geochemistry, microscopy, oceanography, systems chemistry, astrobiology and origins-of-life research. For each search record database, date, exact terms, years and language, inclusion/exclusion rule, deduplication, number of results and reading level. A single unsuccessful search leaves novelty open.

## Blinded image pilot (proposed)

After verifying access and optics, provisionally select 200 images from each of five prespecified classes — two uncertain/detritus classes, nonbiological material, a known biological object and a fifth control matched to the instrument. Five classes and 1,000 images are a pilot budget. Statistical power has not been calculated. Freeze final classes and sizes after checking availability and before assessment.

1. Record sample identifiers, instrument, settings, resolution, field of view, trigger thresholds, detectable size range and sample preparation.
2. Sample within classes with a fixed random seed. Retain cruise, time, sample and batch identifiers. Keep related images from one sample on the same side of a training/test split.
3. Blind the classes, storing original labels separately. Prespecify size, shape, boundaries, recurrence and possible artefacts. Use known controls and assess uncertainty. An image alone cannot support a “life” label.
4. If using algorithmic clustering, freeze the method and validate on separate samples. Report classification errors and an unresolved class.
5. Reveal the labels and compare. A recurrent object in independent samples warrants examining composition and time series. Independent origin remains a separate question.
6. Without dynamic data, record function and origin as unidentifiable from images. Where the instrument cannot cover the target size, close that application and seek a suitable archive.

### Observation record

ID | dataset/version | sample/event | original_label | blind_label | detector/size_range | image_or_signal_ref | conventional_explanation | unresolved_reason | available_time_series/composition | proposed_test | source_read_level | status.

Keep positive results, conventional explanations and all exclusions. Sample beyond apparently unusual cases. Illustrative images from search engines cannot substitute for source documentation.

## Status and next actions

The register is open. FM-003 involved no dataset downloads, image labelling, plot digitisation or physical sample request. Prioritise D06/K01 and D03/K06. D01 is a separate optical-scale pilot. D02/D05 help select samples and relate them to natural conditions. D04 remains a mechanistic resource.

[Candidates](../candidates/README-EN.md) · [Experiments](../experiments/README-EN.md) · [Source ledger](../SOURCES-FM003.md)
