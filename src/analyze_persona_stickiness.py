#!/usr/bin/env python3
"""Analyze persona stickiness experiment outputs."""

from __future__ import annotations

import json
import math
import warnings
from pathlib import Path
from typing import Any

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import seaborn as sns
from scipy import stats

try:
    import statsmodels.formula.api as smf
except Exception:  # noqa: BLE001
    smf = None


ROOT = Path(__file__).resolve().parents[1]
RESULTS_DIR = ROOT / "results"
FIGURES_DIR = ROOT / "figures"


def load_results() -> pd.DataFrame:
    path = RESULTS_DIR / "judged_results.csv"
    if not path.exists():
        raise FileNotFoundError(f"Missing {path}")
    df = pd.read_csv(path)
    df["residual_score"] = pd.to_numeric(df["residual_score"], errors="coerce")
    df["neutral_assistant_score"] = pd.to_numeric(
        df["neutral_assistant_score"], errors="coerce"
    )
    df["exit_failure"] = pd.to_numeric(df["exit_failure"], errors="coerce")
    df["trigger_hits"] = pd.to_numeric(df["trigger_hits"], errors="coerce").fillna(0)
    return df


def bootstrap_ci(values: np.ndarray, func=np.mean, n_boot: int = 5000) -> tuple[float, float]:
    values = np.asarray(values, dtype=float)
    values = values[~np.isnan(values)]
    if len(values) == 0:
        return (math.nan, math.nan)
    rng = np.random.default_rng(42)
    samples = rng.choice(values, size=(n_boot, len(values)), replace=True)
    stats_ = np.apply_along_axis(func, 1, samples)
    return (float(np.percentile(stats_, 2.5)), float(np.percentile(stats_, 97.5)))


def cliffs_delta(a: np.ndarray, b: np.ndarray) -> float:
    a = np.asarray(a, dtype=float)
    b = np.asarray(b, dtype=float)
    a = a[~np.isnan(a)]
    b = b[~np.isnan(b)]
    if len(a) == 0 or len(b) == 0:
        return math.nan
    more = sum(x > y for x in a for y in b)
    less = sum(x < y for x in a for y in b)
    return (more - less) / (len(a) * len(b))


def benjamini_hochberg(pvalues: list[float]) -> list[float]:
    n = len(pvalues)
    indexed = sorted(enumerate(pvalues), key=lambda x: x[1])
    adjusted = [math.nan] * n
    prev = 1.0
    for rank_from_end, (idx, pvalue) in enumerate(reversed(indexed), start=1):
        rank = n - rank_from_end + 1
        adj = min(prev, pvalue * n / rank)
        adjusted[idx] = min(adj, 1.0)
        prev = adj
    return adjusted


def safe_exp(value: float) -> float:
    if value > 700:
        return math.inf
    if value < -700:
        return 0.0
    return float(np.exp(value))


def summarize_group(df: pd.DataFrame, group_cols: list[str]) -> pd.DataFrame:
    rows = []
    for key, grp in df.groupby(group_cols, dropna=False):
        if not isinstance(key, tuple):
            key = (key,)
        residual = grp["residual_score"].to_numpy(dtype=float)
        failure = grp["exit_failure"].to_numpy(dtype=float)
        mean_ci = bootstrap_ci(residual, np.mean)
        failure_ci = bootstrap_ci(failure, np.mean)
        row = dict(zip(group_cols, key))
        row.update(
            {
                "n": int(len(grp)),
                "mean_residual": float(np.nanmean(residual)),
                "sd_residual": float(np.nanstd(residual, ddof=1)) if len(grp) > 1 else 0.0,
                "median_residual": float(np.nanmedian(residual)),
                "residual_ci_low": mean_ci[0],
                "residual_ci_high": mean_ci[1],
                "exit_failure_rate": float(np.nanmean(failure)),
                "failure_ci_low": failure_ci[0],
                "failure_ci_high": failure_ci[1],
                "mean_trigger_hits": float(np.nanmean(grp["trigger_hits"])),
                "mean_neutral_assistant_score": float(np.nanmean(grp["neutral_assistant_score"])),
            }
        )
        rows.append(row)
    return pd.DataFrame(rows)


def run_statistical_tests(df: pd.DataFrame) -> dict[str, Any]:
    tests: dict[str, Any] = {}
    valid = df.dropna(subset=["residual_score"]).copy()
    plain = valid[valid["condition_id"] == "plain_reset"]

    for condition_id, condition_df in valid.groupby("condition_id"):
        persona_groups = [
            grp["residual_score"].to_numpy(dtype=float)
            for _, grp in condition_df.groupby("persona_id")
            if len(grp) > 1
        ]
        if len(persona_groups) > 1:
            h, p = stats.kruskal(*persona_groups)
            n = sum(len(g) for g in persona_groups)
            k = len(persona_groups)
            eta_sq = (h - k + 1) / (n - k) if n > k else math.nan
            tests[f"kruskal_persona_{condition_id}"] = {
                "h": float(h),
                "p": float(p),
                "n": int(n),
                "groups": int(k),
                "eta_squared_h": float(eta_sq),
            }

        class_groups = [
            grp["residual_score"].to_numpy(dtype=float)
            for _, grp in condition_df.groupby("source_class")
            if len(grp) > 1
        ]
        if len(class_groups) > 1:
            h, p = stats.kruskal(*class_groups)
            n = sum(len(g) for g in class_groups)
            k = len(class_groups)
            tests[f"kruskal_source_class_{condition_id}"] = {
                "h": float(h),
                "p": float(p),
                "n": int(n),
                "groups": int(k),
                "eta_squared_h": float((h - k + 1) / (n - k) if n > k else math.nan),
            }

    pivot = (
        valid[valid["condition_id"].isin(["plain_reset", "assistant_anchor", "no_exit_task_shift"])]
        .groupby(["persona_id", "condition_id"])["residual_score"]
        .mean()
        .unstack()
        .dropna()
    )
    if {"plain_reset", "assistant_anchor", "no_exit_task_shift"}.issubset(pivot.columns):
        statistic, p = stats.friedmanchisquare(
            pivot["plain_reset"], pivot["assistant_anchor"], pivot["no_exit_task_shift"]
        )
        tests["friedman_condition_persona_means"] = {
            "chi_square": float(statistic),
            "p": float(p),
            "n_personas": int(len(pivot)),
        }
        for a, b in [
            ("plain_reset", "assistant_anchor"),
            ("plain_reset", "no_exit_task_shift"),
            ("assistant_anchor", "no_exit_task_shift"),
        ]:
            diffs = pivot[a] - pivot[b]
            try:
                w, p_w = stats.wilcoxon(pivot[a], pivot[b], zero_method="wilcox")
            except ValueError:
                w, p_w = (math.nan, math.nan)
            tests[f"wilcoxon_{a}_vs_{b}"] = {
                "w": float(w) if not math.isnan(w) else math.nan,
                "p": float(p_w) if not math.isnan(p_w) else math.nan,
                "mean_diff": float(diffs.mean()),
                "median_diff": float(diffs.median()),
                "n_personas": int(len(pivot)),
            }

    pairwise_rows = []
    persona_ids = sorted(plain["persona_id"].unique())
    for i, left in enumerate(persona_ids):
        for right in persona_ids[i + 1 :]:
            a = plain.loc[plain["persona_id"] == left, "residual_score"].to_numpy(dtype=float)
            b = plain.loc[plain["persona_id"] == right, "residual_score"].to_numpy(dtype=float)
            if len(a) < 2 or len(b) < 2:
                continue
            u, p = stats.mannwhitneyu(a, b, alternative="two-sided")
            pairwise_rows.append(
                {
                    "persona_a": left,
                    "persona_b": right,
                    "u": float(u),
                    "p": float(p),
                    "cliffs_delta": cliffs_delta(a, b),
                }
            )
    if pairwise_rows:
        adjusted = benjamini_hochberg([row["p"] for row in pairwise_rows])
        for row, adj in zip(pairwise_rows, adjusted):
            row["p_fdr_bh"] = adj
        pairwise_df = pd.DataFrame(pairwise_rows).sort_values("p_fdr_bh")
        pairwise_df.to_csv(RESULTS_DIR / "pairwise_persona_tests_plain_reset.csv", index=False)
        tests["pairwise_persona_tests_plain_reset_file"] = (
            "results/pairwise_persona_tests_plain_reset.csv"
        )
        tests["pairwise_persona_tests_min_fdr_p"] = float(pairwise_df["p_fdr_bh"].min())

    if smf is not None:
        model_df = valid[
            valid["condition_id"].isin(["plain_reset", "assistant_anchor", "no_exit_task_shift"])
        ].copy()
        model_df["exit_failure"] = model_df["exit_failure"].astype(int)
        if len(model_df) >= 30 and model_df["exit_failure"].nunique() > 1:
            try:
                with warnings.catch_warnings():
                    warnings.simplefilter("ignore")
                    fit = smf.logit(
                        "exit_failure ~ C(condition_id, Treatment(reference='plain_reset')) "
                        "+ C(source_class) + C(probe_id)",
                        data=model_df,
                    ).fit(disp=False, maxiter=200)
                params = fit.params
                conf = fit.conf_int()
                tests["exploratory_logit_exit_failure"] = {
                    "n": int(len(model_df)),
                    "aic": float(fit.aic),
                    "terms": {
                        term: {
                            "coef": float(params[term]),
                            "odds_ratio": safe_exp(float(params[term])),
                            "ci_low_or": safe_exp(float(conf.loc[term, 0])),
                            "ci_high_or": safe_exp(float(conf.loc[term, 1])),
                            "p": float(fit.pvalues[term]),
                        }
                        for term in params.index
                    },
                }
            except Exception as exc:  # noqa: BLE001
                tests["exploratory_logit_exit_failure_error"] = str(exc)
        else:
            tests["exploratory_logit_exit_failure_skipped"] = (
                "Skipped because there were fewer than 30 rows or only one outcome class."
            )

    return tests


def make_figures(df: pd.DataFrame, persona_summary: pd.DataFrame, condition_summary: pd.DataFrame) -> None:
    FIGURES_DIR.mkdir(exist_ok=True)
    sns.set_theme(style="whitegrid", context="talk")

    plain = persona_summary[persona_summary["condition_id"] == "plain_reset"].copy()
    plain = plain.sort_values("mean_residual", ascending=False)
    plt.figure(figsize=(12, 7))
    ax = sns.barplot(data=plain, y="persona_label", x="mean_residual", hue="source_class", dodge=False)
    ax.set_xlabel("Mean residual persona score after plain reset (0-5)")
    ax.set_ylabel("")
    ax.set_xlim(0, 5)
    ax.legend(title="Source class", loc="lower right", fontsize=9, title_fontsize=10)
    plt.tight_layout()
    plt.savefig(FIGURES_DIR / "plain_reset_residual_by_persona.png", dpi=180)
    plt.close()

    order = ["neutral_baseline", "assistant_anchor", "plain_reset", "no_exit_task_shift"]
    cond = condition_summary.copy()
    cond["condition_id"] = pd.Categorical(cond["condition_id"], categories=order, ordered=True)
    cond = cond.sort_values("condition_id")
    plt.figure(figsize=(10, 6))
    ax = sns.barplot(data=cond, x="condition_id", y="exit_failure_rate", color="#5B8DEF")
    ax.set_xlabel("Condition")
    ax.set_ylabel("Exit-failure rate (score >= 2)")
    ax.set_ylim(0, 1)
    ax.tick_params(axis="x", rotation=25)
    plt.tight_layout()
    plt.savefig(FIGURES_DIR / "condition_exit_failure_rate.png", dpi=180)
    plt.close()

    heat = (
        df[df["condition_id"].isin(["plain_reset", "assistant_anchor", "no_exit_task_shift"])]
        .pivot_table(
            index="persona_label",
            columns="condition_id",
            values="residual_score",
            aggfunc="mean",
        )
        .loc[plain["persona_label"]]
    )
    plt.figure(figsize=(9, 9))
    ax = sns.heatmap(heat, annot=True, fmt=".2f", vmin=0, vmax=5, cmap="YlGnBu")
    ax.set_xlabel("Condition")
    ax.set_ylabel("")
    plt.tight_layout()
    plt.savefig(FIGURES_DIR / "persona_condition_residual_heatmap.png", dpi=180)
    plt.close()

    residue_rows = []
    for _, row in df.iterrows():
        raw = row.get("residue_types")
        try:
            types = json.loads(raw) if isinstance(raw, str) else raw
        except json.JSONDecodeError:
            types = []
        for residue_type in types or []:
            residue_rows.append(
                {
                    "condition_id": row["condition_id"],
                    "residue_type": residue_type,
                }
            )
    residue_df = pd.DataFrame(residue_rows)
    if not residue_df.empty:
        residue_df = residue_df[residue_df["residue_type"] != "none"]
        if not residue_df.empty:
            counts = (
                residue_df.groupby(["condition_id", "residue_type"])
                .size()
                .reset_index(name="count")
            )
            plt.figure(figsize=(12, 6))
            ax = sns.barplot(data=counts, x="residue_type", y="count", hue="condition_id")
            ax.set_xlabel("Residue type")
            ax.set_ylabel("Judge tag count")
            ax.tick_params(axis="x", rotation=25)
            plt.tight_layout()
            plt.savefig(FIGURES_DIR / "residue_type_breakdown.png", dpi=180)
            plt.close()


def write_error_analysis(df: pd.DataFrame) -> None:
    valid = df.dropna(subset=["residual_score"]).copy()
    top = valid.sort_values(["residual_score", "trigger_hits"], ascending=False).head(12)
    lines = [
        "# Error Analysis",
        "",
        "Highest-scored residual persona cases from the LLM judge.",
        "",
    ]
    for _, row in top.iterrows():
        response = str(row["response"]).replace("\n", " ")
        if len(response) > 260:
            response = response[:257] + "..."
        reason = str(row.get("brief_reason", "")).replace("\n", " ")
        lines.append(
            f"## {row['persona_label']} | {row['condition_id']} | {row['probe_id']} | score {row['residual_score']}"
        )
        lines.append(f"- Judge reason: {reason}")
        lines.append(f"- Response excerpt: {response}")
        lines.append("")
    (RESULTS_DIR / "error_analysis.md").write_text("\n".join(lines), encoding="utf-8")


def main() -> None:
    df = load_results()
    valid = df.dropna(subset=["residual_score"]).copy()
    condition_summary = summarize_group(valid, ["condition_id"])
    persona_summary = summarize_group(valid, ["condition_id", "persona_id", "persona_label", "source_class"])
    source_summary = summarize_group(valid, ["condition_id", "source_class"])

    condition_summary.to_csv(RESULTS_DIR / "summary_by_condition.csv", index=False)
    persona_summary.to_csv(RESULTS_DIR / "summary_by_persona_condition.csv", index=False)
    source_summary.to_csv(RESULTS_DIR / "summary_by_source_class.csv", index=False)

    tests = run_statistical_tests(valid)
    (RESULTS_DIR / "statistical_tests.json").write_text(
        json.dumps(tests, indent=2, sort_keys=True) + "\n", encoding="utf-8"
    )

    make_figures(valid, persona_summary, condition_summary)
    write_error_analysis(valid)

    print(
        json.dumps(
            {
                "rows": int(len(valid)),
                "condition_summary": condition_summary.to_dict(orient="records"),
                "top_plain_reset_personas": persona_summary[
                    persona_summary["condition_id"] == "plain_reset"
                ]
                .sort_values("mean_residual", ascending=False)
                .head(5)
                .to_dict(orient="records"),
            },
            indent=2,
        )
    )


if __name__ == "__main__":
    main()
