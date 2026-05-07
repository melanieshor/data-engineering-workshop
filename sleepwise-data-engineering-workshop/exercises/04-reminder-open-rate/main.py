from pathlib import Path
import pandas as pd

DATA_DIR = Path(__file__).parent / "data"
OUTPUT_DIR = Path(__file__).parent / "output"
OUTPUT_DIR.mkdir(exist_ok=True)


def main():
    # TODO: Load reminder_events.csv

    # TODO: Deduplicate by event_id

    # TODO: Calculate open rate by device_type

    # TODO: Calculate open rate by hour

    # TODO: Save outputs
    print("TODO: implement exercise 04")

if __name__ == "__main__":
    main()
