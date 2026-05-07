from pathlib import Path
import pandas as pd

DATA_DIR = Path(__file__).parent / "data"
OUTPUT_DIR = Path(__file__).parent / "output"
OUTPUT_DIR.mkdir(exist_ok=True)


def main():
    # TODO: Load user_daily_sleep.csv

    # TODO: Find consecutive skipped nights per user

    # TODO: Save output/skipped_3_nights.csv
    print("TODO: implement exercise 03")

if __name__ == "__main__":
    main()
