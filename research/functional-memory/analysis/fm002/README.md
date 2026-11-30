# FM-002 reproducible calculations

Date: 2026-11-30. All essential calculations use the Python standard library.

From the repository root:

```sh
python research/functional-memory/analysis/fm002/run_all.py
python build.py --check
```

The first command reads the included source data, reproduces the four independent analyses, and compares them with captured JSON results. It does not overwrite evidence. The full stochastic reproduction may take a few seconds. It does not execute third-party MATLAB or Rust programs.

| Module | What was actually calculated | Inputs and limits |
| --- | --- | --- |
| `liu_reanalysis.py` | Independent eight-reaction stochastic simulation; initiation times; exact branching survival and finite-population thresholds; loss and composition checks | Published artificial-chemistry parameters. Numerical model is independent of upstream MATLAB and explicitly corrects finite-particle counting, guard, rate-refresh and clamping issues. |
| `sdas/audit_sdas.py` | Reaction hypergraph closures; 40 supplied flux witnesses; atom-balance subset; omitted-reaction, energy and water sensitivities; exact Jacobian-block certificates | Five source XLSX files, extracted cell tables and the factual reaction table from S027. Original LP/MILP optimization not rerun. |
| `empirical_reanalysis.py` | Recomputed final Figure 4e/5e peak-area ratios, descriptive statistics, conditional exact permutation references; source-model boundary audit | Two final publisher workbooks and the CC BY 4.0 archived MATLAB source, which is inspected rather than executed. No raw chromatogram processing. |
| `microkinetics/audit.py` | Parsed 28-reaction model, carbon conservation, initial conditions and first-passage reduction; thermodynamically consistent transition-state sensitivity | Pinned factual reaction input. No quantum chemistry, molecular dynamics or full Euler simulation. Computed barriers are not measured kinetic constants. |

`liu_results.json` also preserves the static audit performed on the exact original ZIP, whose SHA-256 is `85ff81669dabab9f91fb1601c6c9bf1f6724d1c73e3132a2fe95ffa9876c8f35`. The upstream source ZIP is not redistributed. To repeat that optional source audit, download the archive from [the pinned repository](https://github.com/yuernestliu/Self-replication-simulator/tree/0cbebf18e3d632a5d5349bf270b32e8f7abdec1a), extract it, and run:

```sh
python research/functional-memory/analysis/fm002/liu_reanalysis.py --source-dir PATH_TO_EXTRACTED_SOURCE --output PATH_TO_NEW_OUTPUT.json
```

The default numerical run is self-contained. No natural samples, rates of contemporary abiogenesis, or hereditary variants are inferred from toy-model survival probabilities.

## Source attribution and included data

- **Peng, Linderoth and Baum (2022)**, PLOS Computational Biology, [10.1371/journal.pcbi.1010498](https://doi.org/10.1371/journal.pcbi.1010498), CC BY. Five original data workbooks are unchanged; JSON files are lossless cell extractions made for this audit. `Abiotic_AdamFormose.txt` is the numerical reaction table extracted from S027; its column is explicitly named `Dummy_rate_const`. Original Python source archives are not bundled. `sdas/manifest.json` records all seven downloaded supplements; two code archives were inspected but are not included here.
- **Liu et al. (2025)**, Nature Catalysis, [10.1038/s41929-025-01409-3](https://doi.org/10.1038/s41929-025-01409-3). Two small unchanged publisher source-data workbooks provide the numerical evidence. All larger supplements in `empirical_sources/download_manifest.json` were downloaded during research, but only the two analysed workbooks are bundled. `FAMonomers5d.m` is the unchanged author-deposited model at [Zenodo 15104674](https://doi.org/10.5281/zenodo.15104674), under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/); it is included solely for the inspectable boundary audit. Attribution belongs to its original authors; our new scripts are independent.
- **Kan et al. (2026)**, JACS Au, [10.1021/jacsau.5c01359](https://doi.org/10.1021/jacsau.5c01359). `microkinetics/source/input` contains the unmodified numerical reaction/parameter input from commit `ef7a0950aadda73119715dacf45cad3d8aeada85` of [Microkinetics](https://github.com/MillenniumDream/Microkinetics). No Rust source or simulator binary is redistributed. Source and input hashes are in `microkinetics/results.json`.

The separate audit reports contain reading levels, unsuccessful retrievals and additional sources. Source-data availability is not a claim that every downloaded file was reanalysed.
