# FreshRetailNet-50K: axon

[FreshRetailNet-50K](https://huggingface.co/datasets/Dingdong-Inc/FreshRetailNet-50K) is a public dataset from Dingdong: 50,000 store-product series of hourly fresh-retail sales, with stock-out flags. Its paper ([arXiv 2505.16319v6](https://arxiv.org/abs/2505.16319)) sets two tasks: recover the demand that stock-outs hide, then forecast the next seven days. The data is licensed CC BY 4.0, with credit to Dingdong.

We evaluated axon using [the benchmark's own code](https://github.com/Dingdong-Inc/frn-50k-baseline) and official protocol, and published the files that let anyone independently recompute the scores. This page is the summary. [Full results and protocol](FULL-RESULTS.md) holds every row, the baselines, the protocol, the commitments and the files that let anyone recompute the scores.

## What the results demonstrate

**1. Demand recovery that generalises.**

axon recovers demand obscured by stock-outs with **21.72% WAPE**, compared with **27.62%** for the best method reported in the paper. The advantage also transfers to unseen stores and cities, where axon achieves WAPE reductions of **6.5 and 5.7 percentage points**, respectively, against that method fitted on those locations.

**2. Recovered demand improves forecasters that cannot see stock-outs.**

Demand recovered by axon improves all three downstream forecasters that cannot directly observe stock-outs: DLinear by **0.6 points**, Chronos-2 by **2.0 points**, and TFT by **2.3 points**. Using axon's alternative recovery output as input, zero-shot Chronos-2 achieves **29.47% WAPE**, within half a percentage point of the paper's best fitted pipeline. This last figure is an observation: that output was not the input named in advance (Section 3 shows both).

**3. Competitive forecasting, fitted and zero-shot.**

A standard LightGBM, trained with zerOm AI's stock-out-aware features, is the most accurate forecast measured, at **27.58% WAPE**. axon's own forecast, at **28.47% WAPE** with the smallest bias of any row (**-0.6%**), also outperforms every pipeline reported in the paper, whose best result is **29.02% WAPE**. axon's zero-shot forecaster matches Chronos-2's performance at **one-eleventh of its model size**.

WAPE is the weighted absolute percentage error; lower is better. Bias is the signed error; nearer zero is better.

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/less-error-dark.svg"><img src="figures/less-error-light.svg" alt="Percent less error for each result: recovery 21% less on all stores and 23% less on unseen stores; TFT 7% less, Chronos-2 6% less and DLinear 2% less on recovered demand; LightGBM with zerOm AI features 5% less and the axon forecast 2% less than the best published pipeline; the axon zero-shot forecaster matches Chronos-2 at one-eleventh of the model size."></picture>

## 1. Recovering the demand that stock-outs hide

The paper's stage 1, its protocol, three seeds.

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/recovery-dark.svg"><img src="figures/recovery-light.svg" alt="Percent less recovery error: 21% less on all stores, 23% less on stores axon has never seen, 19% less in cities axon has never seen."></picture>

| | WAPE | Bias | Decoupling (0 is best) |
|---|---:|---:|---:|
| **axon demand recovery** | **21.72%** | **+0.5%** | -0.140 |
| axon demand recovery, alternative calibration | 22.72% | +4.3% | **-0.034** |
| The paper's best method ([TimesNet](https://arxiv.org/abs/2210.02186)), as published | 27.62% | +1.43% | +0.07 |

- axon recovers hidden demand 5.9 points more accurately than the best method the paper published, which is 21% less error, with a third of its bias.
- Both calibrations are more accurate than the paper's best method, by 5.9 and 4.9 points, and they serve complementary goals: the primary calibration leads on accuracy and bias (21.72%, +0.5%), while the alternative leads on demand-supply decoupling (-0.034 against -0.140, where 0 is ideal).
- What recovery is checked on: in-stock hours hidden on purpose by the paper's generator. It is never checked on real stock-outs, where the truth is not seen.

## 2. Stores the model was never fitted on

On the paper's own hidden hours, three seeds. The [fingerprint](../../commitments) of this evaluation's plan was public before it was run.

| Recovery WAPE | A held-out 20% of stores | 3 held-out cities |
|---|---:|---:|
| The paper's best method (TimesNet), fitted on these stores | 28.26% | 29.49% |
| **axon, never fitted on these stores** | **21.72%** | **23.77%** |

- On stores it has never been fitted on, axon is 6.5 points more accurate than the paper's best method fitted on those very stores, and 5.7 points for whole new cities, on every seed.
- "Never fitted" means fitted on other stores of this dataset. It is not zero-shot: the unseen stores still supply their own recent sales as input.
- The TimesNet scores in this section can be recomputed from the released files, with the lists of held-out stores and cities in [`splits/`](splits). The axon scores cannot: the never-fitted models' outputs were not saved.

On our own hidden hours, three seeds, also fingerprinted first:

| Recovery WAPE | A held-out 20% of stores | 3 held-out cities |
|---|---:|---:|
| No learned model | 28.94% | 30.42% |
| axon, fitted on every store | 21.51% | 23.22% |
| **axon, never fitted on these stores** | **21.60%** | **23.48%** |

Applied to stores it has never been fitted on, axon keeps 98.7% of its gain over no learned model, and 96.4% for whole new cities.

## 3. Recovered demand as an input to other forecasters

Does recovered demand help a forecaster that cannot see stock-outs? Official week, WAPE. The [fingerprint](../../commitments) of this evaluation's plan, naming the input in advance, was public before it was run.

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/forecasters-dark.svg"><img src="figures/forecasters-light.svg" alt="Percent less forecast error on axon-recovered demand: TFT 7% less, Chronos-2 6% less, DLinear 2% less."></picture>

| Forecaster | On raw sales | On demand recovered by axon (the input named in advance) | Gain |
|---|---:|---:|---:|
| The paper's [TFT](https://arxiv.org/abs/1912.09363), three training seeds | 31.84% | 29.55% | 2.3 points |
| [Chronos-2](https://arxiv.org/abs/2510.15821), zero-shot, one run | 31.95% | 29.95% | 2.0 points |
| The paper's [DLinear](https://arxiv.org/abs/2205.13504), three seeds | 31.54% | 30.93% | 0.6 points |
| For contrast: a LightGBM baseline that already reads stock-out hours | 27.58% | 27.65% | – (already uses stock-out hours) |

- Demand recovered by axon improved all three forecasters that cannot see stock-outs, cutting their error by 2% to 7%. A baseline that already reads stock-out hours gained nothing further.
- Compared against TimesNet's recovered demand as the input, axon's named input matches it on Chronos-2 (29.95% each), overlaps within seed variance on TFT (28.88 to 30.36% against 28.80 to 29.46%, with both giving a lift of 2.3 to 2.7 points over raw sales), and trails slightly on DLinear (30.93% against 30.57%).
- **An observation, not a verdict fixed in advance.** With axon's other recovery output as the input, DLinear reads 30.09% and Chronos-2 29.47%, both better than with TimesNet's (30.57% and 29.95%). For TFT that input has one fit, at 30.99%.

## 4. The seven-day forecast

The paper's stage 2, its protocol.

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/forecasting-dark.svg"><img src="figures/forecasting-light.svg" alt="Percent less forecast error than the best published pipeline: LightGBM with zerOm AI features 5% less, the axon forecast 2% less; the axon zero-shot forecaster matches Chronos-2 at one-eleventh of the model size."></picture>

| | WAPE | Bias | Fits |
|---|---:|---:|---|
| [LightGBM](https://github.com/microsoft/LightGBM) baseline, trained with zerOm AI's stock-out-aware features, on raw sales | 27.58% | -6.6% | 3 seeds |
| the same, scaled by one constant chosen on earlier weeks to remove its bias | 27.86% | +2.7% | 3 seeds |
| **axon forecast** | **28.47%** | **-0.6%** | 3 seeds |
| The paper's best pipeline (TimesNet, then TFT), as published | 29.02% | | |
| The paper's best on raw sales, as published | 31.56% | | |

- Both of our forecasts are more accurate than every pipeline the paper published: the LightGBM baseline by 1.44 points, and axon's forecast by 0.55 points.
- axon's forecast is ahead of the paper overall and in both of its sales groups (36.53% against 37.04% for low sales; 22.66% against 23.03% for high sales). Its worst seed is 0.12 points under the paper's 29.02%.
- The most accurate forecast we measured is a standard LightGBM, trained with stock-out-aware features that we built: each series' recent stock-out hours and its average on in-stock days. Its settings were fixed and untuned. It is 1.44 points ahead of the paper's best pipeline.
- That baseline already reads stock-out hours directly, and recovered demand gives it no additional lift (27.70% and 27.65% on the two recovered inputs against 27.58% on raw sales, three seeds each).
- axon's forecast has the lowest bias of any row (-0.6%). As trained, the LightGBM baseline under-forecasts by 6.6%; scaled by one constant chosen on earlier weeks, it reads 27.86% at +2.7%.

## 5. Zero-shot: a forecaster that never saw this dataset

One run each.

| | WAPE |
|---|---:|
| axon zero-shot forecaster | 31.80% |
| [Chronos-2](https://huggingface.co/amazon/chronos-2), zero-shot | 31.95% |
| Chronos-2, zero-shot, given stock-out hours | 31.78% |

- Trained solely on synthetic data, axon's zero-shot forecaster matches Chronos-2's accuracy on this benchmark (31.80% against 31.95%) at roughly one-eleventh of the model size (10.8 million parameters against 119.5 million).

## Reproducibility & verification

Everything needed is in this folder and its release:

| | |
|---|---|
| [Full results and protocol](FULL-RESULTS.md) | Every row, the paper's baselines as published and as we reran them, the protocol, what is not verified |
| [`score.py`](score.py) | Recomputes the scores from the released files with the benchmark's own metric code. It contains no axon code. |
| [`SCORE-OUTPUT.txt`](SCORE-OUTPUT.txt) | Its output from a fresh clone of the benchmark's code and a fresh download of the dataset: 239 scores, largest difference from the published ones 0.000005 |
| [`MANIFEST.md`](MANIFEST.md) | Every released file, its fingerprint, and the number it supports |
| [The data record](https://doi.org/10.5281/zenodo.25524290) | Every released file, 1.9 GB, archived at Zenodo. This folder holds the files that fit a repository, which are enough to recompute every score. |

## Evaluation scope

- **Demand recovery:** We tested recovery by deliberately hiding sales from in-stock hours, following [the benchmark's methodology](https://github.com/Dingdong-Inc/frn-50k-baseline) ([section 1](#1-recovering-the-demand-that-stock-outs-hide)).
- **Forecasting integration:** We tested axon's recovered demand with three research forecasting methods: the paper's [TFT](https://arxiv.org/abs/1912.09363) and [DLinear](https://arxiv.org/abs/2205.13504), and [Chronos-2](https://arxiv.org/abs/2510.15821) used zero-shot ([section 3](#3-recovered-demand-as-an-input-to-other-forecasters)). Its impact on live planning, replenishment and ordering systems is yet to be evaluated.
- **Dataset coverage:** The evaluation uses one public dataset, [FreshRetailNet-50K](https://huggingface.co/datasets/Dingdong-Inc/FreshRetailNet-50K), from a single fresh-food retailer, [Dingdong](https://arxiv.org/abs/2505.16319), covering approximately three months.
- **Independent reproduction:** The [benchmark data](https://huggingface.co/datasets/Dingdong-Inc/FreshRetailNet-50K) and [evaluation files](https://doi.org/10.5281/zenodo.25524290) are publicly available for verification, with [the script](score.py) that recomputes the scores. No outside party has reproduced the scores yet.

## Citing

Each release of this repository is archived at Zenodo. The link for all versions is [10.5281/zenodo.25468469](https://doi.org/10.5281/zenodo.25468469); it always opens the latest release.

| What | DOI |
|---|---|
| The data record: every released file | [10.5281/zenodo.25524290](https://doi.org/10.5281/zenodo.25524290) |
| Release v1.2.0 of this repository, which first records this result | [10.5281/zenodo.25546369](https://doi.org/10.5281/zenodo.25546369) |

The dataset: Y. Wang, J. Gu, L. Long, X. Li, L. Shen, Z. Fu, X. Zhou, X. Jiang. *FreshRetailNet-50K: A Stockout-Annotated Censored Demand Dataset for Latent Demand Recovery and Forecasting in Fresh Retail.* arXiv:2505.16319v6, 2026. Data licensed CC BY 4.0, credit to Dingdong.
