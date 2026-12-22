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

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/leaderboard-top10-dark.svg"><img src="figures/leaderboard-top10-light.svg" alt="The top ten of the Retail leaderboard on 21 December 2026 by win rate and skill score. axon-retail-pro is first on both, at 96.3% and 49.64%. The table below gives every value."></picture>

All model types and non-commercial models switched on. Ordered by win rate, as the leaderboard orders it.

| # | Model | Win rate (%) | Skill score (%) | Type |
|---:|---|---:|---:|---|
| 1 | **axon-retail-pro** | 96.3 | 49.64 | Closed API, zero-shot |
| 2 | Chronos-3 (Base) | 95.9 | 49.49 | Pretrained, zero-shot |
| 3 | Chronos-3 (Large) | 94.3 | 49.11 | Pretrained, zero-shot |
| 4 | ChakraTS | 84.6 | 45.83 | Closed API, zero-shot |
| 5 | D-wabi | 84.0 | 46.93 | System |
| 6 | TSFM-1-224M | 82.8 | 47.64 | Pretrained, zero-shot |
| 7 | TimeH2O-v1 | 81.1 | 46.76 | Pretrained, zero-shot |
| 8 | Zitra-Titan-3.5 | 80.1 | 46.25 | System, zero-shot |
| 9 | pdm-nano#PDM-Nano | 79.7 | 46.75 | Closed API, zero-shot |
| 10 | ci-proto | 79.2 | 46.57 | Pretrained, zero-shot |

This is a record of one day. The position changes as models are added; the live leaderboard is the reference.

## How to see it on the leaderboard

1. Open the [leaderboard](https://huggingface.co/spaces/autogluon/fev-bench).
2. Under "Model types", switch on "Closed API".
3. Set "Subset" to "By domain" and "Domain" to "Retail".

## How it was evaluated

We ran the benchmark's own evaluation script against the system and submitted the results file. The benchmark's maintainers reviewed the submission, asked questions in the open, and merged it. Their leaderboard computes the rankings from that file. Their record:

- Pull request and review: https://github.com/autogluon/fev/pull/257
- Merged as commit `c5d9e415c0d2c3dc0d5caad08208c476489bf6c6`
- The client they can run against our API: [`models/axon_api`](https://github.com/autogluon/fev/tree/main/models/axon_api)

## Protocol

- **Zero-shot.** Nothing is trained, fitted or selected on any benchmark task.
- **What it is built on.** Built by layering axon's proprietary components on top of a frozen, third-party open-weights time-series foundation model (see the benchmark's pull request above for the full submission disclosures).
- **How the system was chosen.** On development windows only: windows taken from each series' history, ending before the benchmark's evaluation windows begin. The system was fixed there and then run on the benchmark.
- **No setting was chosen or changed by a benchmark score.**
- **One run.** The submitted file is a single run of the frozen system over all 100 tasks. No column was added, removed or edited.
- **Training data.** Per the foundation model authors' documentation, no fev-bench dataset was included in its pretraining corpus.

## Scope

The system supports daily, weekly and monthly univariate series. It routes strictly by a window's frequency and target count, never by task or dataset name, and falls back to Seasonal Naive for unsupported shapes.

## Labels on the leaderboard

| Label | Meaning here |
|---|---|
| Closed API | Served through an API. Weights are not distributed. |
| Zero-shot | Nothing fitted per task. |
| Non-commercial | Available for evaluation on request; other use by agreement. |

## All entries, including those the leaderboard does not display

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/all-entries-dark.svg"><img src="figures/all-entries-light.svg" alt="The five highest-ranked of all 72 entries by win rate, with skill score. axon-retail-pro is first and axon-retail-lite second by win rate. The table below gives every value."></picture>

Retail tasks, as of 21 December 2026. The five highest-ranked by win rate, out of all 72 entries in [the benchmark's repository](https://github.com/autogluon/fev/tree/main/benchmarks/fev_bench/results). The official leaderboard displays 51 of them, and this view also counts the other 21.

| # | Model | Organization | Type | Displayed on the leaderboard | Win rate (%) | Skill score (%) |
|---:|---|---|---|---|---:|---:|
| 1 | **axon-retail-pro** | zerOm AI | Zero-shot | yes | 96.13 | 49.64 |
| 2 | **axon-retail-lite** | zerOm AI | Fitted per task | no | 95.70 | 49.36 |
| 3 | Chronos-3 (Base) | Amazon | Zero-shot | yes | 95.56 | 49.49 |
| 4 | Chronos-3 (Large) | Amazon | Zero-shot | yes | 93.24 | 49.11 |
| 5 | Chronos-3 (Small) | Amazon | Zero-shot | no | 91.41 | 48.62 |

### Understanding the two leaderboard views

**The official leaderboard** displays one entry per model family. Smaller variants and additional submissions from the same team remain in the benchmark repository but are not shown in the official view.

**Our view** includes every model entry in the repository, including axon-retail-lite and smaller variants of other models.

**This difference affects win rate, but not skill score.** Skill score is measured against a fixed baseline and therefore remains unchanged. Win rate is calculated relative to all other models, so including additional entries changes it slightly. As a result, axon-retail-pro has a win rate of 96.3% on the official leaderboard and 96.13% in our repository-wide view.

**No evaluations are rerun.** We apply the benchmark's own ranking function to the published results files in its repository. The entire process can be independently reproduced:

```
git clone https://github.com/autogluon/fev
pip install fev pyyaml pandas
python all_entries.py path/to/fev            # every entry: the table above
python all_entries.py path/to/fev --shown    # only displayed entries: the official leaderboard's Retail view
```

[`all_entries.py`](all_entries.py) is in this folder. Which entries are displayed is set in the benchmark's [`models.yaml`](https://github.com/autogluon/fev/blob/main/benchmarks/fev_bench/models.yaml). The ranking function is [`fev.leaderboard`](https://github.com/autogluon/fev/blob/main/src/fev/analysis.py).

## The second entry

`axon-retail-lite` is a lighter variant, fitted per window and so not zero-shot. It reaches a 49.36% skill score and a 95.70% win rate on the Retail domain: second by win rate, and third by skill score, across all 72 entries in the benchmark's repository, as of 21 December 2026. Because the public leaderboard displays one entry per model family, it sits in the benchmark's repository rather than in the main table.

## Files

| File | What it is |
|---|---|
| `axon-retail-pro.csv` | The results file as merged into the benchmark's repository, unchanged |
| `axon-retail-lite.csv` | The same for the second entry |
| `report/axon-retail-pro-fev-bench-2026-12-21.pdf` | A two-page report, revision 2 (release v1.1.0). The first version is in release v1.0.0 |
| `all_entries.py` | Reproduces the all-entries view, and the leaderboard's own view, from the benchmark's published files |

To verify the scores, load these files with the benchmark's library and call `fev.leaderboard` with Seasonal Naive as the baseline.

## Citing

This result, as recorded on 21 December 2026, is archived at Zenodo. The link for all versions is [10.5281/zenodo.25468469](https://doi.org/10.5281/zenodo.25468469); it always opens the latest release.

| Release | What it holds | DOI |
|---|---|---|
| v1.0.0 | The result page, results files and report as first published | [10.5281/zenodo.25468470](https://doi.org/10.5281/zenodo.25468470) |
| v1.1.0 | Adds the all-entries view and its script; the report revised | [10.5281/zenodo.25485672](https://doi.org/10.5281/zenodo.25485672) |

## Commitment

These results were scored before this repository existed. The plan for each was written and committed in our private repository before its run. The full plans describe the method, so they are not published. Their fingerprints are below; the plans can be shown under a confidentiality agreement and checked against them.

```
sha256  b077ead13b65d16b4c5f3b8e75f66706ed592b4b912ecb18be2ad671701ac6d3  axon-retail-pro, plan
sha256  713c51d284a257b7202646124143166fcba1b3e42da7de23daeff1a8eb16513e  axon-retail-lite, plan
```

Because this repository was created after those runs, these fingerprints serve as an integrity check: they confirm that the original internal plans have not changed since the fingerprints were published.
