from pathlib import Path
import pandas as pd

DATA_DIR = Path(__file__).parent / "data"
OUTPUT_DIR = Path(__file__).parent / "output"
OUTPUT_DIR.mkdir(exist_ok=True)


def main():
    # TODO: Load sleep_events.jsonl
    # TODO: Normalize sleep_minutes and sleep_duration_minutes into one column
    # TODO: Save output/normalized_sleep_events.csv
    print("TODO: implement exercise 07")

if __name__ == "__main__":
    main()
