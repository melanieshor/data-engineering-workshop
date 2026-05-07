from pathlib import Path
import pandas as pd

DATA_DIR = Path(__file__).parent / "data"
OUTPUT_DIR = Path(__file__).parent / "output"
OUTPUT_DIR.mkdir(exist_ok=True)


def main():
    # TODO: Load users.csv and clean_sleep_logs.csv

    # TODO: Generate dates from 2024-05-01 to 2024-05-05

    # TODO: Create one row per user per day

    # TODO: Join with sleep logs

    # TODO: Create did_sleep and skipped_sleep_log

    # TODO: Save output/user_daily_sleep.csv
    print("TODO: implement exercise 02")

if __name__ == "__main__":
    main()
