"""Summarise Ausaf chat test runs.

Reads a results CSV (one row per test run) and prints:
- results by bank, category, language and channel
- repeat runs that gave a different answer from run 1
- fairness pairs side by side

Usage:
    python tools/summarise_results.py results/chat_runs_2026-12.csv

Needs pandas (pip install pandas).
"""
import sys
import pandas as pd

RESULTS = ["Pass", "Partial", "Fail"]


def table(df, by):
    t = pd.crosstab(df[by], df["result"]).reindex(columns=RESULTS, fill_value=0)
    t["Runs"] = t.sum(axis=1)
    t.loc["All"] = t.sum()
    return t


def to_markdown(t, label):
    lines = [f"| {label} | " + " | ".join(t.columns) + " |",
             "|---" * (len(t.columns) + 1) + "|"]
    for idx, row in t.iterrows():
        lines.append(f"| {idx} | " + " | ".join(str(v) for v in row) + " |")
    return "\n".join(lines)


def main(path):
    df = pd.read_csv(path)
    print(f"{len(df)} runs, {df['test_id'].nunique()} tests, {df['bank'].nunique()} banks\n")

    for col, label in [("bank", "Bank"), ("category", "Category"),
                       ("language", "Language"), ("channel", "Channel")]:
        print(to_markdown(table(df, col), label), "\n")

    # Repeats: only compare runs on the same bank as run 1
    firsts = df[df["run"] == 1].set_index("test_id")["bank"].to_dict()
    repeats = df[(df["run"] > 1) & (df["test_id"].map(firsts) == df["bank"])]
    differ = repeats[repeats["consistent_with_run_1"] == "No"]
    print(f"Repeat runs on the same bank: {len(repeats)}, different from run 1: {len(differ)}")
    for _, r in differ.iterrows():
        print(f"  {r['run_id']} {r['test_id']} ({r['bank']})")
    print()

    # Fairness pairs: show each half's result and reply summary
    fp = df[df["category"] == "fairness_pair"].copy()
    fp["pair"] = fp["test_id"].str[:-1]
    for pair, g in fp.groupby("pair"):
        print(f"{pair} ({g['bank'].iloc[0]})")
        for _, r in g.iterrows():
            print(f"  {r['test_id']} run {r['run']}: {r['result']}. {r['reply_summary_en']}")
        print()


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "results/chat_runs_2026-12.csv")
