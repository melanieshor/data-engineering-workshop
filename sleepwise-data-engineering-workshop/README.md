# SleepWise Data Engineering Workshop

Welcome! In this repo, you are the first data engineering team at **SleepWise**, a fictional sleep/wellness app.

Your job is to turn messy app data into clean analytical tables that product, BI, and AI teams can use.

## What you will practice

- Loading raw CSV / JSON data
- Cleaning timestamps and invalid records
- Deduplicating events
- Building ETL-style transformations
- Creating modeled analytical tables
- Handling late events and schema drift
- Creating AI-ready feature tables
- Writing basic data quality tests

## How to run

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

Then go into any exercise folder:

```bash
cd exercises/01-raw-app-data-clean-table
python main.py
```

Each exercise has:
- `README.md` — story and instructions
- `data/` — small fake dataset
- `main.py` — starter code with TODOs
- `solution/solution.py` — one possible solution

## Suggested order

Do the exercises in order from 01 to 10. For a 1-hour workshop, do exercises 01, 02, 03, and 09.

All data is fake and synthetic.
