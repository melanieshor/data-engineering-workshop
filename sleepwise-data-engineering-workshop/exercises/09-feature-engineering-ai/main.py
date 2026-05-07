from pathlib import Path
import pandas as pd

DATA_DIR = Path(__file__).parent / "data"
OUTPUT_DIR = Path(__file__).parent / "output"
OUTPUT_DIR.mkdir(exist_ok=True)


TODAY = pd.Timestamp("2024-05-08")

def main():
    # TODO: Load data
    # TODO: Create avg_sleep_7d and skipped_days_7d
    # TODO: Create reminder_open_rate_7d
    # TODO: Create days_since_last_session
    # TODO: Join into one feature table
    # TODO: Save output/user_ai_features.csv
    print("TODO: implement exercise 09")

if __name__ == "__main__":
    main()
