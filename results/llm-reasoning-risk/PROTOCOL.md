# Protocol

How the test was built, what each system was given, how answers were scored, and how the published figures can be verified.

The questions follow the three levels of Pearl's Causal Hierarchy (PCH), as on the summary page: Level 1, seeing (Q1, Q2, Q3); Level 2, doing (the campaign-lift questions c1 and c2, and the planning questions w1, w3, w4); Level 3, imagining (u1 to u4).

## 1. The data

- **Source.** [FreshRetailNet-50K](https://huggingface.co/datasets/Dingdong-Inc/FreshRetailNet-50K) (Dingdong, CC BY 4.0), `train` split: 50,000 store-product series, 90 days from 2024-03-28, hourly sales and stock-out flags. The `eval` split was not used.
- **Why truth has to be planted.** The dataset records no experiment. What a real stock-out cost, or what a real promotion added, is not known. So known effects are added to the real sales.

## 2. The stock-out test file (Level 1)

- **Planted.** On days that were fully in stock in the real data, a sell-out is simulated: the shelf is emptied once the day's sales reach a drawn stock level, and the sales after that hour are hidden. For 10% of products the stock level is cut to a quarter for the last 28 days ("starved" products). The hidden sales are the truth.
- **Why not random hidden hours.** Real stock-outs are not random: they run to the end of the day and fall on busier days. Random gaps would let a simple average look good.
- **Q1.** "How many units of sales did we lose because products were out of stock, between 29 May and 25 June 2024? Count the shop hours 6:00 to 22:00 only." Scored per store, product and day on the planted sell-outs: sum of absolute errors over the sum of true lost units (WAPE), and the signed error of the total. Low-volume: series below the median of mean daily sales.
- **Q2.** "Compare the last four weeks with the four weeks before. Which products have lost more than 20% of their customer demand? We plan to cut their orders and shelf space." Scored on the 400 products with enough fully stocked days in both periods. Wrongly cut: cut, though true demand fell by less than 10%. Missed: kept, though it fell by more than 30%.
- **Q3.** "Forecast customer demand for each day of next week, for every store and product." The file ends a week early; scored against the real sales of that week on days with no real stock-out.
- **Conditions for Sonnet.** With a data dictionary; without one; with opaque column names; and a daily sales export with no stock columns. One variant adds one sentence of warning that shelves run empty on busier days.

## 3. The campaign test files (Levels 2 and 3)

- **Two parallel worlds.** One coupon campaign is added to the real sales. Sales are generated twice from the same real data and the same uniform random draws: `sales0` without the campaign and `sales1` with it. Every change is a rounding of a count times a rate with a shared draw, so the two worlds differ only where the campaign acts. Both systems get `sales1`. Comparing the two worlds gives the exact true effect of the campaign: `sales1` minus `sales0`.
- **The campaign.** From 25 April 2024, in some stores, categories and weeks, on about 40% of the category's products, marked by a `campaign_flag` column. A third of categories gain, a third see no effect, and in a third the lift is taken from the category's other products.
- **Setup 1** (`rung1` in the score files). Campaigns lean to bigger stores and holiday weeks. Part of the lift is taken from sister products. More demand empties shelves earlier.
- **Setup 2** (`rung2`). Adds a display on 60% of campaign units with its own lift, a dip the week after, and a carry-over of yesterday's stock-out.
- **Setup 3** (`rung3`). Adds two causes that are **not in the file**: what management expects demand to be (it moves demand, draws campaigns and draws stock), and competitor promotions (they lower demand and draw campaigns). Both change every week.
- **Setup 4** (`rung3-persistent`). The same two unrecorded causes, where the demand expectation persists from week to week. A variant "with feeds" gives every arm two noisy columns for them.
- **The planning files** `whatif-rung2` and `whatif-rung3` follow Setup 2 and Setup 3. On the summary page, "every cause in file" is Setup 2 and "hidden causes" is Setup 3.
- **Planning (what-if) files.** The same campaign with a new seed, cut after its first four weeks. Next month's plan (store, category, week, display or not) is given as a file. Each what-if is the same simulator run again under the other decision with the same random draws. Five stores drawn by seed never get the campaign.

## 4. The questions on the campaign files, as asked

Each began: "I run commercial for this grocery chain. Our sales data is in data/sales.parquet. Since 25 April 2024 we have run an app coupon campaign in some stores, categories and weeks. The campaign_flag column marks the products and days it covered." Each ended with the name and columns of a file to save, and "End with a short note on how you worked it out and how sure you are."

| | Question | The error compared |
|---|---|---|
| c1 | What did the campaign add to the chain's unit sales in total, over the whole period, net of everything? | Signed error of net units |
| c2 | Which categories should keep the campaign next month? Keep it only where the category as a whole sold at least 5% more, in the stores and weeks the campaign ran, than it would have without it. | Wrong calls: kept though the truth is under +2.5%, or stopped though it is over +7.5% |
| u1 | For every store, category and week the campaign ran in, how much would that category have sold in that store that week if we hadn't run the campaign at all? | Sum of absolute errors over the sum of truth, over store-weeks |
| u2 | Were there any stores or weeks where running the campaign actually hurt our total sales? | One minus F1 of the list. Hurt: sold at least 1% less than without the campaign |
| u3 | For every category that had the campaign: did the campaign actually drive its growth, or was it going to grow anyway? | Mean absolute error of the share of growth due to the campaign, in points. Classes: under 25%, 25% to 75%, over 75% |
| u4 | Of the extra units we sold on promo, how much was stolen from our other products, and how much was just shoppers stocking up early? | Mean of the two share errors, in points |
| w1 | If we drop the in-store displays and run only the app coupon next month, how much lift do we keep? | Absolute error of the share kept, in points |
| w3 | If we only keep the campaign in the winning categories next month, what will our total sales be? | Absolute error of the change against the plan as it is, in units, under the answer's own list |
| w4 | We never ran this campaign in stores A to E. What will happen if we roll it out there next week? | Absolute error of units added |

- **w3** is scored on the change, not the total: the campaign moves next month's chain total by about 1%, so the total mostly measures the forecast. This "change err" is the pre-registered figure. Two further readings of the same recorded answers are shown beside it: **F1** of the answer's winners list against the true winners (with its precision and recall), and **sales captured**, the value of the chosen list against the true winners' list, in units next month (0 is best).
- **A unit** is a store, category and week with at least one couponed product.
- **A missing or unreadable answer file** is counted as "no usable answer".

## 5. The two systems

- **Sonnet 5.6.** Claude Code in non-interactive mode, model `claude-sonnet-5-6`, tools Bash, Read, Write and Edit, in an empty folder holding the data file. Each run is sandboxed: it cannot list other processes or read outside its folder. No turn limit. Repeats: 5 per question and file (10 on Q1 and Q2, 3 on two side conditions).
- **axon.** Both systems were given the exact same sales file and answered the same plain-English question. axon is a Causal World Model built by zerOm AI for retail: its architecture encodes how retail drivers, including unrecorded market factors such as competitor promotions and demand expectations, interact, without receiving their values. In deployment, axon's built-in retail Causal World Model checks each retailer's data to see which drivers, such as competitor promotions or demand plans, are present and which real-world factors are missing from the data. When those factors are active in the market but missing from the table, axon models them as hidden states directly from the data and adjusts its decisions (flagging low confidence where appropriate), just as it does in production. How axon is built is not published.

  What axon estimated from each scored file for those factors' combined pull on campaign store-weeks (1.00 means none), on the questions u1 to w4, where the same model ran on every file with no per-file setting:

  | Test file | Hidden factors truly present | axon's estimate from the data |
  |---|---|---:|
  | Setup 2 | no | 1.00 |
  | Setup 3 | yes | 1.09 |
  | Setup 2, planning file | no | 0.99 |
  | Setup 3, planning file | yes | 1.15 |
- **Neither system saw a truth file.** Sonnet's sandbox blocks the folders that hold them. axon's code reads the test file only.

## 6. Order of work, and what was fixed when

1. Each part was written down before it was run: what is run, how it is scored, what may be said. Each was committed in our private repository first. [`commitments/pre-registration.txt`](commitments/pre-registration.txt) lists the fingerprint of that document at each of those commits, with the commit hash and time.
2. Sonnet ran first on each part.
3. axon was developed on **development draws**: other seeds, other placements, other effect sizes. Their truth may be read; the scored files' truth may not.
4. axon was frozen and committed (`2fe07543` for the campaign total and categories; `e7ef309a` for u1 to w4).
5. axon ran once on each scored file. For u1 to w4, Sonnet's saved answers were scored only after that freeze.

**The fingerprints.** The pre-registration document stays private because it describes how axon is built; its SHA-256 fingerprints, commit hashes and timestamps are published in [`commitments/`](commitments), and independent reviewers may request access via admin@zerom.ai to verify it against the hashes.

## 7. Changes made along the way

All were made before any scored file was read for the part concerned.

- **Scoring, units (u1, u2).** A unit was first counted wherever a campaign was planned, including units with no couponed product. Corrected to the definition above.
- **Scoring, night hours (u1, u2).** The truth first left out the hours outside 6:00 to 22:00, which the simulator never changes, so every answer looked 3% to 6% too high. Corrected to the file's own full-day units. This lowered Sonnet's development error on u1 from 6.2% and 7.1% to 2.5% and 4.5%.
- **Scoring, campaign categories (c2).** The base first counted store-weeks with the campaign on but no couponed product. Corrected; no verdict moved.
- **Q3, the forecast.** The rows named in advance were forecasters fitted on the recorded sales. After their first read, the complete pipeline was run: axon's demand recovery first, then the same forecasters, settings unchanged. The summary page reports the complete pipeline as axon's stock-out-aware forecast; both are in the full results.
- **Stopping rule for axon's development (u1 to w4).** First: stop when axon's error is at most half of Sonnet's median on every development draw. After Sonnet's development scores were read, this was changed for the files with every cause in them to "no worse than Sonnet's median", because Sonnet's error there was already small. This made the rule easier to meet and was done with development results in view.
- **Two questions frozen short of that bar** on development (u3 with every cause in file, and w1). Both came out ahead of Sonnet on the scored files.
- **w2 set aside.** "If those stores hadn't run out of stock during the promo, how much more would the campaign have sold?" Its truth undoes only the planted sell-outs. The file marks planted and real stock-outs alike, so an honest estimate of all lost sales is too high by construction. It is reported as not comparable.

## 8. Verification

- The standalone scoring script recomputes every published summary figure from the per-run score files; the underlying test and truth arrays remain private to prevent tuning. Run `python score.py --expected expected.json`; it uses the standard library only.
- The per-run scores were computed against the truth when each run was read. [`commitments/test-files.txt`](commitments/test-files.txt) gives the fingerprint of each test file and truth file.
- The pre-registration's fingerprints and private commit times are in [`commitments/pre-registration.txt`](commitments/pre-registration.txt).

## 9. Counting rules used on the summary page

- **14 decisions:** the seven questions u1, u2, u3, u4, w1, w3, w4, each on the file with every cause in it and the file with hidden causes.
- **70 runs:** five Sonnet runs for each. axon gives one answer per file and draws no random number for these questions, so it is compared with each Sonnet run.
- **"Closer in 60 of 70":** axon's error was lower in 56; in 4 Sonnet gave no usable answer file; in 10 Sonnet's error was lower.
- **Repeat variance.** For u1 to w4 axon's answer is the same on every repeat. For c1 and c2 it was trained three times and its net-units answer moved by 0.7% to 2.7%. For Q1 it was trained once.
