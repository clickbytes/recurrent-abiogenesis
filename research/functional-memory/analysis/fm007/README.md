# FM-007: original-data reanalysis and retrieval record

This directory records the numerical part of [FM-007](../../FM-007-PL.md). Run from the repository root with Python 3 and the standard library:

```sh
python research/functional-memory/analysis/fm007/reanalyse_chung2020.py
```

## Source and reproducibility

Input: [41560_2020_576_MOESM4_ESM.xlsx](41560_2020_576_MOESM4_ESM.xlsx), the unmodified publisher source for Fig. 2 of [Chung et al. 2020](https://doi.org/10.1038/s41560-020-0576-y). [Original download](https://static-content.springer.com/esm/art%3A10.1038%2Fs41560-020-0576-y/MediaObjects/41560_2020_576_MOESM4_ESM.xlsx), retrieved 2026-11-30, 13,107 bytes, SHA-256:

`f38cb53f53418fd2a1f49d69aef9b813ecce246018ac2952d35b60da8acfd767`

The script validates that checksum before calculating. It uses stored measurement values, inspects formula text and does not edit or recalculate the workbook. If the file is absent, it downloads and verifies the same source. Results are saved in [chung2020-reanalysis.json](chung2020-reanalysis.json). [Stored source cells](chung-fig2-cells.json) preserve the sheet extraction. [Execution output](verification.txt) records the coordinating rerun. No hypothesis tests, interpolation or kinetic fitting are performed.

## Exact input locations

Worksheet: `Sheet1`. Each isotope time has three stored measurements; the selected Fe–Ni activity rows have four. Columns named measurement1 etc. do not themselves establish specimen pairing between assays.

| Quantity | Rows | Measurement columns | Use |
| --- | --- | --- | --- |
| 56Fe | 47–53 | B–D | 0–60 min inventory on the source's percentage scale |
| 57Fe | 57–63 | B–D | Same time labels, other isotope |
| Reported sum | 67–73 | B–D | Verify arithmetic sum within each column |
| Activity without Fe | 4, 10 | B–E | Before/after 60 min, mA cm−2 |
| Activity with Fe | 19, 25 | B–E | Before/after 60 min, mA cm−2 |

Ratios of means: residual 56Fe **0.2689892855**; final 57Fe share of the reported sum **0.7239072569**; total inventory retention **0.9732751568**; activity retention with Fe **1.0274470062**, without Fe **0.1372795970**. These are descriptive group comparisons, not individual trajectories or exact fractions of complete carriers replaced.

## Uncertainty and normalization audit

The isotope axis is `Fe in electrode (%)`, not an absolute mass. Nominal isotope purities, measured starting values and normalization/background corrections cannot be reconstructed fully from the workbook. We therefore do not solve an isotope-mixing model or silently equate 57Fe share with the fresh-active-site fraction.

The Methods refer to standard error bars; source `std` formulas use `STDEV.P`. The isotope-sum dispersion adds the two separate SDs. At 60 min the stored sum dispersion is **11.9203984**; the population SD of the three stored columnwise totals is **2.9599249**. This diagnoses the actual arithmetic. It is not a replacement uncertainty estimate: replicate identity, covariance and the intended error model require clarification. Both values are preserved.

The [published correction](https://doi.org/10.1038/s41560-020-0638-1) affects Figs. 1 and 4 and their source data. It does not identify Fig. 2 as corrected and should not be confused with our formula audit.

## Conditional illustration

The script additionally evaluates activity retention divided by residual tracer retention. The approximate **3.82** result is only the ratio of average activity per unit residual old pool that an explicitly assumed old-only explanation would require. The JSON lists the assumptions and marks it as **not an empirical active-site estimate**. Selective survival can generate such a ratio without each old site improving. See [the methodological report](../../reports/fm007-linked-renewal.md) for the residual-material null and the source's separate coverage/activity evidence.

## What is and is not archived

The unmodified small numerical workbook, cell extraction, code, output, source URLs/checksums and search records are committed. Full third-party articles, images, large supplements and transient download caches are linked rather than republished. [search-and-provenance.json](search-and-provenance.json) retains all substantive query logs and metadata, including failed/interrupted retrievals. It does not imply that every listed source was read at full-text level. No unmeasured value was filled in as zero.
