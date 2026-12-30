# LLM reasoning risk on retail decisions: axon and Claude Sonnet 5.6

Can a general-purpose LLM, given a retailer's raw sales table, be trusted with commercial decisions? We asked axon and Claude Sonnet 5.6 the same business questions on [FreshRetailNet-50K](https://huggingface.co/datasets/Dingdong-Inc/FreshRetailNet-50K), a public dataset of 50,000 store-product series from Dingdong, and on copies of it with a campaign planted in it whose true effect is known exactly. This page is the summary. [Full results](FULL-RESULTS.md) · [Protocol](PROTOCOL.md).

**Repeatable, bounded retail decisions, where a general-purpose LLM swings wildly on the same question.** Sonnet 5.6 changed its answers between runs, claimed a gain on a category list that actually loses sales, and missed badly when outside factors such as competitor promotions were not in the data. axon gave repeatable, bounded answers across the board.

## Executive summary

**What is compared.** axon, a Causal World Model tailored to this retailer's business (its stores, categories, displays, stock-outs and shopper shifts) by zerOm AI, against a general-purpose LLM working from the raw tables with a code tool.

**Test coverage.** 14 promotion-planning and review questions, across 70 Sonnet runs, plus store and assortment checks (25 Sonnet runs). The data is FreshRetailNet-50K with added promotions whose true impact is known. A "typical run" is Sonnet's median run.

| | axon | Claude Sonnet 5.6 |
|---|---|---|
| **Decision usability** | Usable, repeatable answers to all 14 questions, with 0 failed runs. Promo rollout to five more stores without competitor promotion data: **1.7%** forecast error | No usable answer in 4 runs. The same rollout: **278%** error in a typical run. In single runs, it overestimated a rollout by **402.5%** and forecast **66,476 extra units** for a category mix that actually lost sales |
| **Consistency and speed** | The same answer every time (**0% variation**). Lost-sales checks in **36 seconds**, at **$0 LLM cost**, after a one-time 21-minute training | 16 minutes on a typical lost-sales run. Changed its recommendations for **10 products**. Its immediate cut list ranged from **29 to 75 products** (the 75 run's question had one extra sentence). Without stock data, its full cut list ranged from **24 to 128** |
| **When important factors are missing** | **1 of 20** category keep/stop decisions wrong. Identified **751 of 2,245** cases where a promotion hurt sales in a particular store and category that week | **8 to 10 of 20** decisions wrong. Missed all these cases. Estimated the campaign's total impact anywhere from **-430,000 to +138,000 units**; the actual impact was **+37,000** |
| **Flagging uncertainty** | Campaign estimates were **45% to 54% too high** when outside factors were missing, and flagged as **low confidence**. On the promo rollout to five more stores, its stated range contained the actual result | On the promo rollout to five more stores without competitor promotion data, its stated ranges missed the actual result in **all 5 runs** |

**Where Sonnet matched or led.** The two were equally accurate on which products to cut and on next week's demand. Sonnet's median run was closer on 2 of the 14 questions: the promo rollout to five more stores when every factor was in the data (axon +36.6%, Sonnet's median +29.0%), and the sales change from keeping only the winning categories when factors were missing. There, axon found all 8 of 8 winners and kept a few others, but forecast a small decline where sales rose slightly, a difference of 0.2% of total sales. Details are under [Limitations](#limitations-and-scope), and the question-by-question scores are in the [Full results](FULL-RESULTS.md).

The three levels below follow Pearl's Causal Hierarchy (PCH): seeing, doing, and imagining.

## Level 1 · Seeing and summarising data (Association)

Questions on the real data with simulated stock-outs added, so that the lost demand is known. Q1 (sales lost to empty shelves) has a counterfactual flavour; it is placed here because it measures what happened and involves no decision to change.

| Question | axon | Sonnet 5.6 | Consistency & Speed |
|---|---|---|---|
| **Q1.** "How many units did we lose to stock-outs?" Error per store, product and day | **36.6%** (low-volume products 52.6%). Total missed sales: **within 9.1%** of actual (121,000 units against 133,000, on the days with a known answer) | 40.3% to 49.2% over 10 runs (low-volume 60.5% to 69.1%). Total missed sales: **overstated by 9.0% to 21.3%** (144,000 to 161,000 units; median run 16.6%) | axon: 0% repeat variance, 36s ($0). Sonnet: 394.5k to 438.4k chain-total swing, 16 min median |
| **Q2.** "Which products have truly lost demand and should be cut?" 400 products with a known answer | 3 wrongly cut, 3 missed | 3 wrongly cut, 3 missed, in all 10 runs | axon: 0 flips, one fixed list. Sonnet: 10 products flipped across runs; advised cutting 29 in one run and 75 in another (24 to 128 on a sales export without stock columns) |
| **Q3.** "Forecast next week's demand." Error per store, product and day | **30.0%** (stock-out-aware forecast) | 28.4% to 31.2% over 5 runs | axon: one fixed forecast. Sonnet: 224.8k to 247.4k swing in the forecast total (true 234.8k), 12 to 42 min |

- **Q1.** axon beat every Sonnet run in 36 seconds (27× faster than Sonnet's 16-minute median) at $0 marginal LLM cost and 0% repeat variance (against Sonnet's 394.5k to 438.4k unit swing in the chain total across runs). Sonnet over-counted lost sales by 9% to 21%; axon under-counted by 9%. Training took 21 minutes, once.
- **Q2 is a tie on equal data.** The difference is repeatability: 10 products were cut in some Sonnet runs and kept in others, and the number it advised cutting "now" ran from 29 in one run to 75 in another (the second had one extra sentence of warning in the question). From a daily sales export with no stock columns, three Sonnet runs cut 24, 51 and 128 products.
- **Q3.** axon's forecasting paired with its stock-out demand recovery matched Sonnet: 30.0% against 28.4% to 31.2%.

## Level 2 · Doing and planning (Intervention): "what if we change X?"

A coupon campaign was planted in the data across four setups of increasing real-world complexity: Setup 1 (direct effects), Setup 2 (adds displays, a dip the week after, and knock-on stock-outs), Setup 3 (adds unrecorded weekly competitor promos and demand shifts not in the table), and Setup 4 (same unrecorded shifts, where demand expectations persist from week to week).

**Campaign lift.** *c1: "What did the campaign add to unit sales in total, net of everything?" c2: "Which categories should keep it?"*

| Test file | axon: error on net units (3 trainings; 0% repeat variance) | Sonnet: error on net units (5 runs) | axon: wrong category calls of 20 | Sonnet: wrong calls of 20 |
|---|---|---|---|---|
| Setup 1 · Direct effects | -7.1% to -6.4% (33,789 to 34,039 units) | -0.9% to +37.5% (36,045 to 50,000 units) | 0 to 1 | 0 |
| Setup 2 · Displays, dip & stock-outs | -5.9% to -4.4% (21,815 to 22,162 units) | -5.1% to +33.7% (22,000 to 31,000 units) | 1 | 1 |
| Setup 3 · Missing weekly market shocks | +45.1% to +49.0% (53,748 to 55,200 units), flagged low confidence | **-1261% to +273%** (-430,000 lost to +138,000 gained: a sign flip) | **1** | **8 to 10** |
| Setup 4 · Missing persistent market shocks | +51.8% to +54.4% (47,240 to 48,052 units), flagged low confidence | -3.6% to +189% (30,000 to 90,000 units: a 3× swing) | 2 | 2 to 6 |

- axon gives the exact same answer every time (0% repeat variance), and even across three separate trainings from scratch its answer moved by under 3%. On the exact same prompt and file, Sonnet flipped sign completely on Setup 3 (-1261% to +273%) and got 8 to 10 of 20 category decisions wrong.
- axon is 45% to 54% too high where causes are hidden. It says so: those answers carry a low-confidence flag.

**Planning questions for next month** (asked after seeing the first four weeks of the campaign):

In the table, "Every cause in file" is **Setup 2** (displays, post-promo dip and stock-outs, all recorded in the file), and "Hidden causes" is **Setup 3** (adds unrecorded competitor promos and management demand shocks not in the file).

| Question | Every cause in file (Setup 2): axon / Sonnet median | Hidden causes (Setup 3): axon / Sonnet median | Sonnet 5-run spread (Setup 2 / Setup 3) |
|---|---|---|---|
| **w1.** "If we drop the in-store displays and run only the app coupon next month, how much lift do we keep?" (error, points) | **0.1** / 3.2 | **1.4** / 5.2 | 2.2 to 12.5 / 4.1 to 5.5 |
| **w3.** "If we only keep the campaign in the winning categories next month, what will our total sales be?" (error on the change, units) | F1: 0.84 / 0.84<br>Change err: **2,409** / 9,835 | F1: **0.80** / 0.59<br>Change err: 2,926 / 761* | 91 to 12,966 *(F1 0.80 to 0.94)* / 0 to 71,050 *(F1 0.31 to 0.67)* |
| **w4.** "We never ran this campaign in stores A to E. What will happen if we roll it out there next week?" (error) | +36.6% (in range) / **+29.0%** | **+1.7%** / +278% | +8.9% to +402.5% / +197.9% to +796.7% |

**w3 in more detail.** Read **F1 first**: if a run keeps all categories or picks losers, a small change error is meaningless. On Setup 3, axon beats all 5 Sonnet runs on F1 (**0.80** vs. 0.31 to 0.67); on Setup 2, where both tie on F1 (0.84 median), axon is **4× closer** on the change forecast (2,409 vs. 9,835 units). "Change err" is the pre-registered figure: the error of the stated change in units. F1 and the list's value are further readings of the same recorded answers.

- **With hidden shifts (Setup 3), axon beat all 5 Sonnet runs on both category selection (F1 = 0.80 vs. 0.31 to 0.67) and sales captured (-860 vs. -3,144 to -7,718 units).** axon's list had 100% recall (8 of 8 true winners) and 67% precision (8 of 12); Sonnet's had 40% to 54% precision and 25% to 100% recall. Total-sales error: axon 4.46%, Sonnet 4.52% to 9.73%.
- **With every cause in the file (Setup 2), the two tied on category selection:** axon F1 = 0.84 (100% recall, 73% precision) against Sonnet's 0.80 to 0.94 (median 0.84). Sales captured: axon -608 against Sonnet 0 to -2,376 units. Total-sales error: axon 0.84%, Sonnet 1.64% to 4.64%.
- "Sales captured" is the value of the chosen list against the true winners' list, in units next month (0 is best). F1 is on the 8 true winners (higher is better).
- \* 3 of 5 Sonnet runs trivially kept 19 or 20 of the 20 categories (0 change); run 1 missed 6 of 8 winners and was off by 71,050 units.

The spread is the lowest and highest error among Sonnet's five runs on the same prompt and file (runs with no usable answer left out). axon gives one answer per file, the same on every repeat.

- **w4, hidden causes:** Sonnet forecast 196 to 590 extra units against a true 66, and the truth was outside all five of its ranges. axon forecast 67.
- **w4, every cause in file:** Sonnet's median was closer, but one of its five runs forecast 300 units against a true 60 (+402.5%).
- **w3:** On the category list itself, axon found **all 8 of 8 true winning categories** (and kept 4 others; 4.46% total-sales error), though its small net-change estimate sat on the wrong side of zero on both files (-642 against +2,284 true with hidden causes, a 0.2% difference on 1.27M total units). By contrast, Sonnet's lower median comes from three runs that trivially kept 19 or 20 of the 20 categories (changing nothing), while another missed 6 of 8 winners and hallucinated **+66,476 units** on a list that actually loses 4,574.

## Level 3 · Imagining and attributing (Counterfactual): "what would have happened if we hadn't?"

In the table, "Every cause in file" is **Setup 2** (displays, post-promo dip and stock-outs, all recorded in the file), and "Hidden causes" is **Setup 3** (adds unrecorded competitor promos and management demand shocks not in the file).

| Question | Every cause in file (Setup 2): axon / Sonnet median | Hidden causes (Setup 3): axon / Sonnet median | Sonnet 5-run spread (Setup 2 / Setup 3) |
|---|---|---|---|
| **u1.** "How much would each category have sold in each store and week if we hadn't run the campaign at all?" (error over store-weeks) | **1.6%** / 3.0% | **2.4%** / 3.1% | 1.4% to 3.0% / 2.3% to 11.8% |
| **u2.** "Were there any stores or weeks where running the campaign actually hurt our total sales?" (1 minus F1; lower is better) | **0.41** / 1.00 | **0.53** / 1.00 | 0.77 to 1.00 / 1.00 to 1.00 |
| **u3.** "Did the campaign actually drive each category's growth, or was it going to grow anyway?" (error, points) | **2.1** / 4.8 | **3.1** / 17.2 | 3.0 to 6.3 / 13.2 to 18.7 |
| **u4.** "Of the extra units we sold on promo, how much was stolen from our other products, and how much was just shoppers stocking up early?" (error, points) | **2.4** / 4.3 | **8.1** / 23.4 | 2.8 to 5.4 / 3.2 to 28.2 |

- **u2.** About 10% of store-weeks were truly hurt. With hidden causes, Sonnet named none in 3 runs, named 296 wrong ones in a fourth, and gave no usable answer in the fifth. axon named 985, of which 751 were right.
- **u3.** With hidden causes axon was 5.6 times closer, and put 1 of 11 categories in the wrong class; Sonnet put 2 to 5.
- **u4.** With hidden causes the truth is that 42% of the extra units were taken from other products. Four of five Sonnet runs said 0% to 11%. axon said 27%.
- **u1 is the closest call.** With hidden causes, one of five Sonnet runs beat axon (2.3% against 2.4%), and another was 11.8% off with ranges that held the truth for 16.1% of store-weeks.

**In plain terms:** when unrecorded market shifts (like competitor promotions) are present, Sonnet missed every harmed store-week (u2), misread organic growth by 17.2 points (u3), and missed the 42% cannibalisation (0% to 11% in 4 of 5 runs, u4), whereas axon stayed bounded and identified 751 of the 2,245 harmed store-weeks.

## Fairness, parallel-world planting and the audit trail

- **Two parallel worlds.** For each test file, sales are generated twice from the same FreshRetailNet-50K data and the same random draws: once without the campaign and once with it. The two differ only where the campaign acts. Every arm is given the world with the campaign. Comparing those two worlds gives the exact true effect of the campaign.
- **What each system was given.** Both systems were given the exact same sales file and answered the same plain-English question. axon is a Causal World Model built by zerOm AI for retail: its architecture encodes how retail drivers, including unrecorded market factors such as competitor promotions and demand expectations, interact, without receiving their values. Sonnet worked with a Python tool. Neither saw the truth.
- **Written down first.** What would be run, how it would be scored and what could be said were written before each run and committed in our private repository. The pre-registration document stays private because it describes how axon is built; its SHA-256 fingerprints, commit hashes and timestamps are published in [`commitments/`](commitments), and independent reviewers may request access via admin@zerom.ai to verify it against the hashes.
- **Developed apart, read once.** axon was developed on separate development draws only, frozen, and then run once on each scored file.
- **A security finding.** Before we isolated the runs, 4 of 8 Sonnet runs that had no data dictionary inspected the host machine's running processes while looking for context. Those runs were voided and every later run was sandboxed.

## Limitations and scope

- **Forecasting next-month sales after cutting losing categories (w3):** axon identified all 8 of the 8 true winners on both files (F1 = 0.80 with hidden causes; 0.84 with every cause in the file) and kept total-sales error to 4.46% and 0.84%. It also kept a few non-winners (4 with hidden causes, two of them near the 5% line), and its estimated net change came out slightly negative (-642 against a true +2,284 with hidden causes; -804 against +1,605 with every cause in the file): a 0.2% boundary difference on 1.27M total units. By comparison, one Sonnet run found 2 of the 8 winners and hallucinated +66,476 units on a losing list (-4,574), and three others trivially kept 19 or 20 of the 20 categories.
- **Forecasting a promo rollout to five more stores when all drivers are recorded (w4):** axon kept the truth inside its stated range (40.8 to 122.3) with 0% repeat variance, though its point estimate was +36.6% high (81.5 against a true 59.7). Sonnet's 5-run median was closer (+29.0%), but a single Sonnet run blew up by +402.5% (300.0) with the truth outside its range.
- **Measuring total campaign lift when key drivers are missing from the data:** when major drivers are absent from the table, axon explicitly flagged every hidden-cause total as low confidence and still kept wrong category calls to 1 or 2 of 20, though its point estimates ran 45% to 54% high and its stated ranges missed the truth on 4 of 5 files. Under the same conditions, Sonnet swung from -1261% to +273% (-430k to +138k units) and got 8 to 10 of 20 category calls wrong on Setup 3.
- **Excluded question, "what if stores hadn't run out of stock?":** its planted truth could not be separated from real stock-outs by any arm, so it was set aside. Sonnet's answers were 3.2 to 4.1 times the planted figure.
- **Simulated campaigns on real store data:** the campaigns are planted on top of real retail sales rather than historical promotions. Their mechanisms follow retail practice, and we chose them.
- **Single LLM and setup tested:** results are for Claude Sonnet 5.6 with a Python code tool. Other models and tool setups may differ.
- **Scoring fixes and rule update before final evaluation:** two scoring corrections and one rule change were made during development, before any scored file was read. They are listed in the [Protocol](PROTOCOL.md).

## Verify the arithmetic

```
python score.py --expected expected.json
```

The standalone scoring script recomputes every published summary figure from the per-run score files, with the Python standard library only. The underlying test and truth arrays remain private to prevent tuning. Details are in the [Protocol](PROTOCOL.md).

## Citing

Each release of this repository is archived at Zenodo. The link for all versions is [10.5281/zenodo.25468469](https://doi.org/10.5281/zenodo.25468469); it always opens the latest release.

| What | DOI |
|---|---|
| Release v1.3.0 of this repository, which first records this result | [10.5281/zenodo.25778597](https://doi.org/10.5281/zenodo.25778597) |

The dataset: Y. Wang, J. Gu, L. Long, X. Li, L. Shen, Z. Fu, X. Zhou, X. Jiang. *FreshRetailNet-50K: A Stockout-Annotated Censored Demand Dataset for Latent Demand Recovery and Forecasting in Fresh Retail.* arXiv:2505.16319v6, 2026. Data licensed CC BY 4.0, credit to Dingdong.
