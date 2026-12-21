# fev-bench: axon-retail-pro

[fev-bench](https://huggingface.co/spaces/autogluon/fev-bench) is a public forecasting benchmark of 100 tasks, maintained by the AutoGluon team. Its maintainers review each entry and publish the leaderboard. Twenty of its tasks are in the Retail domain.

`axon-retail-pro` is a forecasting system from zerOm AI for retail time series. It was added to the leaderboard on 14 December 2026.

## Result

**1st on the Retail domain of fev-bench, as of 21 December 2026**, by win rate and by skill score, with every model type shown.

| | |
|---|---:|
| Skill score (SQL), Retail domain, 20 tasks | 49.64% |
| Win rate, Retail domain | 96.3% |

Skill score is the improvement over Seasonal Naive on the Scaled Quantile Loss, as computed by `fev.leaderboard`. Win rate is the share of pairwise comparisons with other models that the entry wins; it moves whenever a model is added.

### The Retail leaderboard, top 10, as shown on 21 December 2026

All model types and non-commercial models switched on. Ordered by win rate, as the leaderboard orders it.

| # | Model | Win rate (%) | Skill score (%) | Type |
|---:|---|---:|---:|---|
| 1 | **axon-retail-pro** | 96.3 | 49.6 | Closed API, zero-shot |
| 2 | Chronos-3 (Base) | 95.9 | 49.5 | Pretrained, zero-shot |
| 3 | Chronos-3 (Large) | 94.3 | 49.1 | Pretrained, zero-shot |
| 4 | ChakraTS | 84.6 | 45.8 | Closed API, zero-shot |
| 5 | D-wabi | 84.0 | 46.9 | System |
| 6 | TSFM-1-224M | 82.8 | 47.6 | Pretrained, zero-shot |
| 7 | TimeH2O-v1 | 81.1 | 46.8 | Pretrained, zero-shot |
| 8 | Zitra-Titan-3.5 | 80.1 | 46.3 | System, zero-shot |
| 9 | pdm-nano#PDM-Nano | 79.7 | 46.8 | Closed API, zero-shot |
| 10 | ci-proto | 79.2 | 46.6 | Pretrained, zero-shot |

This is a record of one day. The position changes as models are added; the live leaderboard is the reference.

## How to see it on the leaderboard

1. Open the [leaderboard](https://huggingface.co/spaces/autogluon/fev-bench).
2. Under "Model types", switch on "Closed API".
3. Set "Subset" to "By domain" and "Domain" to "Retail".

## Who scored it

The benchmark's maintainers. We produced the results file with the benchmark's own evaluation script. The maintainers reviewed the submission, asked questions in the open, and merged it. Their record:

- Pull request and review: https://github.com/autogluon/fev/pull/257
- Merged as commit `c5d9e415c0d2c3dc0d5caad08208c476489bf6c6`
- The client they can run against our API: [`models/axon_api`](https://github.com/autogluon/fev/tree/main/models/axon_api)

## Protocol

- **Zero-shot.** Nothing is trained, fitted or selected on any benchmark task.
- **What it is built on.** A frozen open-weights time-series foundation model, with axon components on top. zerOm AI did not train the foundation model. The benchmark's record above gives the details the maintainers asked for.
- **How the system was chosen.** On development windows only: windows taken from each series' history, ending before the benchmark's evaluation windows begin. The system was fixed there and then run on the benchmark.
- **No setting was chosen or changed by a benchmark score.**
- **One run.** The submitted file is a single run of the frozen system over all 100 tasks. No column was added, removed or edited.
- **Training data.** The foundation model's authors state that no fev-bench dataset was in its training. We rely on that statement and have not verified it ourselves.

## Scope

The system supports daily, weekly and monthly series with one target. The rule looks at a window's frequency and number of targets, never at a task or dataset name. For any other window the system returns Seasonal Naive.

## Labels on the leaderboard

| Label | Meaning here |
|---|---|
| Closed API | Served through an API. Weights are not distributed. |
| Zero-shot | Nothing fitted per task. |
| Non-commercial | Available for evaluation on request; other use by agreement. |

## A second entry, not shown on the leaderboard

`axon-retail-lite` is a lighter system that is fitted to each window's own history before the forecast. It is not zero-shot. The benchmark shows one entry per family, so this one is in the benchmark's repository but hidden on the leaderboard.

Its skill score on the Retail domain is 49.36%. Counting every entry in the benchmark's repository, hidden ones included, that is third by skill score on Retail, above Chronos-3 (Large) at 49.11% (computed with `fev.leaderboard` from the repository's results on 21 December 2026).

## Files

| File | What it is |
|---|---|
| `axon-retail-pro.csv` | The results file as merged into the benchmark's repository, unchanged |
| `axon-retail-lite.csv` | The same for the second entry |
| `report/axon-retail-pro-fev-bench-2026-12-21.pdf` | This page as a two-page report |

To check the scores, load these files with the benchmark's library and call `fev.leaderboard` with Seasonal Naive as the baseline.

## Citing

This result, as recorded on 21 December 2026, is archived at Zenodo: [10.5281/zenodo.25468470](https://doi.org/10.5281/zenodo.25468470).

## Commitment

These results were scored before this repository existed. The plan for each was written and committed in our private repository before its run. The full plans describe the method, so they are not published. Their fingerprints are below; the plans can be shown under a confidentiality agreement and checked against them.

```
sha256  b077ead13b65d16b4c5f3b8e75f66706ed592b4b912ecb18be2ad671701ac6d3  axon-retail-pro, plan
sha256  713c51d284a257b7202646124143166fcba1b3e42da7de23daeff1a8eb16513e  axon-retail-lite, plan
```

These fingerprints were published after the results, so they are not a commitment made in advance. They show that the plans have not changed since.
