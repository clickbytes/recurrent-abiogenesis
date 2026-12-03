## 23. The author's own analyses, and what they cost the paper


Two analyses of public records were carried out between versions 2.1 and 2.2. Both are reported here in full, including the respect in which each runs against the paper.

**The state of the evidence behind them, stated before the results and not after.** The original analysis packages — code, input files, checksums, alignment coordinates — were lost. One had been shared separately in an earlier iteration, and the dossier reporting its results states that its contents were not reproduced or re-verified at the time of compilation; the other existed only as a link to a conversation library.

The first of the two analyses has since been **rebuilt from its specification and reproduced exactly**, and the code and inputs are deposited with this document set. The second has not. So the two now stand on different footings, and Section 23.4 states which is which rather than leaving a reader to assume they are alike.

### 23.1 The 2009 satellite RNA, compared at last

Step 2 of the programme has named this comparison as runnable without a laboratory since version 2.1, and the changelog recorded it as not done. It has now been done, on the deposited records, and the result closes the case further than version 2.1 left it.

The satellite deposited as DQ975201.1 is 336 nucleotides, of which the first ten and last eight derive from primers on the depositors' own statement, leaving an internal region of 318 nucleotides. Against four comparison records the identity is: 96.43 percent over the full record and 96.23 percent internally for the nearest, M30588.1, the satellite designated WL; 96.13 and 95.91 percent for D10037.1; 95.58 and 95.33 percent for Z75876.1; and 82.97 and 82.10 percent for D10038.1. Against WL the difference is 11 substitutions and one single-nucleotide indel, whose position within a run of four thymines is ambiguous across positions 224 to 227.

Three findings follow, and the second is a correction to this paper.

1. **The similarity is not an artefact of the reconstructed ends.** Removing the primer-derived termini leaves 306 identical positions in 318, so the resemblance holds through the body of the molecule.
2. **The count of substitutions in this paper was wrong.** Versions 2.1 and earlier said ten, following the text of the source. The deposited sequences give eleven, as does the source's own figure. The error was inherited from the abstract and then from the text, and it survived two verification passes.
3. **A record identifier was confused in the source.** The row labelled Y in the source's figure corresponds to D10037.1, whose metadata give the isolate as T73, while a separate record D10038.1 carries the name Y and a different sequence. Isolate names are not sufficient to reproduce a comparison of this kind, and accession numbers should be used throughout.

**What this does to the register.** Supplement D.5 records this case as unresolved and leaning towards descent. On the criterion this paper itself set in Section 18.1, a close match to an existing satellite along its whole length closes the case as descent, and 96 percent across the internal region meets it. The case is therefore moved from unresolved to closed as descent, and the base rate becomes ~~**zero of seven closed cases, none resolving in favour of independent origin.**~~ ~~**zero of six closed cases from version 5.60, one case having been reopened, none resolving in favour of independent origin.**~~ **zero of five closed cases from version 5.203, two cases being open, none resolving in favour of independent origin** (it stood at zero of six from version 5.60; the human origin of HDV was reopened in version 5.203, and this sentence followed in version 5.204)**.** The comparison does not identify a direct ancestor and does not establish contamination, so the appearance itself remains unexplained; what it removes is this paper's entitlement to cite the case as a candidate. No probability of contamination is computed, because the inputs for one do not exist.

**Added in version 5.102: the other two comparisons that the step names.** The helper virus and the host genome were compared on 1 December 2026, at thresholds written into question Q-046 before either was run: a local alignment of at least 40 columns at 85 percent identity. Against the three genomic RNAs of the helper, strain Fny, 8,623 nucleotides, there is no candidate; the best alignments cover 13 to 31 columns, which is what two unrelated sequences of this length give (`analysis/helper_comparison.py`, version 5.44). Against four assemblies of tobacco, of 3.6 to 4.2 gigabases each, there is no candidate either, among 378 to 399 chance hits of a 16-nucleotide word in each (`analysis/host_screen.py`, version 5.52). Both were predicted.

What the two negatives say is narrow. None of the four assemblies is of the cultivar of the experiment, so this is an absence in other cultivars of the species and not in the host. A precursor that had diverged by more than about 15 percent over 40 nucleotides is not seen at this threshold. And the satellite has a precursor that replicated, the family of satellites to which it is 96 percent identical, so by the hit of step 2 as decision D-0037 restates it the case is not one. Nothing here changes the closure above: the case is closed as descent, and the appearance itself remains unexplained.

### 23.2 Retrozyme RNAs against the complete host genome

The changelogs of versions 1.9, 2.0 and 2.1 each recorded, as not done, a re-analysis of retrozyme RNA fragments against the now-complete genome of the host plant. It has now been done for 212 fragments, and the outcome is the same in direction and larger in size.

| Stage | Fragments |
| --- | --- |
| Exact full-length match in the newer genome | 139 |
| Further matches allowing one substitution | 53 |
| Further matches allowing two | 6 |
| Further matches allowing three | 2 |
| Further matches once single-nucleotide insertions and deletions are allowed | 2 |
| No full match within three operations | 10 |
| Total | 212 |

So 202 of 212, about 95.3 percent, have a very close counterpart in host DNA. Whole fragments were used throughout, with no trimming of inconvenient ends. **This count is not reproducible and not withdrawn**, for the reason set out in Section 23.4: the fragments were assembled contigs, and the assembly was not kept. The matching rules are implemented in `analysis/retrozyme_matching.py` so that a fresh measurement from the same reads applies them unchanged. In 52 of the 61 newly matched fragments, every substitution fell within the first or last five nucleotides of the fragment, which is an observation made after seeing the results and a reason to examine read quality and assembly rather than a demonstration that the differences are errors. Two fragments previously flagged as well supported resolved to one and two differences respectively, both at their first positions; one, of 265 nucleotides, remains unmatched at this threshold.

**What this does to the register.** Record R2 was downgraded to level 2-3 in version 2.0 because the retrozyme locus carries a promoter, so the RNA pool has two possible sources. This result tightens that: the RNA pool is, to 95 percent, sequence already present in the host genome. It does not establish which source produced any particular molecule, and the reference genome comes from a different laboratory line than the material the RNA was taken from, so residual differences remain uninterpreted. The ten unmatched fragments are not ten candidates; they are fragments without a match at the threshold tested.

### 23.3 What both analyses have in common

Each took the paper's own best natural material and moved it towards descent. Neither produced a candidate. Both were cheap, both had been listed as outstanding for three versions, and both were done only after an external review asked why the paper's cheapest tests were the ones it had not run.

That pattern belongs in the paper rather than in a footnote. A hypothesis of this kind accumulates material faster than it tests it, because detection is cheap and adjudication is not, exactly as Supplement E.1 predicts. The discipline that follows is a rule for later versions: **no new record enters the register while a comparison already named in the programme stands undone.**

### 23.4 One analysis reproduced, one still unaudited

| Analysis | Status | Where it stands |
| --- | --- | --- |
| The satellite comparison of 23.1 | **Reproduced from specification** | `analysis/satellite_comparison.py` applies the stated alignment rule to the five archived records. Every reported figure agrees with `analysis/results_satellite_comparison.txt` |
| The retrozyme comparison of 23.2 | **Not reproducible as a number** | The matching method is implemented and self-tested in `analysis/`, so the logic is auditable. The 212 fragments, however, were contigs assembled from reads in an iteration whose assembly was not kept, and assembly is not deterministic across software or parameters: a re-assembly returns a different set of contigs, so the denominator is gone with it |

**What the reproduction settles.** The specification was sufficient: global alignment minimising substitutions and single-nucleotide indels at unit cost, ties broken diagonal first, then gap in the reference, then gap in Ky. Identities of 96.43 and 96.23 percent against the satellite WL, 96.13 and 95.91 against D10037.1, 82.97 and 82.10 against D10038.1, 95.58 and 95.33 against Z75876.1 — all four pairs match the reported values to the second decimal place. The difference against the nearest record is 11 substitutions and one indel, which confirms the correction this paper made against its source: the source's text says ten, its own figure and the deposited sequences say eleven.

Two details test the specification rather than the result, and both behaved. The substitutions fall at Ky positions 33, 34, 89, 160, 192, 209, 285, 290, 292, 317 and 328, and positions 33 and 34 were named in the earlier figure. The indel resolves to position 224; within the run of four thymines from 224 to 227 its position is arbitrary, as the earlier description said, and the fixed tie-break order places it at the leftmost column deterministically.

**What it does not settle.** Nothing about the hypothesis. The reproduction confirms an arithmetic result whose direction is unfavourable: Ky is a close variant of a known satellite family, which is why Supplement D.5 records the case as closed by descent. A reproduction that confirmed a convenient number would be worth less than this one.

**Three commitments carried forward.**

1. **Reproduction, not recovery.** Even a recovered archive would carry the dossier's statement that its contents were never re-verified. Rebuilding from public records settles a figure outright; it worked here and it is the remaining route for 23.2.
2. **The retrozyme figure is relabelled rather than kept waiting.** A correction belongs here, because an earlier pass of this section said the comparison could be rebuilt in principle. It cannot, in the sense that matters: the fragments were contigs, assembly is not reproducible across tools and settings, and so the specific set of 212 and the proportion resting on it are not recoverable by anyone, including the authors. What can be done is a fresh measurement from the same public reads, which would address the same question and produce its own denominator. The reading that 95 percent of these fragments have near-identical counterparts in host DNA is therefore supported by one unaudited measurement and is re-derivable but not reproducible. Section 23.2 is marked accordingly, and the implementation in `analysis/` is there so that the next measurement uses the same rules as the first.
3. **The standard applies in the first person.** Section 22.3 asks others for a measured detection floor and Supplement E.2 for dated database versions. An analysis of our own that cannot be re-run is the same failure, and one of the two still is.
