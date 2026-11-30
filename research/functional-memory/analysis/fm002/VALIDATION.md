# FM-002 validation record

Date: 2026-11-30. Python 3.12.14, standard library. Executed from the repository root against the staged FM-002 files; both commands exited successfully.

```sh
python research/functional-memory/analysis/fm002/run_all.py
python build.py --check
```

## Scientific reproduction

```text
PASS: five original PLOS workbooks match recorded hashes and extracted cell tables.
PASS: SDAS closures, forty flux witnesses, sensitivity checks and dilute-growth certificates.
PASS: 32 SSA trajectories, 90,000 branching trials, thresholds, first-arrival and composition calculations.
NOTE: Liu static-source audit is preserved from the original run; upstream MATLAB was never executed.
PASS: final figure peak-area ratios and conditional permutation references; normalized-model boundary.
PASS: 28-reaction carbon balance, pinned input and conditional first-C2-passage reduction.
All four analysis modules reproduced. No laboratory data were generated and no natural origination rate was estimated.
```

All numerical outputs were compared against the captured JSON, with exact matching of categorical structure and tight floating-point tolerance. This establishes reproducibility of these calculations, not empirical calibration of their assumptions. The optional upstream Liu static audit is retained with its exact archive hash and is not rerun without that archive.

## Repository checks

The branch's existing compendium passed frontmatter, grade/count, quoted-prose, cross-reference, citation, decision, question, path and generated-build checks. The existing global records and generated manuscript were unchanged by FM-002. Relative Markdown links in the research documents were also checked.

## Focused independent review

- SDAS certificate and water sensitivity checked against the reaction tables. Offline workbook verification and extraction also passed with network access disabled in the extraction helper.
- Liu numerical source and captured results checked for consistency and for the explicit distinction from upstream MATLAB execution.
- Empirical ratios and archived-code boundary checked against source tables; final publication and preprint reading levels kept separate.
- Reduced formose first-passage probability and paired transition-state sensitivity independently checked. It measures success-weighted initiation attempts under fixed-food assumptions, not instantaneous initial product flux or net natural production.

Original MATLAB, Rust/Euler, molecular dynamics and quantum-chemical programs were not executed. No new laboratory measurements were made.
