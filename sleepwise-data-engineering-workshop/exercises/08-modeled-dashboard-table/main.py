from pathlib import Path
import pandas as pd

DATA_DIR = Path(__file__).parent / "data"
OUTPUT_DIR = Path(__file__).parent / "output"
OUTPUT_DIR.mkdir(exist_ok=True)


def main():
    # TODO: Load all source files
    # TODO: Aggregate sessions per user
    # TODO: Aggregate reminders per user
    # TODO: Aggregate sleep metrics per user
    # TODO: Join everything into user_engagement_summary
    # TODO: Save output
    print("TODO: implement exercise 08")

if __name__ == "__main__":
    main()
