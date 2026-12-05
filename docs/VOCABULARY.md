# Vocabulary of likeness

## 0. Status and purpose

This is a controlled vocabulary for statements that rest on likeness: two things look alike, read alike or act alike, and a claim follows. It is adopted by decision in each repository that uses it. It is not a claim about the world, and nothing in it is evidence. It is a tool that warns and never blocks: a record that omits a cause is flagged, not refused.

It extends Line 14 ([manuscript/26-line-14-the-vocabulary-is-an-instrument.md](../manuscript/26-line-14-the-vocabulary-is-an-instrument.md)). Section 26.1 there audits the historical terms (primordial soup, replicator, contamination and others). Section 26.3 audits the paper's own worst words. This file does not repeat either. It turns to the words of likeness: homology, convergence, twin, new, arise.

**Rule.** Every claim that rests on likeness names a cause (Section 1) and the dimensions (Section 2) in which the likeness was observed. Where no cause can be named, the record says *unresolved* (Section 5).

The repository's convention is that a term is defined where it is introduced; this file is that place of introduction for the words of likeness, adopted by decision.

Used in: recurrent-abiogenesis, origins-of-organization, lifeform-wannabies, fate-of-carbon, recurrent-abiogenesis-supplement.

## 1. Six causes of likeness

| ID | Name | Meaning | What would exclude it |
| --- | --- | --- | --- |
| I | Homology | The likeness is inherited from a common ancestor (common descent). | Characters that do not map onto one genealogy; a shared feature absent from the intermediate lineages; a tree that places the two apart with the feature arising twice. |
| II | Xenology | The likeness arrived by transfer between lineages: horizontal gene transfer, introgression, endosymbiosis, capture. | Congruence of the gene's history with the genome's; no transfer signal (composition, flanking regions, mobile elements); a closed system with no donor. |
| III | Homoplasy | The likeness arose independently in separate lineages: convergence, parallelism, reversal. | A shared derived state with a continuous history; a transfer or ancestry route that explains it more simply; a shared detail that function does not force. |
| IV | Abiotic mimicry | Something life-like without life. | A chemical or isotopic signature that abiotic routes do not give; a contingent feature that function does not fix; a null experiment under the same conditions that fails to reproduce it. |
| V | Method artefact | The method produced or merged the likeness: contamination, chimeric assembly, long-branch attraction, compositional bias, a filter that cannot see. | A second, independent method that agrees; a stated detection floor; a negative control. |
| VI | Catalogue and time artefact | The record is incomplete, mis-ranked, mis-named or dated badly: lumping, splitting, range ends, the age of the observation. | A complete or randomised sample; a stated naming rule; a dated archive. |

Plainly: **an independent start of life is an extreme case of III** (by extension; homoplasy normally presumes a shared tree). Claiming it requires excluding I, II, IV, V and VI. A candidate that has not had all five excluded is *unresolved*, not an independent start.

Any cause is assigned only with the rivals not excluded listed beside it. Assigning I with II open is allowed when the evidence for I is stated, as in Section 6. The same allowance applies to III.

## 2. Nine dimensions

| ID | Dimension | What is compared | A typical method | Known blind spot |
| --- | --- | --- | --- | --- |
| D1 | Sequence | Order of residues or bases | Alignment, ANI, phylogeny | Homology fades with distance; detection depends on the database |
| D2 | Structure | Fold, architecture | Structural search, clustering | Same fold does not prove descent; unannotated clusters remain |
| D3 | Function | What it does | Assay, annotation | Different solutions to one function are common |
| D4 | Morphology | Shape, size, texture | Microscopy, tomography | Abiotic forms copy biological ones; preservation changes shape |
| D5 | Chemistry | Lipids, chirality, isotopes, elements | Mass spectrometry, isotope ratios | Abiotic routes overlap; diagenesis rewrites it |
| D6 | Space | Where each occurs | Sampling, mapping | Sampling is uneven; unsampled sites read as absent |
| D7 | Time | Age, order, duration | Geology, clocks, archives | Clocks lack calibration; absence of record is not absence |
| D8 | Scale | Size and rate | Filtration, counting | A size filter selects what it passes |
| D9 | Name | How it is filed | Taxonomy, nomenclature | Names follow convention, not descent |

## 3. Terms

Each entry gives the dimensions, a definition, an example, the standard test, what excludes the cause, and rivals (required for cause III). "House" means house vocabulary, no citation. Reading levels are in Section 9.

### Cause I: homology

| Term | Dim | Definition and example | Standard test | Excluded by | Source |
| --- | --- | --- | --- | --- | --- |
| Orthology | D1 | Genes that diverged by speciation. House definition. Example: the same gene in two species, traced along the species tree. | Reciprocal best match; gene tree against species tree | Gene tree that splits before the species do | House |
| Paralogy | D1 | Genes that diverged by duplication. House definition. Example: two genes in one genome from one ancestral copy. | Gene tree with a duplication node | No duplication node; transfer explains the pair | House |
| Deep homology | D1 D3 | Shared regulatory circuits underlie structures that evolved independently. Examples in the abstract: eyes, tetrapod limbs, beetle horns. It joins I (the circuit) with III (the structure). Rivals (for the structure): II; IV; V; VI. | Comparison of regulatory genes across phyla | Circuit not shared; circuit itself independently built | shubin2009 (abstract) |
| Stasis, living fossil | D4 D7 | Little visible change over a long span. House. A form match does not give an age and does not show a lineage. | Dated series of forms | Mis-grouping of look-alikes (VI); a different lineage with the same form (III) | House |
| Disjunct distribution | D6 | A lineage or sequence found in widely separated places. Example: *Desulforudis audaxviator* in South Africa, the USA and Russia, ANI above 99.5% (results text of the paper; its abstract says 99.2%). | Pairwise genome identity against distance | Recent transfer; contamination | becraft2021 (full text) |
| Vicariance | D6 D7 | Distribution split by a barrier, not by movement. Example: the authors favour separation during the breakup of Pangea; this is an argument from tectonics, not a clock result. | Match of the split to a dated barrier | Dispersal; a clock that gives a younger age | becraft2021 (full text) |
| Cosmopolitanism | D6 | A taxon or sequence found nearly everywhere. Example: 912 identical unique ITS2 sequences at both poles, with 55.1% of unique sequences endemic to one region. | Sampling at many sites; distance against dissimilarity | Marker too conserved; dispersal not tested | segawa2018 (full text) |

### Cause II: xenology

| Term | Dim | Definition and example | Standard test | Excluded by | Source |
| --- | --- | --- | --- | --- | --- |
| Xenology | D1 | Genes related by transfer between lineages. House definition. | Gene tree against species tree; composition | Congruent histories | House |
| Horizontal gene transfer | D1 | Gene passage between lineages outside descent. House. | Atypical composition, patchy distribution, tree conflict | Vertical history fits all data | House |
| Introgression | D1 | Gene flow between close lineages by hybridisation. House. | Locus trees that differ from the species tree | One tree fits all loci | House |
| Endosymbiosis | D1 D4 D5 | One lineage lives inside another and its genes merge with the host's. House. | Organelle genes nested within a free-living clade | No free-living relative of the organelle | House |
| Capture | D1 D5 | A protocell that takes up nucleic acids of existing life carries homologous genes, so every homology-based criterion misses it by construction. Only its chemical core (membrane, cofactors, energy) could distinguish it. Project conjecture, not a standard term. Its only test is the chemical core; until that test is specified, Capture cannot be used to explain away a D1 same. | Search for a core that does not map to known life | Core matches known life | House (project facts) |

### Cause III: homoplasy

Every entry in this group lists rivals. A claim of III stands only as far as the rivals are excluded.

| Term | Dim | Definition and example | Standard test | Excluded by | Rivals | Source |
| --- | --- | --- | --- | --- | --- | --- |
| Convergence | D3 D4 | Unrelated lineages reach a similar state under similar pressure. House. | Tree placing the lineages apart; different underlying detail | Common ancestry of the state | I common state; II transfer; IV abiotic form; V tree artefact; VI mis-grouping | House |
| Parallelism | D1 D3 | Related lineages reach the same state separately, from a shared starting point. House. | A tree showing separate changes at the same site | One change in the common ancestor | I one early change; II transfer; IV abiotic route to the same state; V alignment error; VI sampling | House |
| Reversal | D1 D4 | A lineage returns to an ancestral state. House. | A tree showing the state lost, then regained | The state never left | I retained state; II re-acquisition; IV abiotic route to the same state; V artefact; VI missing intermediates | House |
| Analogy | D3 | Same function without shared descent. Defined for enzymes as evolutionarily unrelated proteins catalysing the same reaction. | Same function, no detectable similarity | Remote homology found | I remote homology; II transfer; IV abiotic route to the same state; V method blind to homology; VI incomplete database | omelchenko2010 (abstract) |
| Non-homologous isofunctional enzymes | D2 D3 | Unrelated proteins with one reaction. Example: 185 EC nodes with two or more structurally unrelated proteins, 74 of them from the 1998 list of 105. Over-represented folds are TIM-barrel and Rossmann. | Same EC number, different folds | Fold search joins them | I remote homology; II transfer; IV abiotic route to the same state; V search sensitivity; VI annotation error | omelchenko2010 (abstract) |
| Degeneracy | D2 D3 | The ability of structurally different elements to perform the same function or yield the same output (Edelman and Gally's definition; no other claim is drawn from it). | Different structures, same output | Elements share structure | I divergence from one form; II transfer; IV abiotic route to the same state; V assay too coarse; VI under-sampled alternatives | edelmangally2001 (abstract) |
| Non-orthologous gene displacement | D3 (D1 unlike) | Unrelated or non-orthologous genes do one job in different lineages. Not transfer; listed for its D3 likeness without D1 likeness. Example: the replication proteins sorted into four categories, with replicative polymerases and primases in the non-homologous group. | Same function with no detectable similarity | Hidden similarity found by deeper search | I remote homology; II transfer; IV abiotic route; V search blind to homology; VI incomplete database | koonin1996 (metadata only; no example is taken from it); leipe1999 (abstract) |
| Multiple realizability | D3 | One function or state implemented by several different substrates. House. | Two implementations in one test | Only one implementation exists | I descent from one form; II transfer; IV abiotic implementation; V assay limit; VI one implementation not yet found | House |
| Equifinality | D3 D5 | Different routes reach one end state. House. | Different histories, one outcome | Routes are not independent | I shared route; II transfer; IV abiotic route; V artefact; VI missing history | House |

### Cause IV: abiotic mimicry

| Term | Dim | Definition and example | Standard test | Excluded by | Source |
| --- | --- | --- | --- | --- | --- |
| Biomorph | D4 | An abiotic structure of biological shape. Example: sulfur in tubular and spherical organic structures that self-assemble in sulfide gradients without biological activity. | Reproduce under abiotic conditions | The abiotic route cannot give the form | cosmidis2016 (abstract); nims2021 (abstract) |
| Pseudofossil | D4 | A structure taken for a fossil that is not one. House vocabulary. Example: structures in the Apex chert reinterpreted as secondary artefacts from amorphous graphite in hydrothermal vein chert; the authors write that "there is no support for primary biological morphology" (a fragment of a longer sentence). | Context, composition and abiotic reproduction | Primary biological context | brasier2002 (abstract) |
| Dubiofossil | D4 | A structure that cannot be assigned to biology or to artefact. House vocabulary. The three-way term (microfossil, dubiofossil, pseudofossil) is in use in sugitani2007. | Ranking by context, setting and chemistry | A decisive measurement | sugitani2007 (metadata only) |
| Chemical garden | D4 D5 | Inorganic self-assembled structures. Example: silica-coated carbonate filaments with curved, helical forms, similar to supposed microfossils; the abstract states that abiotic, morphologically complex microstructures identical to accepted biogenic materials can be synthesised inorganically. | Synthesis under plausible conditions | The synthesis fails in the setting | garciaruiz2003 (abstract) |
| Ambiguous biosignature | D4 D5 | A feature that biology and abiotic routes both give. Example: carbonate globules, magnetite and PAHs read as possible relic activity, with the abstract noting that inorganic formation is possible. | List of abiotic routes against the data | Discriminating measurement | mckay1996 (abstract) |

### Cause V: method artefact

| Term | Dim | Definition and example | Standard test | Excluded by | Source |
| --- | --- | --- | --- | --- | --- |
| Long-branch attraction | D1 | A tree artefact in which long branches group. The 1978 paper treats cases in which parsimony is positively misleading; the term is not taken from it. | Remove long branches; other methods | Stable placement under other methods | felsenstein1978 (title and existence only) |
| Compositional bias | D1 D5 | Similar base or residue composition mistaken for relatedness. House. | Composition-corrected trees | Likeness persists after correction | House |
| Chimeric assembly | D1 | A sequence joined from more than one source. House. | Coverage and read-pair checks | Continuous long reads | House |
| Contamination | D1 | See Line 14, 26.1. Here: it is the V rival to any D1 match (Section 7). | Controls and a stated detection floor | Floor stated and not crossed | hill1983, biebricher1986 (abstracts) |
| Homology-blind detection | D1 D2 | A method that cannot see a relation, so a related thing looks new. Example: Foldseek clustering of the AlphaFold Database gave 2.30 million non-singleton clusters, 31% lacking annotation, covering about 4% of the proteins (denominators differ). | Structure search where sequence fails | Search finds the relation | barriohernandez2023 (abstract) |

### Cause VI: catalogue and time artefact

| Term | Dim | Definition and example | Standard test | Excluded by | Source |
| --- | --- | --- | --- | --- | --- |
| Cryptic or sibling species | D4 D9 | Distinct lineages filed as one because they look alike. House. Example from the project's facts: *Paramecium aurelia* with 14 sibling species. | Sequence or mating tests | The lineages share one gene pool | House (project facts) |
| Morphospecies, form taxon | D4 D9 | A group defined by form alone. House. | Genealogy compared with form | Form tracks descent | House |
| Polyphyly | D9 | A named group whose members have separate origins. House. | Tree | Single origin | House |
| Paraphyly | D9 | A named group that omits some descendants of its ancestor. House. | Tree | All descendants included | House |
| Lazarus taxon | D7 D9 | A taxon that vanishes from the record and reappears. The term is commonly attributed to Jablonski (1980s); its origin is unverified here. | Dated records and a gap | Record gap explained; a different lineage (see Elvis taxon) | fara2001 (review, metadata only) |
| Elvis taxon | D4 D7 | A look-alike that replaces an extinct taxon through convergence. It presumes homoplasy (III), so rivals are required: I a Lazarus return; II transfer; IV pseudofossil look-alike; V mis-dated sample; VI sampling gap. | Lineage test, not form | Descent from the original | erwindroser1993 (secondary) |
| Zombie taxon | D7 | A taxon recorded after its extinction, for example by reworked fossils. House. | Check for reworking | In-place dating | House |
| Ghost lineage | D7 | A lineage implied by a tree but absent from the record. House. | Tree against dated record | A tree that does not require the gap, or a find that fills it | House |
| Signor–Lipps effect | D7 | Incomplete sampling puts last occurrences before true extinction, so a sudden extinction looks gradual. Sparse sampling also pushes first occurrences later (house definition). | Range-end confidence intervals | Dense sampling | signorlipps1982 (secondary); strausssadler1989 (metadata only) |
| Pull of the Recent | D7 | Complete sampling of living biota extends ranges to the present and inflates apparent diversity toward the present. House definition. | Sampling correction | Even sampling | House |
| Splitting versus lumping | D9 | Splitting divides one lineage into names; lumping merges many. Example: *Pyrococcus furiosus*, *horikoshii* and *abyssi* are classified apart as look-alikes (project facts). Hiding an independent origin needs lumping. | Naming rule against genealogy | A rule that follows descent | House (project facts) |

That is 42 entries: 7 in I, 5 in II, 9 in III, 5 in IV, 5 in V and 11 in VI.

## 4. Senses of general words

A word keeps its place. A claim names the sense.

**origin**

- `origin:chemical`: the first formation of a replicating system from chemistry. "Origin of the first cell."
- `origin:lineage`: where a lineage descends from. "The origin of this clade."
- `origin:detection`: the first time something is seen. "Its origin in the record."
- `origin:event`: a single dated change. "The origin of the helix."
- `origin:provenance`: where material or a sample came from. "Of living origin"; "environment of origin."

**independent origin**

- `independent:from-nothing`: formed with no ancestor of any kind.
- `independent:from-lineage`: a separate arrival at one state.
- `independent:detection`: no found link, for now.

**heredity, inheritance**

- `heredity:sequence`: copying of the string. "The sequence is inherited."
- `heredity:composition`: carry-over of what a thing is made of. "The membrane lipid is inherited."
- `heredity:material-carryover`: matter passed on. "Carry-over in dilution."
- `heredity:site`: the place or niche is kept. "A pore holds the lineage."
- `heredity:limited`: a heritable difference drawn from a small, closed set of states, so it cannot evolve without limit. "Two cores; a prion strain." (Maynard Smith and Szathmáry 1995, not checked here.)
- `heredity:unlimited`: a heritable difference drawn from a set too large to be explored, as in sequences. "Template copying of long strings."
- `heredity:attribute-by-classification`: an attribute such as age is passed to a thing by the group it is filed in, not by descent. "A recent beginning filed into an old group inherits that group's age." This is not heredity in any biological sense; it is a cause-VI artefact.

**lineage**

- `lineage:genealogical`: a chain of descent shown. "Same lineage by shared spacers."
- `lineage:operational`: a series defined by an assay. "The tracked line."
- `lineage:unit`: a lineage as a counted unit or category in a model or tally. "Lineage compartment"; "counts of lineages." It differs from `lineage:operational`: that sense is one tracked series, this one is a bin that is counted.

**alive, living**

- `alive:itself-living`: the thing itself is a living system.
- `alive:made-by-living`: a product of living things. "A biogenic mineral."
- `alive:containing-living`: contains living cells. "A living sample."
- `alive:reference-class`: living things as the class a comparison is made against. "The amino acids that living things use."

**new**

- `new:to-nature`: it did not exist before.
- `new:to-catalogue`: it was not in the database.
- `new:to-observer`: it was not known to the reader.
- `new:within-lineage`: a new variant, gene or strain arising inside an existing lineage. "New genes form inside existing genomes."
- `new:unit-from-existing`: a new unit of propagation formed from pre-existing, possibly biological, material. "A new replicon assembled from parts of existing ones." Rivals: II (capture or transfer of an existing unit); I (descent of the unit itself from an existing one).

Mapping to the four meanings of *new* in Section 1.4 of the paper: new to science corresponds to `new:to-catalogue` or `new:to-observer`; a new heritable state or variant to `new:within-lineage`; abiogenesis in the strong sense to `new:to-nature`. The third meaning, a new unit of propagation formed from pre-existing material, corresponds to `new:unit-from-existing`.

**arise**

- `arise:formed`: it came into being. "It arose in the pore."
- `arise:detected`: it appeared in the data. "It arose in the later run."

**twin**

- `twin:inherited`: same cause I or II.
- `twin:homoplast`: same cause III.
- `twin:artefact`: same cause IV, V or VI.

**Pairing rule.** A sentence such as "no independent origin has been observed" is annotated with both IDs: `independent:detection` plus `origin:chemical` (or `origin:lineage`). The pair, not either alone, carries the meaning. When context does not decide between senses, write `ambiguous`; forcing a single sense is an error.

A sentence that moves between senses without saying so is the warning case. Four IDs overlap: `origin:detection`, `arise:detected`, `new:to-observer` and `independent:detection`. Prefer `arise:detected` for appearance in data and `new:to-observer` for the observer's novelty.

## 4a. Terms of flow

Added 5 December 2026 for the frame of flows of organization, which is a proposal in half-life-3 (its docs/FRAME.md) and is not adopted by the author. These terms let a record say *what moved, how fast, and against which null*, instead of what exists. `tools/vocab_lint.py` does not yet flag them.

- **stock**: the number or amount of objects at one rung of organization at one time. An empty stock refutes a continuous process only through the rule below.
- **flow** (or **flux**): the rate at which matter moves between rungs, in either direction. It is measured with a label (¹³C, ¹⁵N, ⁵⁷Fe) or a clock (bomb ¹⁴C, ²¹⁰Pb, ¹⁴C), and it is stated against a null: a structure formed fresh under the same conditions, or passive transfer.
  - **upward flow**: from a lower rung to a higher one. The quantity claims about flows in nature are made of.
  - **turnover**: replacement of the material of a structure. It is read from the shape of a bomb-pulse profile only if a reservoir offset is fixed independently.
  - **exchange**: material entering and leaving a structure while it persists.
- **lifetime**: how long an object stays at a rung. **Stock = flux × lifetime**: a search at stated sensitivity that finds far fewer objects than this product predicts counts against the models with flows.
- **threshold**: a value of a driving variable past which a flow switches on. It is claimed only when a model with a breakpoint beats a smooth model across at least two decades of the variable.
- **drive**: the supply of energy or of cycling that a flow may depend on: light, chemical disequilibrium, radiolysis, wet–dry or freeze–thaw frequency. A claim states which drive, and its measured rate.

## 5. Unresolved

*Unresolved* is a category modelled on the dubiofossil (a house definition; no cited definition). It is the honest default when a cause cannot be named. Unresolved is the default for every likeness claim, in either direction, until one cause is named with its rivals listed. A record that says *unresolved* states:

1. the causes excluded, with the method for each;
2. the causes not excluded;
3. the measurement that would decide, and its limit;
4. the exit criterion: the result that moves the record to a named cause, or to *dropped*.

A record that cannot state the first and third is not unresolved but unexamined.

## 6. The twin vector

A record for a pair or a candidate. Each of D1 to D9 is `same`, `different` or `unknown`, with method and limit. Then the cause: I to VI, or `unresolved` with causes excluded.

Filled example. The pair is two *Candidatus Desulforudis audaxviator* genomes from distant sites (Becraft et al. 2021, full text).

| Dim | Value | Method | Limit |
| --- | --- | --- | --- |
| D1 | same | ANI of all pairwise comparisons above 99.5% | Completeness of single amplified genomes was from under 1% to 67%; the abstract states 99.2% |
| D2 to D5 | unknown | not assessed here | not compared |
| D6 | different | South Africa, USA, Russia; 755–3,402 m at the US and South African sites; Russian depth not stated | Sampling only at these boreholes |
| D7 | unknown (age) | Tectonic argument favours 165 to 55 Ma; clock estimate by Karnachuk et al., as reported in becraft2021 (full text), about 2800 to 3.1 million years; karnachuk2019 not read | The first is not a clock result; the clock rate is borrowed from *Sulfolobus* |
| D8 | unknown | not assessed here | |
| D9 | not assessed | | |
| Cause | I | Shared CRISPR spacers (138) and phage contigs | Establishes descent, not age; II not excluded by name, though shared spacers make it less likely |

Blank template.

| Dim | Value (same / different / unknown) | Method | Limit |
| --- | --- | --- | --- |
| D1 sequence | | | |
| D2 structure | | | |
| D3 function | | | |
| D4 morphology | | | |
| D5 chemistry | | | |
| D6 space | | | |
| D7 time | | | |
| D8 scale | | | |
| D9 name | | | |
| Cause | I / II / III / IV / V / VI / unresolved (excluded: ...) | | |

## 7. What an independent start would look like in the vector

An independent start predicts a pattern. It should be **same** in the function-forced dimensions (D3, D4, sometimes D5) and **different** in every contingent one (D1, contingent D5, history). Two ways the pattern can be missed:

- **Homology-blind detection** (V). The candidate is real but the method cannot see its sequence or fold, so it is filed as unannotated and never compared.
- **Capture** (II). The candidate took up nucleic acids of existing life, so its D1 reads *same* and it is filed as homology.

Two ways the pattern can be falsely met: (a) homology-blind detection (V): D1 reads different because the method cannot see a remote homolog; (b) abiotic mimicry (IV) or convergence (III): D3, D4 or D5 read same because another route gives the form. Meeting the pattern only moves a candidate to unresolved; the five exclusions of Section 1 still apply.

Two limits:

- **recurrent-abiogenesis Supplement E.3.** E.3 reads the de novo replicator experiments as showing that the sequence that emerges is set by the conditions of the reaction. If so, two independent origins under similar conditions could share sites that look neutral, so the neutral-site test discriminates only where the candidates arose under conditions different enough to have driven different sequences. That is E.3's own reading, not a statement of Biebricher et al. De novo Qβ products were reported as RNA species of defined lengths that differ between experiments (biebricher1986), and were argued to be contaminating template (hill1983). The dispute also shows that a D1 match in a replicase system can come from V (contamination), so a D1 match is not proof of I.
- **Degeneracy.** Different solutions to one function are common (Section 3, cause III). Two different solutions to one function are not evidence of an independent start.

## 8. How to use

In a claim, add a `senses:` field or a line such as:

`Senses: origin:lineage; heredity:composition`

Name the cause (I to VI or unresolved) and the dimensions, and for a candidate give the twin vector. A warning tool may check that the line is present and that the senses are in this list. It warns; it does not block. Existing statements are never reworded. They gain an annotation.

## 9. References

Reading levels are those of the project's facts file. No full text was read except where stated.

| Key | Reference | DOI | Reading level |
| --- | --- | --- | --- |
| becraft2021 | Becraft et al. 2021, ISME J 15:2830 | 10.1038/s41396-021-00965-3 | full text |
| karnachuk2019 | Karnachuk et al. 2019, clock estimate for *Desulforudis* (cited only as reported in becraft2021) | not in facts | not read |
| segawa2018 | Segawa et al. 2018, Nat Commun | 10.1038/s41467-018-05521-w | full text |
| koonin1996 | Koonin, Mushegian, Bork 1996, Trends Genet 12:334 | 10.1016/0168-9525(96)20010-1 | metadata only |
| leipe1999 | Leipe, Aravind, Koonin 1999, Nucleic Acids Res 27:3389 | 10.1093/nar/27.17.3389 | abstract |
| omelchenko2010 | Omelchenko et al. 2010, Biol Direct 5:31 | 10.1186/1745-6150-5-31 | abstract |
| shubin2009 | Shubin, Tabin, Carroll 2009, Nature 457:818 | 10.1038/nature07891 | abstract |
| edelmangally2001 | Edelman, Gally 2001, PNAS 98:13763 | 10.1073/pnas.231499798 | abstract (definition only) |
| felsenstein1978 | Felsenstein 1978, Syst Zool 27:401 | 10.1093/sysbio/27.4.401 | metadata only |
| signorlipps1982 | Signor, Lipps 1982, GSA Spec Pap 190:291 | 10.1130/spe190-p291 | metadata and secondary |
| strausssadler1989 | Strauss, Sadler 1989, Math Geol 21:411 | 10.1007/bf00897326 | metadata only |
| fara2001 | Fara 2001, Geol J 36:291, review of Lazarus taxa | 10.1002/gj.879 | metadata only |
| erwindroser1993 | Erwin, Droser 1993, PALAIOS 8:623 | 10.2307/3515039 | secondary |
| sugitani2007 | Sugitani et al. 2007, Precambrian Res 158:228 | 10.1016/j.precamres.2007.03.006 | metadata only |
| brasier2002 | Brasier et al. 2002, Nature 416:76 | 10.1038/416076a | abstract |
| garciaruiz2003 | García-Ruiz et al. 2003, "Self-assembled silica-carbonate structures and detection of ancient microfossils", Science 302:1194 | 10.1126/science.1090163 | abstract |
| cosmidis2016 | Cosmidis, Templeton 2016, Nat Commun 7:12812 | 10.1038/ncomms12812 | abstract |
| nims2021 | Nims, Cosmidis, Templeton 2021, Geology 49:629 | 10.1130/g48152.1 | abstract |
| mckay1996 | McKay et al. 1996, Science 273:924 | 10.1126/science.273.5277.924 | abstract |
| hill1983 | Hill, Blumenthal 1983, Nature 301:350 | 10.1038/301350a0 | abstract |
| biebricher1986 | Biebricher, Eigen, Luce 1986, Nature 321:89 | 10.1038/321089a0 | abstract |
| barriohernandez2023 | Barrio-Hernandez et al. 2023, Nature 622:637 | 10.1038/s41586-023-06510-w | abstract |

Allwood et al. 2018 (Nature 563:241, 10.1038/s41586-018-0610-4, abstract) has an erratum, Nature 565(7737):E1, 10.1038/s41586-018-0759-x. The 2021 reply has Zawaski as first author. It is not used as a source of a term above and is noted for the stromatolite case.
