from pathlib import Path
import pandas as pd

BASE_DIR = Path(__file__).resolve().parent.parent

DATA_DIR = BASE_DIR / "data"
OUTPUT_DIR = BASE_DIR / "output"
OUTPUT_DIR.mkdir(exist_ok=True)


def main():
    sleep_logs = pd.read_csv(DATA_DIR / "sleep_logs.csv")
    sleep_logs["user_id"] = pd.to_numeric(sleep_logs["user_id"], errors="coerce")
    sleep_logs["sleep_start"] = pd.to_datetime(sleep_logs["sleep_start"], errors="coerce")
    sleep_logs["sleep_end"] = pd.to_datetime(sleep_logs["sleep_end"], errors="coerce")
    sleep_logs["sleep_duration_hours"] = (sleep_logs["sleep_end"] - sleep_logs["sleep_start"]).dt.total_seconds() / 3600
    valid = (
        sleep_logs["user_id"].notna()
        & sleep_logs["sleep_start"].notna()
        & sleep_logs["sleep_end"].notna()
        & (sleep_logs["sleep_duration_hours"] > 0)
        & (sleep_logs["sleep_duration_hours"] <= 16)
    )
    clean = sleep_logs.loc[valid].copy()
    rejected = sleep_logs.loc[~valid].copy()
    clean["user_id"] = clean["user_id"].astype(int)
    clean.to_csv(OUTPUT_DIR / "clean_sleep_logs.csv", index=False)
    rejected.to_csv(OUTPUT_DIR / "rejected_sleep_logs.csv", index=False)
    print(clean)

if __name__ == "__main__":
    main()
