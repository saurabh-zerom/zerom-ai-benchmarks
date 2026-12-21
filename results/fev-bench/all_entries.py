"""Rank every entry in the fev-bench repository on the Retail tasks, including entries the leaderboard does not display.

Nothing is scored here. The script reads the results files that the benchmark's maintainers publish and applies the
benchmark's own ranking function, fev.leaderboard, with the leaderboard's settings.

Usage:
    git clone https://github.com/autogluon/fev
    pip install fev pyyaml pandas
    python all_entries.py path/to/fev            # every entry
    python all_entries.py path/to/fev --shown    # only the entries the leaderboard displays

With --shown the output equals the official leaderboard's Retail view. The numbers on this page were produced from
fev at commit e8c9d3a (18 December 2026).
"""
import argparse
import glob
import os

import fev
import pandas as pd
import yaml

# The 20 tasks of the leaderboard's Retail domain.
RETAIL = (
    "favorita_stores_1D", "favorita_stores_1M", "favorita_stores_1W",
    "favorita_transactions_1D", "favorita_transactions_1M", "favorita_transactions_1W",
    "hermes", "hierarchical_sales_1D", "hierarchical_sales_1W",
    "m5_1D", "m5_1M", "m5_1W", "restaurant",
    "rohlik_orders_1D", "rohlik_orders_1W", "rohlik_sales_1D", "rohlik_sales_1W",
    "rossmann_1D", "rossmann_1W", "walmart",
)


def entries(node, out):
    """Collect the model entries of models.yaml, whatever sections they sit under."""
    if isinstance(node, dict):
        for key, value in node.items():
            if isinstance(value, dict) and ("organization" in value or "model_type" in value):
                out[key] = value
            else:
                entries(value, out)
    return out


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("fev_repo", help="path to a clone of https://github.com/autogluon/fev")
    ap.add_argument("--shown", action="store_true", help="count only the entries the leaderboard displays")
    ap.add_argument("--top", type=int, default=10)
    args = ap.parse_args()

    root = os.path.join(args.fev_repo, "benchmarks", "fev_bench")
    meta = entries(yaml.safe_load(open(os.path.join(root, "models.yaml"))), {})
    frames, name_of = [], {}
    for path in sorted(glob.glob(os.path.join(root, "results", "*.csv"))):
        frame = pd.read_csv(path)
        name_of[os.path.basename(path)[:-4]] = frame["model_name"].iloc[0]
        frames.append(frame)
    results = pd.concat(frames)
    results = results[results["task_name"].isin(RETAIL)]

    key_of = {name: key for key, name in name_of.items()}
    hidden = {name_of[k] for k, v in meta.items() if v.get("hidden") and k in name_of}
    if args.shown:
        results = results[~results["model_name"].isin(hidden)]

    board = fev.leaderboard(
        results, metric_column="SQL", baseline_model="Seasonal Naive", missing_strategy="impute",
        leakage_imputation_model="Chronos-Bolt", n_resamples=1000, seed=123,
    ).sort_values("win_rate", ascending=False)

    print(f"{len(board)} entries counted, {len(hidden)} of {len(name_of)} not displayed on the leaderboard\n")
    print("| # | Model | Organization | Displayed | Win rate (%) | Skill score (%) |")
    print("|---:|---|---|---|---:|---:|")
    for rank, (model, row) in enumerate(board.head(args.top).iterrows(), 1):
        info = meta.get(key_of.get(model), {})
        print(f"| {rank} | {model} | {info.get('organization', '')} | {'no' if model in hidden else 'yes'} "
              f"| {100 * row['win_rate']:.2f} | {100 * row['skill_score']:.2f} |")


if __name__ == "__main__":
    main()
