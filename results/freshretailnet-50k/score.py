#!/usr/bin/env python
"""Score the released FreshRetailNet-50K files with the benchmark's own metric code.

    python score.py --baseline /path/to/frn-50k-baseline --files /path/to/these/files [--compact] [--expected expected.json]

What it does
  - downloads the public dataset `Dingdong-Inc/FreshRetailNet-50K` through the `datasets` library (as the benchmark's
    own code does);
  - imports the benchmark's code from a clone of https://github.com/Dingdong-Inc/frn-50k-baseline (commit 8af694a0).
    Nothing from that repository is copied into this file;
  - recovery: makes the hidden hours with the benchmark's own generator (`set_seed(1024)`, share 0.3) and calls its
    `evaluation_mnar` and `evaluation_decoupling` on each released recovery file;
  - held-out stores: scores the benchmark's best method on the stores and cities listed in splits/, with the same
    `evaluation_mnar`;
  - forecasts: calls the `cal_metrics` of the benchmark's TFT script on each released forecast file;
  - prints every score, and, with --expected, the largest difference from the scores we published.

It contains no model and fits nothing. Run it in the environment the benchmark pins (Python 3.8, numpy 1.23.5,
torch 2.0.1, pandas 1.5.3, datasets 3.1.0, pypots, pytorch-forecasting 1.0.0): the hidden hours depend on numpy's
random stream, and importing the benchmark's scripts imports their dependencies.

--compact reads the `*_day-sum_*` recovery files in place of the hourly ones. The benchmark's recovery measure uses
only each day's sum over hours 6 to 21, so the two give the same score; the day-sum files are small.

The recovery part and the forecast part run in separate processes, because the benchmark has two different packages
both named `data`.
"""
import argparse
import contextlib
import glob
import io
import json
import os
import re
import subprocess
import sys

import numpy as np
import pandas as pd

NAME = "Dingdong-Inc/FreshRetailNet-50K"
KEYS = ["store_id", "product_id"]


def captured(fn, *a):
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        fn(*a)
    return buf.getvalue()


def held_out(app, X, train, files, compact):
    """The benchmark's best method (TimesNet, our rerun, fitted on every store) scored on the held-out stores and on
    the held-out cities only (splits/). The benchmark's `evaluation_mnar` is called unchanged: for every series outside
    the held-out set, the hidden hours in its copy of X are filled in, so that function counts none of its days."""
    out = {}
    path = os.path.join(files, "recovery", "timesnet-rerun_day-sum.npz" if compact else "timesnet-rerun_hourly.npz")
    if not (os.path.isdir(os.path.join(files, "splits")) and os.path.exists(path)):
        return out
    z = np.load(path)
    if compact:
        s = z["recovered_day_sum"]
        arr = np.zeros(s.shape + (16,))
        arr[..., 0] = s
    else:
        arr = z["recovered"].astype(np.float64)
    series = train.iloc[::90]                    # one row per series, in the benchmark's series order
    for name, col in (("held-out-stores", "store_id"), ("held-out-cities", "city_id")):
        ids = pd.read_csv(os.path.join(files, "splits", name + ".csv"))[col]
        keep = np.repeat(series[col].isin(ids).to_numpy(), 3)          # three 30-day windows a series
        Xs = X.copy()
        Xs[~keep, :, 0] = np.nan_to_num(Xs[~keep, :, 0])
        text = captured(app.evaluation_mnar, Xs, arr.reshape(-1, 480, 1))
        w = float(re.search(r"wape ([-\d.e]+)", text).group(1))
        b = float(re.search(r"wpe ([-\d.e]+)", text).group(1))
        out["timesnet-rerun_hourly.npz @ " + name] = {"wape": w, "wpe": b}
        print("recovery   %-52s WAPE %.4f  bias %+.4f  (%d series)" % ("timesnet-rerun @ " + name, w, b, int(keep.sum()) // 3), flush=True)
    return out


def recovery(baseline, files, compact, only_splits=False):
    exp = os.path.join(baseline, "latent_demand_recovery", "exp")
    os.chdir(exp)
    sys.path.insert(0, exp)
    import app                                   # the benchmark's script
    from data import load_data                   # the benchmark's data code
    from datasets import load_dataset
    cfg = dict(app.CONFIG)
    cfg["missing_rate"] = 0.3
    app.set_seed(1024)
    with contextlib.redirect_stdout(io.StringIO()):
        X = load_data(cfg)["train_set"]["X"]
    out = {}
    pattern = "*_day-sum_*.npz" if compact else "*_hourly_*.npz"
    names = sorted(glob.glob(os.path.join(files, "recovery", pattern)))
    names += sorted(glob.glob(os.path.join(files, "recovery", "timesnet-rerun_day-sum.npz" if compact else "timesnet-rerun_hourly.npz")))
    for path in ([] if only_splits else names):
        z = np.load(path)
        if compact:                              # the day's sum placed in its first hour: the measure sums the 16 hours
            s = z["recovered_day_sum"]
            arr = np.zeros(s.shape + (16,))
            arr[..., 0] = s
        else:
            arr = z["recovered"].astype(np.float64)
        text = captured(app.evaluation_mnar, X, arr.reshape(-1, 480, 1))
        w = float(re.search(r"wape ([-\d.e]+)", text).group(1))
        b = float(re.search(r"wpe ([-\d.e]+)", text).group(1))
        key = os.path.basename(path).replace("_day-sum", "_hourly") if compact else os.path.basename(path)
        out[key] = {"wape": w, "wpe": b}
        print("recovery   %-52s WAPE %.4f  bias %+.4f" % (key, w, b), flush=True)
    train = load_dataset(NAME)["train"].to_pandas().sort_values(KEYS + ["dt"]).reset_index(drop=True)
    out.update(held_out(app, X, train, files, compact))
    if only_splits:
        return out
    for path in sorted(glob.glob(os.path.join(files, "recovered-demand", "*.parquet"))):
        rec = pd.read_parquet(path)
        df = train.merge(rec.rename(columns={"recovered_demand": "sale_amount_pred"}), on=KEYS + ["dt"], how="left")
        assert df.sale_amount_pred.notna().all(), path
        text = captured(app.evaluation_decoupling, df)
        d = float(re.search(r"sale_amount_pred\s+([-\d.e]+)", text).group(1))
        out[os.path.basename(path)] = {"decoupling": d}
        print("decoupling %-52s %+.4f" % (os.path.basename(path), d), flush=True)
    return out


def forecast(baseline, files):
    tft = os.path.join(baseline, "demand_forecasting", "TFT")
    os.chdir(tft)
    sys.path.insert(0, tft)
    import predictTFT as P                       # the benchmark's script; importing it runs no model
    from datasets import load_dataset
    ds = load_dataset(NAME)
    train, ev = ds["train"].to_pandas(), ds["eval"].to_pandas()
    psd = train.groupby(KEYS)["sale_amount"].mean().to_frame("psd")
    ev = pd.merge(ev, psd, on=KEYS)[KEYS + ["dt", "sale_amount", "stock_hour6_22_cnt", "psd"]]
    out = {}
    for path in sorted(glob.glob(os.path.join(files, "forecasts", "*.parquet"))):
        pred = pd.read_parquet(path)
        pred["prediction"] = pred["prediction"].clip(lower=0)      # as the benchmark's scripts do before scoring
        df = pd.merge(ev, pred, on=KEYS + ["dt"])
        assert len(df) == len(ev), path
        res = P.cal_metrics(df, "x", ["psd>=0", "psd>=1", "psd<1"]).groupby("group_type")[["wape", "wpe"]].mean()
        r = {g: [float(res.loc[k, "wape"]), float(res.loc[k, "wpe"])] for g, k in (("all", "psd>=0"), ("low", "psd<1"), ("high", "psd>=1"))}
        out[os.path.basename(path)] = r
        print("forecast   %-62s WAPE %.4f  bias %+.4f  low %.4f  high %.4f" % (os.path.basename(path), r["all"][0], r["all"][1], r["low"][0], r["high"][0]), flush=True)
    for path in sorted(glob.glob(os.path.join(files, "tft-score-tables", "*.parquet"))):   # the benchmark's own output; read, not rescored
        res = pd.read_parquet(path).groupby("group_type")[["wape", "wpe"]].mean()
        r = {g: [float(res.loc[k, "wape"]), float(res.loc[k, "wpe"])] for g, k in (("all", "psd>=0"), ("low", "psd<1"), ("high", "psd>=1"))}
        out[os.path.basename(path)] = r
        print("tft table  %-62s WAPE %.4f  bias %+.4f  (the benchmark's own score table)" % (os.path.basename(path), r["all"][0], r["all"][1]), flush=True)
    return out


def flat(d, pre=""):
    for k, v in d.items():
        if isinstance(v, dict):
            for x in flat(v, pre + k + " / "):
                yield x
        elif isinstance(v, list):
            for i, x in enumerate(v):
                yield pre + k + " [%d]" % i, x
        else:
            yield pre + k, v


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--baseline", required=True, help="a clone of Dingdong-Inc/frn-50k-baseline at 8af694a0")
    ap.add_argument("--files", required=True, help="the folder holding recovery/, recovered-demand/, forecasts/, tft-score-tables/")
    ap.add_argument("--compact", action="store_true", help="read the day-sum recovery files, not the hourly ones")
    ap.add_argument("--expected", help="a JSON of published scores to compare with")
    ap.add_argument("--part", choices=("all", "recovery", "forecast", "held-out"), default="all",
                    help="held-out: only the benchmark's best method on the held-out stores and cities")
    ap.add_argument("--out", default="scores.json")
    a = ap.parse_args()
    a.baseline, a.files, a.out = (os.path.abspath(p) for p in (a.baseline, a.files, a.out))
    if a.part == "all":
        got = {}
        for part in ("recovery", "forecast"):
            tmp = a.out + "." + part
            cmd = [sys.executable, os.path.abspath(__file__), "--baseline", a.baseline, "--files", a.files, "--part", part, "--out", tmp]
            subprocess.check_call(cmd + (["--compact"] if a.compact else []))
            got.update(json.load(open(tmp)))
            os.remove(tmp)
        json.dump(got, open(a.out, "w"), indent=1, sort_keys=True)
        if a.expected:
            want = dict(flat(json.load(open(os.path.abspath(a.expected)))))
            have = dict(flat(got))
            miss = sorted(k for k in want if k not in have)
            worst = max((abs(have[k] - want[k]), k) for k in want if k in have)
            print("compared %d published scores; largest difference %.2e (%s); not scored here: %d" % (len(want) - len(miss), worst[0], worst[1], len(miss)))
            for k in miss:
                print("  not scored:", k)
        return 0
    if a.part == "forecast":
        res = forecast(a.baseline, a.files)
    else:
        res = recovery(a.baseline, a.files, a.compact, only_splits=(a.part == "held-out"))
    json.dump(res, open(a.out, "w"), indent=1, sort_keys=True)
    return 0


if __name__ == "__main__":
    sys.exit(main())
