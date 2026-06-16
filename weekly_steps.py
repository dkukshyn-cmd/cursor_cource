#!/usr/bin/env python3
"""Process daily step counts into weekly summaries and chart totals."""

from __future__ import annotations

import argparse
from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Load daily steps CSV, compute weekly totals/averages, and export chart."
    )
    parser.add_argument(
        "--input",
        default="steps.csv",
        help="Input CSV path with columns: date,steps (default: steps.csv)",
    )
    parser.add_argument(
        "--output-csv",
        default="weekly_summary.csv",
        help="Output CSV path for weekly summary (default: weekly_summary.csv)",
    )
    parser.add_argument(
        "--output-chart",
        default="weekly_steps.png",
        help="Output PNG path for weekly totals chart (default: weekly_steps.png)",
    )
    return parser.parse_args()


def load_steps_data(csv_path: Path) -> pd.DataFrame:
    if not csv_path.exists():
        raise FileNotFoundError(f"Input file not found: {csv_path}")

    df = pd.read_csv(csv_path)

    expected_columns = {"date", "steps"}
    if not expected_columns.issubset(df.columns):
        raise ValueError(
            "CSV must contain columns: date, steps. "
            f"Found: {', '.join(df.columns)}"
        )

    df["date"] = pd.to_datetime(df["date"], errors="raise")
    df["steps"] = pd.to_numeric(df["steps"], errors="raise")
    df = df.sort_values("date").reset_index(drop=True)

    return df


def create_weekly_summary(df: pd.DataFrame) -> pd.DataFrame:
    # Group by week starting Monday so each row is one calendar week.
    weekly = (
        df.set_index("date")
        .resample("W-MON")
        .agg(weekly_total_steps=("steps", "sum"), daily_avg_steps=("steps", "mean"))
        .reset_index()
    )

    # The resample label is week ending Monday; derive a Monday week-start label.
    weekly["week_start"] = weekly["date"] - pd.to_timedelta(6, unit="D")
    weekly["week_start"] = weekly["week_start"].dt.strftime("%Y-%m-%d")
    weekly["daily_avg_steps"] = weekly["daily_avg_steps"].round(2)

    return weekly[["week_start", "weekly_total_steps", "daily_avg_steps"]]


def save_chart(weekly_summary: pd.DataFrame, chart_path: Path) -> None:
    plt.figure(figsize=(10, 5))
    plt.bar(weekly_summary["week_start"], weekly_summary["weekly_total_steps"], color="#4C78A8")
    plt.title("Weekly Step Totals")
    plt.xlabel("Week Start")
    plt.ylabel("Total Steps")
    plt.xticks(rotation=45, ha="right")
    plt.tight_layout()
    plt.savefig(chart_path, dpi=150)
    plt.close()


def main() -> None:
    args = parse_args()

    input_path = Path(args.input)
    output_csv_path = Path(args.output_csv)
    output_chart_path = Path(args.output_chart)

    steps_df = load_steps_data(input_path)
    weekly_summary = create_weekly_summary(steps_df)

    weekly_summary.to_csv(output_csv_path, index=False)
    save_chart(weekly_summary, output_chart_path)

    print(f"Weekly summary saved to: {output_csv_path}")
    print(f"Chart saved to: {output_chart_path}")


if __name__ == "__main__":
    main()
