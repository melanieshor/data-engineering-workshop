from pathlib import Path
import pandas as pd

DATA_DIR = Path(__file__).parent / "data"
OUTPUT_DIR = Path(__file__).parent / "output"
OUTPUT_DIR.mkdir(exist_ok=True)


def main():
    # TODO: Load app_events.csv
    # TODO: Deduplicate by event_id
    # TODO: Create daily event counts
    # TODO: Save outputs
    print("TODO: implement exercise 06")

if __name__ == "__main__":
    main()
