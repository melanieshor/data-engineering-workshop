from pathlib import Path
import pandas as pd

DATA_DIR = Path(__file__).parent / "data"
OUTPUT_DIR = Path(__file__).parent / "output"
OUTPUT_DIR.mkdir(exist_ok=True)


REQUIRED_COLUMNS = ["user_id", "sleep_date", "did_sleep", "sleep_duration_hours", "skipped_sleep_log"]

def main():
    # TODO: Load user_daily_sleep.csv
    # TODO: Check required columns
    # TODO: Check null user_id
    # TODO: Check duplicate user/date rows
    # TODO: Check duration range
    # TODO: Save failed rows if any
    print("TODO: implement exercise 10")

if __name__ == "__main__":
    main()
