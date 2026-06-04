from itertools import combinations

import pandas as pd
from scipy.stats import ttest_rel


alpha = 0.05


fold_scores = pd.concat([
    pd.read_csv("results/experiment1/experiment_1_fold_scores.csv"),
    pd.read_csv("results/experiment2/window_3/experiment_2_fold_scores_window_3.csv"),
    pd.read_csv("results/experiment2/window_5/experiment_2_fold_scores_window_5.csv"),
    pd.read_csv("results/experiment2/window_10/experiment_2_fold_scores_window_10.csv"),
    pd.read_csv("results/experiment3/experiment_3_fold_scores.csv"),
], ignore_index=True)


def group_values_to_dict(group_cols, group_values):
    if len(group_cols) == 1:
        group_values = (group_values,)

    return dict(zip(group_cols, group_values))


def paired_t_tests(data, group_cols, variant_col):
    rows = []

    for group_values, group_df in data.groupby(group_cols, dropna=False):
        variants = sorted(group_df[variant_col].dropna().unique())

        for variant_a, variant_b in combinations(variants, 2):
            scores_a = group_df[group_df[variant_col] == variant_a][["fold_id", "macro_f1"]]
            scores_b = group_df[group_df[variant_col] == variant_b][["fold_id", "macro_f1"]]

            paired_scores = scores_a.merge(
                scores_b,
                on="fold_id",
                suffixes=("_a", "_b"),
            )

            t_stat, p_value = ttest_rel(
                paired_scores["macro_f1_a"],
                paired_scores["macro_f1_b"],
            )

            mean_a = paired_scores["macro_f1_a"].mean()
            mean_b = paired_scores["macro_f1_b"].mean()

            rows.append({
                **group_values_to_dict(group_cols, group_values),
                "variant_column": variant_col,
                "variant_a": variant_a,
                "variant_b": variant_b,
                "n_pairs": len(paired_scores),
                "mean_a": mean_a,
                "mean_b": mean_b,
                "mean_diff_a_minus_b": mean_a - mean_b,
                "t_stat": t_stat,
                "p_value": p_value,
                "significant": p_value < alpha,
                "alpha": alpha,
            })

    return pd.DataFrame(rows)


model_tests = paired_t_tests(
    fold_scores,
    ["experiment", "form_window", "h2h_window"],
    "model",
)

ex2_form_window_tests = paired_t_tests(
    fold_scores[fold_scores["experiment"] == "ex2"],
    ["experiment", "model"],
    "form_window",
)

ex3_h2h_window_tests = paired_t_tests(
    fold_scores[fold_scores["experiment"] == "ex3"],
    ["experiment", "form_window", "model"],
    "h2h_window",
)


model_tests.to_csv("results/statistical_tests/macro_f1_models.csv", index=False)
ex2_form_window_tests.to_csv("results/statistical_tests/macro_f1_ex2_form_windows.csv", index=False)
ex3_h2h_window_tests.to_csv("results/statistical_tests/macro_f1_ex3_h2h_windows.csv", index=False)

print("Zapisano: results/statistical_tests/macro_f1_models.csv")
print("Zapisano: results/statistical_tests/macro_f1_ex2_form_windows.csv")
print("Zapisano: results/statistical_tests/macro_f1_ex3_h2h_windows.csv")
