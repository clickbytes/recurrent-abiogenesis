# Functional memory before template replication

**Branch research programme, iteration FM-001 — 2026-11-30. Unpublished; theoretical, not peer reviewed.**

This programme develops the original question of [Recurrent Abiogenesis on Earth](https://github.com/clickbytes/recurrent-abiogenesis/tree/master): is life still arising, and did it ever stop? It moves the search upstream, to processes that may precede hereditary propagation. It does not redefine ordinary chemistry as life or replace H0a, H0b, S1–S3, or the main manuscript's origination-rate question.

## Question

Can a non-hereditary chemical system acquire an internally renewed functional state that makes a subsequent transition to a genuinely new heritable system more likely, without assuming that transition in the model?

The working candidate is **functional memory**: a history-dependent organisation that renews its material and supports a specified function. This is a precursor criterion, not a sufficient definition of life. Template copying, reproduction of compartments, transmission of chemical composition, and persistence of a single organisation are distinct phenomena. No universal ladder or inevitable progress is assumed.

## Read and reproduce

| File | Purpose |
| --- | --- |
| [THEORY.md](THEORY.md) | Definitions, nested hypotheses, exact counterexample, stronger bridge criterion and prospective falsifiers. |
| [QUESTIONS.md](QUESTIONS.md) | Open questions, stopping rules, theory-first work order and inherited unresolved tasks. |
| [SOURCES.md](SOURCES.md) | Source ledger and inherited audits; distinguish prior report from new results. |
| [analysis/model.py](analysis/model.py) | Standard-library Python; exact equilibria, stability and numerical checks of an illustrative model. |
| [analysis/results.txt](analysis/results.txt) | Captured output of the model, with synthetic—not empirical—parameters. |

From the repository root:

```sh
python research/functional-memory/analysis/model.py
```

## Iteration log

- FM-001 (2026-11-30): opened this research track from master commit `bd855fe1d60835e2fca60d9b71c4f8a99d73204e`; distinguished precursor dynamics from origin of life; constructed and checked a bistable renewal counterexample. It narrows the inference rather than establishing a new origin. Direction: against the sufficiency of the proposed precursor criterion; neutral on whether contemporary abiogenesis occurs.
- No laboratory work, new natural observations, or empirical rate estimates are claimed. Laboratory tests are prospective and optional for this theory-first programme.

## Integration policy (branch-local decision FM-D001, 2026-11-30)

Preserve the accepted definitions and records on master. Do not count precursor observations as originations or merge them into the main evidence register without a separate author-reviewed decision. Record negative outcomes and reading levels. Preserve the earlier programme's unfinished comparisons; they remain open, not superseded. The branch can fail independently of the original thesis.

This branch keeps its provisional material under this directory rather than changing the generated manuscript, registered claims, or global question graph. Any future integration requires the repository's normal record, regrading and build checks. Do not treat this programme as evidence for S2/S3 until its empirical bridge to independently originating heredity is demonstrated.
