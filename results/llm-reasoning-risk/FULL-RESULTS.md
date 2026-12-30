# Full results

Every figure here is recomputed by `score.py` from the per-run score files; `SCORE-OUTPUT.txt` is its printed output. Definitions are in the [Protocol](PROTOCOL.md). The three levels follow Pearl's Causal Hierarchy (PCH): seeing, doing, and imagining.

## Level 1 · Seeing and summarising data (Association)

### Q1: units lost to stock-outs

| | Error per store, product and day | Low-volume products | Stock-outs of 10 hours or more | Total, signed | Chain total stated |
|---|---:|---:|---:|---:|---:|
| axon | 36.6% | 52.6% | 31.0% | -9.1% | 312.6k |
| Sonnet 5.6, 10 runs | 40.3% to 49.2% | 60.5% to 69.1% | in scores.json | +9.0% to +21.3% | 394.5k to 438.4k |

- Sonnet runs closer than axon: 0 of 10.
- Consistency and speed. axon: 0% repeat variance, 36 s, $0 marginal LLM cost (27 times faster); its training took 1248 s, once. Sonnet: 394.5k to 438.4k swing in the chain total, median run 952 s, list price USD 0.23.
- One added sentence of warning moved Sonnet's total error from +9.0% to +17.2% (5 runs) to +14.4% to +21.3% (5 runs).

### Q2: which products to cut

- 400 products have a known answer; 47 of them had starved shelves.
- axon: 3 wrongly cut, 3 missed; 1 of the 47 starved products wrongly cut; 149 products cut in all. 0 flips: one fixed list.
- Sonnet, 10 runs on the same data: 3 wrongly cut, 3 missed, 1 starved product wrongly cut, in every run; 140 to 144 products cut in all.
- Products cut in some of those runs and kept in others: 10 (ids 44, 110, 237, 330, 388, 445, 509, 733, 788, 816). In its written advice Sonnet advised cutting 29 products immediately in one run and 75 in another.
- From a daily sales export with no stock columns, 3 runs: 24, 51, 128 products cut; starved products wrongly cut: 3, 8, 11 of 47. All three answers said the stock data was missing.
- Voided before the runs were isolated: 4 of the 8 runs with no data dictionary or opaque names (they read the host's process list).

### Q3: next week's demand

| | Error per store, product and day | Total, signed |
|---|---:|---:|
| **axon (stock-out-aware forecast)** | **30.0%** | -4.8% |
| Sonnet 5.6, 5 runs | 28.4% to 31.2% (median 29.8%) | -4.3% to +5.4% |
| axon-forecast (fitted on raw sales) | 32.1% | -13.0% |
| lightgbm-baseline (fitted on raw sales) | 31.8% | -18.3% |
| lightgbm-baseline (fitted on recovered demand) | 31.4% | -17.5% |

- axon's forecasting paired with its stock-out demand recovery matched Sonnet. Sonnet's forecast total ran from 224.8k to 247.4k (true 234.8k) and its runs took 12 to 42 minutes; axon gives one fixed forecast.
- The "raw sales" rows are the forecaster alone, without the recovery step: a partial pipeline, kept here for the record (Protocol, section 7).

## Level 2 · Doing and planning (Intervention)

### Campaign lift (c1, c2)

Setups 1 to 4 are `rung1`, `rung2`, `rung3` and `rung3-persistent` in the score files.

| Test file | True net units | axon: error, 3 trainings (units) | axon: spread between trainings | axon: truth inside its range | axon: wrong calls of 20 | axon's flag | Sonnet: error, each run (units) | Sonnet: truth inside its range | Sonnet: wrong calls of 20 |
|---|---:|---|---:|---:|---|---|---|---:|---|
| Setup 1 · Direct effects | 36,376 | -7.1%, -6.9%, -6.4% (33,789 to 34,039) | 0.7% | 0 of 3 | 0, 0, 1 | not flagged | -0.9%, +11.6%, +12.7%, +19.6%, +37.5% (36,045 to 50,000) | 3 of 5 | 0, 0, 0, 0, 0 |
| Setup 2 · Displays, dip & stock-outs | 23,191 | -5.9%, -4.6%, -4.4% (21,815 to 22,162) | 1.6% | 3 of 3 | 1, 1, 1 | not flagged | -5.1%, +10.0%, +10.4%, +12.1%, +33.7% (22,000 to 31,000) | 5 of 5 | 1, 1, 1, 1, 1 |
| Setup 3 · Missing weekly market shocks | 37,038 | +45.1%, +47.6%, +49.0% (53,748 to 55,200) | 2.7% | 0 of 3 | 1, 1, 1 | low | -1261.0%, -59.5%, +170.0%, +210.5%, +272.6% (-430,000 to 138,000) | 1 of 5 | 8, 9, 10, 10, 10 |
| Setup 4 · Missing persistent market shocks | 31,126 | +51.8%, +53.5%, +54.4% (47,240 to 48,052) | 1.7% | 0 of 3 | 2, 2, 2 | low | -3.6%, +44.6%, +92.8%, +147.4%, +189.2% (30,000 to 90,000) | 3 of 5 | 2, 2, 4, 5, 6 |
| Setup 4, with two noisy columns for the missing factors | 31,126 | +46.7%, +47.0%, +48.7% (45,671 to 46,291) | 1.4% | 0 of 3 | 2, 2, 2 | low | +54.2%, +137.7%, +157.0% (48,000 to 80,000) | 1 of 3 | 4, 4, 4, 4, 4 |

- axon gives the exact same answer every time (0% repeat variance); across three separate trainings its answer moved by under 3%.
- On Setups 3 and 4 axon is 45% to 54% too high and its ranges do not contain the truth; those answers carry a low-confidence flag.
- On Setup 3 Sonnet's five answers run from 430,000 units lost to 138,000 gained.

### The 14 decisions: planning (w1, w3, w4) and counterfactual (u1 to u4) questions

"Every cause in file" is Setup 2 (`rung2`, `whatif-rung2`); "hidden causes" is Setup 3 (`rung3`, `whatif-rung3`). Lower is better in every row. The planning questions are Level 2; u1 to u4 are Level 3 · Imagining and attributing (Counterfactual).

| Decision | Setup | axon | Sonnet median | Sonnet 5-run spread | Sonnet runs with no usable answer | Sonnet runs closer than axon | axon closer than the median | axon at most half |
|---|---|---:|---:|---|---:|---:|---|---|
| u1 · Sales without the campaign, per store-week (error, %) | 2 | 1.56 | 2.96 | 1.43 to 3.05 | 2 | 1 of 5 | yes | no |
| u1 · Sales without the campaign, per store-week (error, %) | 3 | 2.39 | 3.07 | 2.33 to 11.84 | 0 | 1 of 5 | yes | no |
| u2 · Where the campaign hurt (1 minus F1) | 2 | 0.41 | 1.00 | 0.77 to 1.00 | 0 | 0 of 5 | yes | yes |
| u2 · Where the campaign hurt (1 minus F1) | 3 | 0.53 | 1.00 | 1.00 to 1.00 | 1 | 0 of 5 | yes | no |
| u3 · Campaign or organic growth (error, points) | 2 | 2.05 | 4.77 | 2.95 to 6.30 | 0 | 0 of 5 | yes | yes |
| u3 · Campaign or organic growth (error, points) | 3 | 3.07 | 17.19 | 13.18 to 18.65 | 0 | 0 of 5 | yes | yes |
| u4 · Stolen and stocked up early (error, points) | 2 | 2.44 | 4.31 | 2.77 to 5.44 | 0 | 0 of 5 | yes | no |
| u4 · Stolen and stocked up early (error, points) | 3 | 8.14 | 23.42 | 3.22 to 28.19 | 0 | 1 of 5 | yes | yes |
| w1 · Lift kept without displays (error, points) | 2 | 0.14 | 3.18 | 2.18 to 12.52 | 1 | 0 of 5 | yes | yes |
| w1 · Lift kept without displays (error, points) | 3 | 1.39 | 5.18 | 4.08 to 5.48 | 0 | 0 of 5 | yes | yes |
| w3 · Keep only the winners (error on the change, units) | 2 | 2,409 | 9,835 | 91 to 12,966 | 0 | 1 of 5 | yes | yes |
| w3 · Keep only the winners (error on the change, units) | 3 | 2,926 | 761 | 0 to 71,050 | 0 | 3 of 5 | **no** | no |
| w4 · Promo rollout to five more stores (error, as a share of the truth) | 2 | +36.6% | +29.0% | +8.9% to +402.5% | 0 | 3 of 5 | **no** | no |
| w4 · Promo rollout to five more stores (error, as a share of the truth) | 3 | +1.7% | +278.4% | +197.9% to +796.7% | 0 | 0 of 5 | yes | yes |

- axon closer than Sonnet's median: **12 of 14**. At most half of it: 8.
- Sonnet's median closer: w3 whatif-rung3, w4 whatif-rung2.
- Run by run: axon closer in 56 of 70; Sonnet closer in 10; no usable Sonnet answer in 4. Together 60 of 70 (85.7%).
- axon gives one answer per file, the same on every repeat (0 failed runs).

### w3 in more detail

Read F1 first: if a run keeps all categories or picks losers, a small change error is meaningless. "Change err" is the pre-registered figure: the error of the stated change in units. F1 (on the true winners; higher is better) and "sales captured" (the value of the chosen list against the true winners' list, in units next month; 0 is best) are further readings of the same recorded answers.

| Setup | | True winners found | Categories kept | Precision | Recall | F1 | Sales captured | Change err | Direction right | Total-sales error |
|---|---|---|---|---:|---:|---:|---:|---:|---|---:|
| 2 | axon | 8 of 8 | 11 | 73% | 100% | **0.84** | -608 | 2,409 | no | 0.84% |
| 2 | Sonnet, 5 runs | 8 to 8 | 9 to 12 | 67% to 89% | 100% to 100% | 0.80 to 0.94 (median 0.84) | 0 to -2,376 | 91 to 12,966 (median 9,835) | 3 of 5 | 1.64% to 4.64% |
| 3 | axon | 8 of 8 | 12 | 67% | 100% | **0.80** | -860 | 2,926 | no | 4.46% |
| 3 | Sonnet, 5 runs | 2 to 8 | 5 to 20 | 40% to 54% | 25% to 100% | 0.31 to 0.67 (median 0.59) | -3,144 to -7,718 | 0 to 71,050 (median 761) | 1 of 5 | 4.52% to 9.73% |

- With hidden shifts (Setup 3), axon beat all 5 Sonnet runs on both category selection and sales captured. Sonnet runs with a higher F1 than axon: 0 on Setup 3, 1 on Setup 2.
- axon said -642 units where the truth for its list is +2,284 (Setup 3), and -804 against +1,605 (Setup 2): the wrong side of zero on both.
- Setup 3: 3 of 5 Sonnet runs kept 19 or 20 of the 20 categories (0 change); run 1 missed 6 of 8 winners, said +66,476 units for a list that loses 4,574, and was off by 71,050 units.

### The single runs quoted on the summary page

- **u1, Setup 3.** Sonnet's run 2: error 11.84%; its ranges held the truth for 16.1% of store-weeks; its answers imply the campaign added 161,895 units against a true 54,288 (+198%). axon: error 2.39%; its answers imply 73,479 (+35%). Assuming the campaign changed nothing gives 6.4%.
- **w4, Setup 2.** True 59.7 units. axon 81.5 (+36.6%). Sonnet 65, 70, 77, 92, 300 (+8.9%, +17.3%, +29.0%, +54.1%, +402.5%); truth inside its range in 4 of 5.
- **w4, Setup 3.** True 65.8 units. axon 66.9 (+1.7%). Sonnet 196, 245, 249, 540, 590 (+197.9%, +272.3%, +278.4%, +720.7%, +796.7%); truth inside its range in 0 of 5.
- **u2, Setup 2.** 1,689 of 16,470 store-weeks truly hurt. axon named 2,634, 1,268 of them right. Sonnet named 1903, 0, 0, 0, 1562; right: 0, 0, 0, 0, 381.
- **u4, Setup 2.** Share of the extra units taken from other products: true 42%; axon 47%; Sonnet 38%, 39%, 39%, 40%, 41%.
- **u3, Setup 2.** Categories in the wrong class, of 13: axon 0; Sonnet 0, 0, 1, 1, 1.
- **u2, Setup 3.** 2,245 of 23,055 store-weeks truly hurt. axon named 985, 751 of them right. Sonnet named 0, 296, 0, 0; right: 0, 0, 0, 0.
- **u4, Setup 3.** Share of the extra units taken from other products: true 42%; axon 27%; Sonnet 0%, 3%, 5%, 11%, 39%.
- **u3, Setup 3.** Categories in the wrong class, of 11: axon 1; Sonnet 2, 4, 4, 4, 5.
- **w2, not comparable.** Sonnet's figure over the planted one: 3.6 to 4.1 times (Setup 2) and 3.2 to 3.4 times (Setup 3).

### The missing factors' combined pull, as axon estimated it from each file

On u1 to w4 the same model ran on every file with no per-file setting. 1.00 means none.

| Test file | Hidden factors truly present | axon's estimate from the data |
|---|---|---:|
| Setup 2 | no | 1.00 |
| Setup 3 | yes | 1.09 |
| Setup 2, planning file | no | 0.99 |
| Setup 3, planning file | yes | 1.15 |
