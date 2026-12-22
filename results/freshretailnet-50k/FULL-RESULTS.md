# FreshRetailNet-50K: full results and protocol

The summary is on [this folder's front page](README.md). This page holds every row we report, the paper's baselines as published and as we reran them, the protocol, the commitments, and the files.

All scores use the paper's own metric code. WAPE is the weighted absolute percentage error; lower is better. Bias is the signed error; nearer zero is better. Decoupling is the paper's measure of how far recovered demand still follows supply; zero is best.

## 1. Every row

### Recovery, the paper's protocol

axon's rows are the mean of three model seeds.

| Row | WAPE | Bias | Decoupling |
|---|---:|---:|---:|
| **axon demand recovery** | **21.72%** | **+0.50%** | -0.140 |
| axon demand recovery, median estimate | 21.44% | -1.95% | -0.138 |
| axon demand recovery, alternative calibration | 22.72% | +4.25% | **-0.034** |
| TimesNet, the paper's best, as published | 27.62% | +1.43% | +0.07 |
| Raw sales, for reference | | | -0.57 |

- Both calibrations are more accurate than the paper's best method, by 5.9 and 4.9 points, and they serve complementary goals: the primary calibration leads on accuracy and bias, the alternative on demand-supply decoupling.
- 86.9% of scored days fall inside axon's stated 10% to 90% range, against a nominal 80%: slightly conservative. This was computed after the scores were read.

### Recovery on stores the model was never fitted on

On the paper's own hidden hours, three seeds:

| Row | A held-out 20% of stores | 3 held-out cities |
|---|---:|---:|
| TimesNet, fitted on these stores | 28.26% | 29.49% |
| **axon, never fitted on these stores** | **21.72%** | **23.77%** |

On our own hidden hours, three model seeds and three sets of hidden hours (9,844 series in the held-out stores; 867 in the held-out cities):

| Row | A held-out 20% of stores | 3 held-out cities |
|---|---:|---:|
| No learned model | 28.94% | 30.42% |
| axon, fitted on every store | 21.51% (bias +0.6%) | 23.22% (bias +0.3%) |
| **axon, never fitted on these stores** | **21.60%** (bias +0.6%) | **23.48%** (bias -0.2%) |

- Never fitted, axon keeps 98.7% of its gain over no learned model, and 96.4% for whole new cities.
- "Never fitted" is fitted on other stores of this dataset. It is not zero-shot. The held-out stores share the fitted stores' retailer, weeks and product range, and each supplies its own recorded sales as input.

### The seven-day forecast, the paper's protocol

WAPE over all series, then for the paper's low-sales and high-sales groups.

| Row | All | Low | High | Fits |
|---|---:|---:|---:|---|
| LightGBM baseline, trained with zerOm AI's stock-out-aware features, on raw sales | 27.58% | 34.91% | 22.31% | 3 seeds: 27.57, 27.59, 27.58 |
| the same, on demand recovered by axon (alternative calibration) | 27.65% | 34.74% | 22.54% | 3 seeds: 27.58, 27.71, 27.65 |
| the same, on demand recovered by axon | 27.70% | 34.78% | 22.60% | 3 seeds: 27.70, 27.69, 27.69 |
| the same on raw sales, scaled by one constant chosen on earlier weeks (bias +2.7%) | 27.86% | 35.16% | 22.62% | 3 seeds: 27.79, 27.96, 27.84 |
| **axon forecast** (bias -0.6%) | **28.47%** | **36.53%** | **22.66%** | 3 seeds: 28.90, 27.94, 28.58 |
| The paper's TFT on TimesNet-recovered demand, as published | 29.02% | 37.33% | 23.03% | |
| the same, our reruns | 29.11% | | | 3 training seeds: 28.80 to 29.46 |
| The paper's TFT on demand recovered by axon (alternative calibration) | 29.55% | | | 3 training seeds: 28.88 to 30.36 |
| The paper's best in each column, as published | 29.02% | 37.04% | 23.03% | |
| DLinear on raw sales, as published | 31.56% | 39.78% | 25.68% | |
| The paper's TFT on raw sales, as published | 31.75% | 37.04% | 27.95% | |
| **axon zero-shot forecaster** | **31.80%** | **38.79%** | **26.77%** | 1 run |
| Chronos-2, zero-shot | 31.95% | 39.06% | 26.85% | 1 run |
| Chronos-2, zero-shot, given stock-out hours | 31.78% | 38.89% | 26.68% | 1 run |
| SSA on raw sales, as published | 31.97% | 38.33% | 27.40% | |

- Both of our forecasts are more accurate than every pipeline the paper published: the LightGBM baseline by 1.44 points, and axon's forecast by 0.55 points.
- The LightGBM baseline is given each series' recent stock-out hours and its average on in-stock days. Its settings were fixed and untuned. Recovered demand gives it no additional lift.
- 84.4% of forecast days fall inside axon's stated 10% to 90% range, against a nominal 80%: slightly conservative. This was computed after the scores were read, from a refit.

### Recovered demand as an input to forecasters that cannot see stock-outs

Official week, WAPE over all series.

| Forecaster | Raw sales | axon, the input named in advance | axon's other recovery output | TimesNet's recovered demand |
|---|---:|---:|---:|---:|
| The paper's DLinear, 3 training seeds | 31.54% | 30.93% | 30.09% | 30.57% |
| Chronos-2, zero-shot, 1 run | 31.95% | 29.95% | 29.47% | 29.95% |
| The paper's TFT | 31.84% (1 fit) | 29.55% (3 seeds) | 30.99% (1 fit) | 29.11% (3 seeds) |
| For contrast: the LightGBM baseline, which already reads stock-out hours | 27.58% | 27.65% | 27.70% | not run |

- On the input named in advance, recovered demand improved all three forecasters that cannot see stock-outs: DLinear by 0.6 points, Chronos-2 by 2.0, TFT by 2.3.
- Compared against TimesNet's recovered demand, the named input matches it on Chronos-2 (29.95% each), overlaps within seed variance on TFT, and trails on DLinear by 0.37 points.
- The column "axon's other recovery output" is an observation. It was not the input named in advance.

### Sizes and times

Counts and timings, not scored results.

| | axon | Reference |
|---|---|---|
| Recovery model | 1.48 million parameters | TimesNet in the paper's code: 1.35 million |
| Zero-shot forecaster | 10.8 million parameters | Chronos-2: 119.5 million |
| Zero-shot run on the same laptop | 215 seconds | Chronos-2: 328 seconds |
| Recovery, fitting all 50,000 series | about 20 minutes on a laptop GPU | our TimesNet rerun: about 27 hours on the same laptop's CPU. These ran on different hardware (GPU and CPU) and are reported for context, not as a speed-up ratio |
| Recovery, reading all 50,000 series | about 17 seconds on a laptop GPU | |

## 2. The paper's baselines, as published and as we reran them

Every comparison on these pages uses the paper's published figure where one exists.

**Recovery**

| Method | WAPE, published | WAPE, our rerun | Bias, published | Bias, our rerun | Decoupling | |
|---|---:|---:|---:|---:|---:|---|
| TimesNet | 27.62% | 28.02% | +1.43% | +2.77% | +0.07 | |
| DLinear | 29.99% | 30.00% | -12.85% | -12.89% | -0.16 | |
| iTransformer | 33.30% | 34.27% | -20.95% | -20.29% | -0.22 | |
| ImputeFormer | 35.65% | 41.34% | -26.16% | -32.84% | -0.26 | our rerun did not reproduce the published figure |
| CSDI | 39.54% | | -23.48% | | -0.27 | not rerun by us |
| GPVAE | 56.08% | 55.22% | +12.02% | +10.24% | -0.15 | |
| SAITS | 61.54% | 57.86% | -59.74% | -54.01% | -0.50 | our rerun did not reproduce the published figure |

**Forecast**

| Method | WAPE, published | WAPE, our rerun |
|---|---:|---:|
| TFT on TimesNet-recovered demand | 29.02% | 29.11% (28.80 to 29.46 over three training seeds) |
| DLinear on raw sales | 31.56% | 31.54% |
| TFT on raw sales | 31.75% | 31.84% |
| SSA on raw sales | 31.97% | 31.97% |

## 3. Protocol

- **Code and version.** The paper's baseline code, [`Dingdong-Inc/frn-50k-baseline`](https://github.com/Dingdong-Inc/frn-50k-baseline) at commit `8af694a0`, and the paper at arXiv 2505.16319v6.
- **Fitted or not.** Every axon row is fitted on this dataset's `train` split, except the zero-shot forecaster, which was trained on synthetic data only, and the "never fitted" rows, which are fitted on other stores of this dataset.
- **Selection.** Every setting was chosen on development data inside `train`. The rows to report were frozen, then each was read once.
- **What recovery is checked on.** In-stock hours hidden on purpose by the paper's generator. It is never checked on real stock-outs, where the truth is not seen.
- **Known inputs.** Weather, discount and holiday flags of the forecast days are taken as known, as the paper does.
- **Two things the paper leaves open.** It states no share of hours hidden for its recovery table, and no seeds for its forecast table. We hide 30% of hours, the share at which the paper's own DLinear and TimesNet reproduce.
- **Single runs.** Chronos-2 on every input, the zero-shot rows, TFT on raw sales, and TFT on axon's other recovery output are one run each. One TFT fit moved by 1.5 points with its training seed alone.
- **What is kept private.** How axon is built and trained.

## 4. Commitments

For the six evaluations below, a fingerprint of the plan and of the exact settings was published in [`commitments/`](../../commitments) before the evaluation was run. The plans themselves describe internal work and are not published. Each summary gives the question and the rule that was fixed in advance. A plan can be shown under a confidentiality agreement and checked against its fingerprint.

Five of the six were planned after earlier results on this benchmark were known, and are marked so. For each, the question, the inputs and the decision rule were fixed and fingerprinted before it was run.

| Record | Question | Rule fixed in advance | Outcome |
|---|---|---|---|
| `2026-12-20-frn50k-unseen-stores` | Does axon's recovery keep its accuracy on stores it was never fitted on? | "Holds" if, never fitted, it keeps at least half of its gain over no learned model in both splits | Holds: 98.7% and 96.4% |
| `2026-12-20-frn50k-pipeline-seeds` (planned after earlier results) | Is the gap between axon's and TimesNet's recovered demand as inputs to the paper's TFT an effect of the input, or of TFT's training seed? | The effect is "real" if the two three-seed ranges do not overlap, "not shown" if they do | Not shown: the ranges overlap |
| `2026-12-21-frn50k-unseen-stores-paper-hours` (planned after earlier results) | On the paper's own hidden hours, is axon, never fitted on a store, more accurate than TimesNet fitted on it? | "More accurate" if its WAPE is lower on every one of three model seeds | More accurate, in both splits |
| `2026-12-21-frn50k-lightgbm-feeds` (planned after earlier results) | Does demand recovered by axon make the LightGBM baseline more accurate than raw sales do? | "Helps" if lower than raw sales by more than the seed-to-seed range; "hurts" if higher by more; "level" otherwise | One input slightly hurts (+0.12 points); the other is level |
| `2026-12-22-frn50k-lightgbm-bias-corrected` (planned after earlier results) | With one constant chosen on earlier weeks to remove its bias, is the LightGBM baseline still more accurate than axon's forecast, with a bias inside 3%? | Yes if its WAPE is below 28.47% and its bias within 3% | Yes: 27.86% at +2.7% |
| `2026-12-22-frn50k-blind-forecaster-feeds` (planned after earlier results) | Does demand recovered by axon make forecasters that cannot see stock-outs more accurate? | Decided on the input named in the plan. "Helps" if lower than raw sales by more than the seed range (DLinear) or by at least 0.25 points (Chronos-2) | Helps all three, counting TFT |

**The date of each record.** Each record is captured by the Internet Archive; the captures are listed on the [commitments page](../../commitments). For the two records of 20 December, the capture was made before the evaluation ran. For the four records of 21 and 22 December, the capture was made on 22 December, after the evaluation ran; for those, the order of fingerprint and result rests on this repository's history.

**Two further records,** `2026-12-20-frn50k-little-data` and `2026-12-20-frn50k-fixed-representation`, cover internal evaluations of training choices and are not part of our public benchmark claims.

## 5. Files

| | What | Where |
|---|---|---|
| [`score.py`](score.py) | Recomputes the scores with the benchmark's own metric code, imported from a clone. No axon code. | this folder |
| [`expected.json`](expected.json), [`scores.json`](scores.json), [`SCORE-OUTPUT.txt`](SCORE-OUTPUT.txt) | The published scores by file, and the output of a run from a fresh clone and a fresh download: 239 scores, largest difference 0.000005 | this folder |
| [`MANIFEST.md`](MANIFEST.md) | Every released file: size, fingerprint, what produced it, the number it supports | this folder |
| [`LICENSE-NOTE.md`](LICENSE-NOTE.md) | Licence and credit for the derived files | this folder |
| `forecasts/` | 33 forecast files, one row per store-product and forecast day: axon's forecast and zero-shot forecaster, the LightGBM baseline on each input, Chronos-2 and DLinear on each input | this folder, and the data record |
| `tft-score-tables/` | The score tables the paper's TFT script writes. Its forecasts were not saved. | this folder, and the data record |
| `splits/` | The held-out stores and cities, as lists of the dataset's own ids | this folder, and the data record |
| `recovered-demand/` | axon's recovered daily demand, as fed to the forecasters, and TimesNet's from our rerun | the data record, [10.5281/zenodo.25524290](https://doi.org/10.5281/zenodo.25524290) |
| `recovery/` | The recovery files the scorer reads. The small day-sum form, which gives the same score, is in this folder. The hourly form, 1.4 GB, is in the data record, [10.5281/zenodo.25524290](https://doi.org/10.5281/zenodo.25524290) |

The data record at Zenodo holds every file listed in the manifest, 1.9 GB in all: [10.5281/zenodo.25524290](https://doi.org/10.5281/zenodo.25524290). This folder holds the files that fit a repository, which are enough to recompute every score.

To recompute:

```
git clone https://github.com/Dingdong-Inc/frn-50k-baseline && git -C frn-50k-baseline checkout 8af694a0
python score.py --baseline frn-50k-baseline --files . --compact --expected expected.json
```

Run it in the environment the benchmark pins. `score.py` lists it.

**What cannot be recomputed from these files.** axon's "never fitted" recovery scores: those models' outputs were not saved. TimesNet's scores on the same stores can be, with `python score.py --part held-out` and the lists in [`splits/`](splits). TFT's scores: the paper's script saves score tables, not forecasts. axon's forecast cannot be regenerated bit for bit from its models; its saved forecasts are released and score as published.

The files in `forecasts/`, `recovered-demand/` and `recovery/` are derived from FreshRetailNet-50K and are released under its licence, CC BY 4.0, with credit to Dingdong.

## 6. What we have validated, and what remains

- **Demand recovery:** We tested recovery by deliberately hiding sales from in-stock hours, following the benchmark's methodology. Real stock-outs are different: actual unmet demand is never recorded, so this has not yet been validated against real stock-out events.
- **Forecasting integration:** We tested axon's recovered demand with three research forecasting methods. Its impact on live planning, replenishment and ordering systems is yet to be evaluated.
- **Dataset coverage:** The evaluation uses one public dataset from a single fresh-food retailer, covering approximately three months.
- **Independent reproduction:** The benchmark data and evaluation files are publicly available for verification. No outside party has reproduced the scores yet.
- **Baselines:** Two of the paper's recovery baselines, ImputeFormer and SAITS, did not reproduce in our reruns. Neither is used in a comparison.

## References

1. Y. Wang, J. Gu, L. Long, X. Li, L. Shen, Z. Fu, X. Zhou, X. Jiang. *FreshRetailNet-50K: A Stockout-Annotated Censored Demand Dataset for Latent Demand Recovery and Forecasting in Fresh Retail.* arXiv:2505.16319v6, 2026. Data CC BY 4.0, credit to Dingdong.
2. Dingdong-Inc. `frn-50k-baseline`, Apache-2.0, commit `8af694a0`.
3. H. Wu, T. Hu, Y. Liu, H. Zhou, J. Wang, M. Long. *TimesNet: Temporal 2D-Variation Modeling for General Time Series Analysis.* arXiv:2210.02186, 2022.
4. B. Lim, S. Ö. Arık, N. Loeff, T. Pfister. *Temporal Fusion Transformers for Interpretable Multi-horizon Time Series Forecasting.* International Journal of Forecasting 37(4), 2021.
5. A. Zeng, M. Chen, L. Zhang, Q. Xu. *Are Transformers Effective for Time Series Forecasting?* AAAI 2023. (DLinear.)

6. A. F. Ansari, O. Shchur, J. Küken, A. Auer, B. Han, P. Mercado, S. S. Rangapuram, H. Shen, L. Stella, X. Zhang, M. Goswami, S. Kapoor, D. C. Maddix, P. Guerron, T. Hu, J. Yin, N. Erickson, P. M. Desai, H. Wang, H. Rangwala, G. Karypis, Y. Wang, M. Bohlke-Schneider. *Chronos-2: From Univariate to Universal Forecasting.* arXiv:2510.15821, 2025. Model `amazon/chronos-2`, Apache-2.0.
7. G. Ke, Q. Meng, T. Finley, T. Wang, W. Chen, W. Ma, Q. Ye, T.-Y. Liu. *LightGBM: A Highly Efficient Gradient Boosting Decision Tree.* Advances in Neural Information Processing Systems 30, 2017.
8. Y. Liu, T. Hu, H. Zhang, H. Wu, S. Wang, L. Ma, M. Long. *iTransformer: Inverted Transformers Are Effective for Time Series Forecasting.* arXiv:2310.06625, 2023.
9. T. Nie, G. Qin, W. Ma, Y. Mei, J. Sun. *ImputeFormer: Low Rankness-Induced Transformers for Generalizable Spatiotemporal Imputation.* KDD 2024. arXiv:2312.01728.
10. Y. Tashiro, J. Song, Y. Song, S. Ermon. *CSDI: Conditional Score-based Diffusion Models for Probabilistic Time Series Imputation.* NeurIPS 2021. arXiv:2107.03502.
11. V. Fortuin, D. Baranchuk, G. Rätsch, S. Mandt. *GP-VAE: Deep Probabilistic Time Series Imputation.* AISTATS 2020. arXiv:1907.04155.
12. W. Du, D. Cote, Y. Liu. *SAITS: Self-Attention-based Imputation for Time Series.* Expert Systems with Applications 219:119619, 2023. arXiv:2202.08516.

References 3 to 5 are cited as the dataset's paper cites them. References 6 to 12 were checked against their own pages on 22 December 2026.
