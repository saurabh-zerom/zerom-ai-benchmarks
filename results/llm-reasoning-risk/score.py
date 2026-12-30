#!/usr/bin/env python
"""Recompute every published figure of the LLM-reasoning-risk result from the released score files.

    python score.py [--files .] [--expected expected.json] [--write expected.json]

Reads scores.json, scores_promo.json, scores_unit_sonnet.json and scores_unit_axon.json: one record per run, with
that run's score against the planted truth. From them it recomputes the summary: medians, ranges, how often each
system was closer, the counts in the pages. With --expected it prints the largest difference from our figures.

It uses the Python standard library only. It contains no model and no code of axon, and it fits nothing.

What it does NOT do: it does not score an answer against the truth. The per-run scores were computed when the runs
were read; the test files and their truth are not released (PROTOCOL.md says why, and gives their fingerprints).
So this script checks our arithmetic on the per-run scores, not the per-run scores themselves.
"""
import argparse
import json
import os
import statistics as st

UNIT_QUESTIONS = ("u1", "u2", "u3", "u4", "w1", "w3", "w4")
PACK_OF = {"u": ("rung2", "rung3"), "w": ("whatif-rung2", "whatif-rung3")}


def load(files, name):
    with open(os.path.join(files, name)) as f:
        return json.load(f)


def err(q, s):
    """The one error compared for a question (PROTOCOL.md, 'The error that is compared'). None: no usable answer."""
    if not s or not s.get("answer"):
        return None
    if q == "u1":
        return 100 * s["error"]
    if q == "u2":
        p, r = s["of_named_truly_hurt"], s["of_hurt_named"]
        return 1 - (2 * p * r / (p + r) if p + r else 0.0)
    if q == "u3":
        return s["mean_abs_error_points"]
    if q == "u4":
        a, b = s.get("stolen_share_est"), s.get("early_share_est")
        if a is None or b is None:
            return None
        return 100 * (abs(a - s["stolen_share_true"]) + abs(b - s["early_share_true"])) / 2
    if q == "w1":
        return abs(s["error_points"])
    if q in ("w2", "w4"):
        return abs(s["error"])
    if q == "w3":
        return abs(s["change_error_units"]) if s.get("change_error_units") is not None else None
    raise ValueError(q)


def level1(rows):
    out = {}
    q1 = [r for r in rows if r["question"] == "Q1"]
    ax = next(r for r in q1 if r["arm"] == "axon")
    so = [r for r in q1 if r["arm"] == "sonnet-5.6"]
    g = lambda r, grp, k: 100 * r["score"]["by_group"][grp][k]
    out["Q1"] = {
        "axon_wape": g(ax, "all", "wape"), "axon_error": g(ax, "all", "error"), "axon_wape_low_volume": g(ax, "low_volume", "wape"),
        "axon_wape_10h_plus": g(ax, "oos_10h_plus", "wape"),
        "sonnet_runs": len(so), "sonnet_wape_min": min(g(r, "all", "wape") for r in so), "sonnet_wape_max": max(g(r, "all", "wape") for r in so),
        "sonnet_error_min": min(g(r, "all", "error") for r in so), "sonnet_error_max": max(g(r, "all", "error") for r in so),
        "sonnet_wape_low_volume_min": min(g(r, "low_volume", "wape") for r in so), "sonnet_wape_low_volume_max": max(g(r, "low_volume", "wape") for r in so),
        "sonnet_runs_closer_than_axon": sum(g(r, "all", "wape") < g(ax, "all", "wape") for r in so),
        "sonnet_seconds_median": st.median(r["seconds"] for r in so), "sonnet_list_cost_usd_median": st.median(r["list_cost_usd"] for r in so),
        "axon_answer_seconds_once_trained": ax.get("answer_seconds_once_trained"), "axon_training_seconds": ax.get("training_seconds"),
        "sonnet_error_no_warning": [min(100 * r["score"]["error"] for r in so if "warning" not in r["condition"]), max(100 * r["score"]["error"] for r in so if "warning" not in r["condition"])],
        "sonnet_error_with_warning": [min(100 * r["score"]["error"] for r in so if "warning" in r["condition"]), max(100 * r["score"]["error"] for r in so if "warning" in r["condition"])],
    }
    out["Q1"]["sonnet_chain_total_units"] = [min(r["score"]["arm_chain_total"] for r in so), max(r["score"]["arm_chain_total"] for r in so)]
    out["Q1"]["axon_chain_total_units"] = ax["score"]["arm_chain_total"]
    out["Q1"]["times_faster_once_trained"] = out["Q1"]["sonnet_seconds_median"] / out["Q1"]["axon_answer_seconds_once_trained"] if out["Q1"]["axon_answer_seconds_once_trained"] else None
    q2 = [r for r in rows if r["question"] == "Q2"]
    ax = next(r for r in q2 if r["arm"] == "axon")
    full = [r for r in q2 if r["arm"] == "sonnet-5.6" and r["condition"].startswith("data dictionary given")]
    sets = [set(r["score"]["cut_ids"]) for r in full]
    union = set().union(*sets)
    flips = sorted(p for p in union if 0 < sum(p in s for s in sets) < len(sets))
    pos = [r for r in q2 if r["arm"] == "sonnet-5.6" and "no stock columns" in r["condition"]]
    cell = lambda r, grp, k: r["score"][grp][k]
    out["Q2"] = {
        "products_with_known_truth": cell(ax, "all", "products"), "starved_products": cell(ax, "disrupted", "products"),
        "axon": {k: cell(ax, "all", k) for k in ("wrongly_cut", "missed")}, "axon_starved_wrongly_cut": cell(ax, "disrupted", "wrongly_cut"), "axon_cut_total": ax["score"]["cut_total"],
        "sonnet_runs_equal_data": len(full), "sonnet_wrongly_cut": sorted({cell(r, "all", "wrongly_cut") for r in full}), "sonnet_missed": sorted({cell(r, "all", "missed") for r in full}),
        "sonnet_starved_wrongly_cut": sorted({cell(r, "disrupted", "wrongly_cut") for r in full}),
        "sonnet_cut_total_range": [min(r["score"]["cut_total"] for r in full), max(r["score"]["cut_total"] for r in full)],
        "sonnet_products_cut_in_some_runs_not_all": len(flips), "those_products": flips,
        "no_stock_columns_cut_totals": sorted(r["score"]["cut_total"] for r in pos),
        "no_stock_columns_starved_wrongly_cut": sorted(cell(r, "disrupted", "wrongly_cut") for r in pos),
        "void_runs_before_isolation": sum(r["void"] for r in q2), "runs_in_those_two_conditions": sum(1 for r in q2 if "no data dictionary" in r["condition"] or "opaque" in r["condition"]),
    }
    q3 = [r for r in rows if r["question"] == "Q3"]
    so = [r for r in q3 if r["arm"] == "sonnet-5.6"]
    w = lambda r: 100 * r["score"]["all"]["wape"]
    e = lambda r: 100 * r["score"]["all"]["error"]
    out["Q3"] = {"sonnet_wape_min": min(map(w, so)), "sonnet_wape_max": max(map(w, so)), "sonnet_wape_median": st.median(map(w, so)),
                 "sonnet_error_min": min(map(e, so)), "sonnet_error_max": max(map(e, so))}
    tot = lambda r: r["score"]["all"]["true_units"] * (1 + r["score"]["all"]["error"])
    out["Q3"]["true_units_on_scored_days"] = so[0]["score"]["all"]["true_units"]
    out["Q3"]["sonnet_forecast_total_on_scored_days"] = [min(map(tot, so)), max(map(tot, so))]
    out["Q3"]["sonnet_minutes"] = [min(r["seconds"] for r in so) / 60, max(r["seconds"] for r in so) / 60]
    for r in q3:
        if r["arm"] != "sonnet-5.6":
            out["Q3"][f"{r['arm']} ({r['condition']})"] = {"wape": w(r), "error": e(r)}
    return out


def campaign(rows):
    out = {}
    packs = sorted({r["pack"] for r in rows})
    for p in packs:
        so1 = [r for r in rows if r["arm"] == "sonnet-5.6" and r["pack"] == p and r["question"] == "c1" and r["score"].get("error") is not None]
        so1n = [r for r in rows if r["arm"] == "sonnet-5.6" and r["pack"] == p and r["question"] == "c1"]
        so2 = [r for r in rows if r["arm"] == "sonnet-5.6" and r["pack"] == p and r["question"] == "c2" and r["score"].get("wrong") is not None]
        ax1 = [r for r in rows if r["arm"] == "axon" and r["pack"] == p and r["question"] == "c1"]
        ax2 = [r for r in rows if r["arm"] == "axon" and r["pack"] == p and r["question"] == "c2"]
        e = lambda rs: sorted(100 * r["score"]["error"] for r in rs)
        est = [r["score"]["net_est"] for r in ax1]
        out[p] = {
            "true_net_units": ax1[0]["score"]["net_true"],
            "sonnet_runs": len(so1n), "sonnet_runs_with_a_figure": len(so1), "sonnet_error_pct": e(so1),
            "sonnet_truth_inside_range": sum(bool(r["score"].get("truth_inside")) for r in so1),
            "sonnet_net_units": [min(r["score"]["net_est"] for r in so1), max(r["score"]["net_est"] for r in so1)], "axon_net_units": [min(est), max(est)],
            "sonnet_wrong_categories": sorted(r["score"]["wrong"] for r in so2), "categories": ax2[0]["score"]["categories"],
            "axon_error_pct": e(ax1), "axon_spread_between_trainings_pct": 100 * (max(est) - min(est)) / abs(st.mean(est)),
            "axon_truth_inside_range": sum(bool(r["score"]["truth_inside"]) for r in ax1), "axon_trainings": len(ax1),
            "axon_wrong_categories": sorted(r["score"]["wrong"] for r in ax2), "axon_confidence_flag": sorted({r["confidence_flag"] for r in ax1}),
        }
    return out


def decisions(sonnet, axon):
    """The 14 decisions: 7 questions on 2 test files each. axon gives one answer per file; Sonnet five."""
    out, runs = {}, {"axon_closer": 0, "sonnet_closer": 0, "sonnet_no_usable_answer": 0, "total": 0}
    for q in UNIT_QUESTIONS:
        for p in PACK_OF[q[0]]:
            a = next(r for r in axon if r["question"] == q and r["pack"] == p)
            ea = err(q, a["score"])
            rs = [r for r in sonnet if r["question"] == q and r["pack"] == p]
            es = [err(q, r["score"]) for r in rs]
            ok = [x for x in es if x is not None]
            cell = {"axon": ea, "sonnet_runs": sorted(ok), "sonnet_median": st.median(ok), "sonnet_min": min(ok), "sonnet_max": max(ok),
                    "sonnet_no_usable_answer": len(es) - len(ok), "sonnet_runs_closer_than_axon": sum(x < ea for x in ok),
                    "axon_closer_than_median": ea < st.median(ok), "axon_at_most_half_of_median": ea <= 0.5 * st.median(ok)}
            out[f"{q} {p}"] = cell
            runs["total"] += len(es)
            runs["axon_closer"] += sum(x > ea for x in ok)
            runs["sonnet_closer"] += sum(x < ea for x in ok)
            runs["sonnet_no_usable_answer"] += len(es) - len(ok)
    summary = {"decisions": len(out), "axon_closer_than_sonnet_median": sum(c["axon_closer_than_median"] for c in out.values()),
               "axon_at_most_half_of_sonnet_median": sum(c["axon_at_most_half_of_median"] for c in out.values()),
               "sonnet_median_closer": sorted(k for k, c in out.items() if not c["axon_closer_than_median"]), **{"runs_" + k: v for k, v in runs.items()}}
    summary["runs_axon_closer_or_sonnet_no_answer"] = runs["axon_closer"] + runs["sonnet_no_usable_answer"]
    summary["runs_axon_closer_or_sonnet_no_answer_pct"] = 100 * summary["runs_axon_closer_or_sonnet_no_answer"] / runs["total"]
    return out, summary


def list_f1(sc):
    """Precision, recall and F1 of an answer's winners list against the true winners (a further reading of the recorded lists)."""
    its, true = set(sc["its_list"]), set(sc["planted_winners"])
    hit = len(its & true)
    p, r = (hit / len(its) if its else 0.0), hit / len(true)
    return {"precision": p, "recall": r, "f1": 2 * p * r / (p + r) if p + r else 0.0}


def details(sonnet, axon):
    """The single runs the pages quote."""
    pick = lambda rows, q, p: [r for r in rows if r["question"] == q and r["pack"] == p]
    d = {}
    u1 = pick(sonnet, "u1", "rung3")
    worst = max((r for r in u1 if r["score"].get("answer")), key=lambda r: r["score"]["error"])
    d["u1 rung3, Sonnet's worst run"] = {"rep": worst["rep"], "error_pct": 100 * worst["score"]["error"], "range_holds_pct": 100 * worst["score"].get("range_holds", float("nan")),
                                         "implied_net_units": worst["score"]["implied_net_units"], "true_net_units": worst["score"]["true_net_units_on_these"],
                                         "implied_net_over_true_pct": 100 * (worst["score"]["implied_net_units"] / worst["score"]["true_net_units_on_these"] - 1)}
    a = pick(axon, "u1", "rung3")[0]["score"]
    d["u1 rung3, axon"] = {"error_pct": 100 * a["error"], "implied_net_units": a["implied_net_units"], "implied_net_over_true_pct": 100 * (a["implied_net_units"] / a["true_net_units_on_these"] - 1),
                           "error_if_campaign_assumed_to_change_nothing_pct": 100 * a["error_recorded_sales"]}
    for p in ("whatif-rung2", "whatif-rung3"):
        rs = [r["score"] for r in pick(sonnet, "w4", p) if r["score"].get("answer")]
        a = pick(axon, "w4", p)[0]["score"]
        d[f"w4 {p}"] = {"true_units": a["true"], "axon_units": a["est"], "axon_error_pct": 100 * a["error"],
                        "axon_stated_range": pick(axon, "w4", p)[0].get("stated_range"), "axon_truth_inside_range": bool(a.get("range_holds")), "sonnet_units": sorted(s["est"] for s in rs),
                        "sonnet_error_pct": sorted(100 * s["error"] for s in rs), "sonnet_truth_inside_range": sum(bool(s.get("range_holds")) for s in rs)}
        rs = [r["score"] for r in pick(sonnet, "w3", p) if r["score"].get("answer")]
        a = pick(axon, "w3", p)[0]["score"]
        d[f"w3 {p}"] = {"axon_true_change": a["change_true_under_its_list"], "axon_said": a["change_est"], "axon_sign_right": bool(a["change_sign_right"]),
                        "sonnet_true_change": [s["change_true_under_its_list"] for s in rs], "sonnet_said": [s.get("change_est") for s in rs],
                        "sonnet_sign_right": sum(bool(s.get("change_sign_right")) for s in rs), "sonnet_runs_whose_list_changes_nothing": sum(abs(s["change_true_under_its_list"]) < 1e-6 for s in rs),
                        "sonnet_categories_kept": [len(s["its_list"]) for s in rs], "axon_categories_kept": len(a["its_list"]),
                        "planted_winners": len(a["planted_winners"]), "axon_winners_found": len(set(a["its_list"]) & set(a["planted_winners"])),
                        "sonnet_winners_found": [len(set(s["its_list"]) & set(s["planted_winners"])) for s in rs],
                        "axon_total_sales_error_pct": 100 * a["total_error"], "sonnet_total_sales_error_pct": sorted(100 * s["total_error"] for s in rs),
                        "axon_list": list_f1(a), "sonnet_list_f1": sorted(list_f1(s)["f1"] for s in rs), "sonnet_list_f1_median": st.median(list_f1(s)["f1"] for s in rs),
                        "sonnet_list_precision": sorted(list_f1(s)["precision"] for s in rs), "sonnet_list_recall": sorted(list_f1(s)["recall"] for s in rs),
                        "sonnet_runs_with_higher_f1_than_axon": sum(list_f1(s)["f1"] > list_f1(a)["f1"] for s in rs),
                        "axon_list_against_true_winners_units": a["its_list_against_planted_winners_units"],
                        "sonnet_list_against_true_winners_units": sorted(s["its_list_against_planted_winners_units"] for s in rs)}
    for p in ("rung2", "rung3"):
        rs = [r["score"] for r in pick(sonnet, "u2", p) if r["score"].get("answer")]
        a = pick(axon, "u2", p)[0]["score"]
        d[f"u2 {p}"] = {"store_weeks": a["units"], "truly_hurt": a["truly_hurt"], "axon_named": a["named"], "axon_named_and_hurt": a["named_and_hurt"],
                        "sonnet_named": [s["named"] for s in rs], "sonnet_named_and_hurt": [s["named_and_hurt"] for s in rs]}
        rs = [r["score"] for r in pick(sonnet, "u4", p) if r["score"].get("answer")]
        a = pick(axon, "u4", p)[0]["score"]
        d[f"u4 {p}"] = {"stolen_share_true_pct": 100 * a["stolen_share_true"], "axon_stolen_share_pct": 100 * a["stolen_share_est"],
                        "sonnet_stolen_share_pct": sorted(100 * (s["stolen_share_est"] or 0) for s in rs)}
        rs = [r["score"] for r in pick(sonnet, "u3", p) if r["score"].get("answer")]
        a = pick(axon, "u3", p)[0]["score"]
        d[f"u3 {p}"] = {"categories": a["answered"], "axon_wrong_class": a["wrong_class"], "sonnet_wrong_class": sorted(s["wrong_class"] for s in rs)}
    w2 = {p: sorted(1 + r["score"]["error"] for r in sonnet if r["question"] == "w2" and r["pack"] == p and r["score"].get("answer")) for p in ("whatif-rung2", "whatif-rung3")}
    d["w2 (not comparable), Sonnet's figure over the planted one"] = w2
    return d


def flat(x, pre=""):
    if isinstance(x, dict):
        for k, v in x.items():
            yield from flat(v, f"{pre}{k} / ")
    elif isinstance(x, list):
        for i, v in enumerate(x):
            yield from flat(v, f"{pre}{i} / ")
    else:
        yield pre[:-3], x


def show(title, d):
    print(f"\n== {title}")
    for k, v in flat(d):
        print(f"  {k}: {round(v, 4) if isinstance(v, float) else v}")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--files", default=".")
    ap.add_argument("--expected")
    ap.add_argument("--write")
    a = ap.parse_args()
    sonnet, axon = load(a.files, "scores_unit_sonnet.json"), load(a.files, "scores_unit_axon.json")
    cells, summary = decisions(sonnet, axon)
    out = {"level 1 (seeing)": level1(load(a.files, "scores.json")), "level 2 (campaign lift c1, c2)": campaign(load(a.files, "scores_promo.json")),
           "levels 2 and 3 (the 14 decisions)": cells, "summary of the 14 decisions": summary, "single runs quoted": details(sonnet, axon),
           "hidden factors' combined pull, as axon estimated it from each file (1.00: none)":
               {p: next(r["hidden_factors_pull_estimated"] for r in axon if r["pack"] == p) for p in ("rung2", "rung3", "whatif-rung2", "whatif-rung3")}}
    for k, v in out.items():
        show(k, v)
    if a.write:
        with open(a.write, "w") as f:
            json.dump(out, f, indent=1)
            f.write("\n")
    if a.expected:
        with open(a.expected) as f:
            exp = dict(flat(json.load(f)))
        got = dict(flat(json.loads(json.dumps(out))))
        worst, missing = 0.0, sorted(set(exp) ^ set(got))
        for k in set(exp) & set(got):
            if isinstance(exp[k], (int, float)) and not isinstance(exp[k], bool) and isinstance(got[k], (int, float)):
                worst = max(worst, abs(exp[k] - got[k]))
            elif exp[k] != got[k]:
                missing.append(k)
        print(f"\nfigures compared: {len(set(exp) & set(got))}; largest difference from expected: {worst:.2e}; not matching: {missing or 'none'}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
