from pathlib import Path
import pandas as pd

DATA_DIR = Path(__file__).parent / "data"
OUTPUT_DIR = Path(__file__).parent / "output"
OUTPUT_DIR.mkdir(exist_ok=True)


def main():
    # TODO: Load user_daily_sleep_before.csv
    # TODO: Load late_wearable_sync.csv
    # TODO: Convert late events into sleep_date and duration
    # TODO: Update the existing modeled table
    # TODO: Save output/user_daily_sleep_after_backfill.csv
    print("TODO: implement exercise 05")

if __name__ == "__main__":
    main()
