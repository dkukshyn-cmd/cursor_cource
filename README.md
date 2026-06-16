# Weekly Steps Analyzer

This project reads daily step counts from a CSV file, calculates weekly totals and average daily steps, exports a weekly summary CSV, and saves a bar chart of weekly totals.

## Files

- `weekly_steps.py` - Main script
- `steps.csv` - Sample input data (4 weeks)
- `requirements.txt` - Python dependencies

## Setup

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

## Run

```bash
python3 weekly_steps.py --input steps.csv --output-csv weekly_summary.csv --output-chart weekly_steps.png
```

If you omit arguments, these same default filenames are used.

## Input Format

The input CSV must include:

- `date` in `YYYY-MM-DD` format
- `steps` as a numeric value

Example:

```csv
date,steps
2026-05-18,7540
```

## Output

- `weekly_summary.csv` with columns:
  - `week_start`
  - `weekly_total_steps`
  - `daily_avg_steps`
- `weekly_steps.png` bar chart image
