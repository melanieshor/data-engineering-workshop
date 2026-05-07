from pathlib import Path
import pandas as pd

DATA_DIR = Path(__file__).parent / "data"
OUTPUT_DIR = Path(__file__).parent / "output"
OUTPUT_DIR.mkdir(exist_ok=True)


def main():
    # TODO: Load raw sleep logs
    sleep_logs = None

    # TODO: Convert sleep_start and sleep_end to datetime

    # TODO: Clean invalid records

    # TODO: Add sleep_duration_hours

    # TODO: Save clean data to output/clean_sleep_logs.csv
    print("TODO: implement exercise 01")

if __name__ == "__main__":
    main()
