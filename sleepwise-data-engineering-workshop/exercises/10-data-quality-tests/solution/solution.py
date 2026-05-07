from pathlib import Path
import pandas as pd

BASE_DIR = Path(__file__).resolve().parent.parent

DATA_DIR = BASE_DIR / "data"
OUTPUT_DIR = BASE_DIR / "output"
OUTPUT_DIR.mkdir(exist_ok=True)


REQUIRED_COLUMNS = ["user_id", "sleep_date", "did_sleep", "sleep_duration_hours", "skipped_sleep_log"]

def main():
    df = pd.read_csv(DATA_DIR / "user_daily_sleep.csv")
    failures = []

    missing_cols = [col for col in REQUIRED_COLUMNS if col not in df.columns]
    if missing_cols:
        print(f"Missing columns: {missing_cols}")

    null_user = df[df["user_id"].isna()].copy()
    if not null_user.empty:
        null_user["failure_reason"] = "null_user_id"
        failures.append(null_user)

    duplicates = df[df.duplicated(subset=["user_id", "sleep_date"], keep=False)].copy()
    if not duplicates.empty:
        duplicates["failure_reason"] = "duplicate_user_sleep_date"
        failures.append(duplicates)

    bad_duration = df[(df["sleep_duration_hours"] < 0) | (df["sleep_duration_hours"] > 16)].copy()
    if not bad_duration.empty:
        bad_duration["failure_reason"] = "bad_sleep_duration"
        failures.append(bad_duration)

    if failures:
        failure_df = pd.concat(failures, ignore_index=True)
        failure_df.to_csv(OUTPUT_DIR / "data_quality_failures.csv", index=False)
        print("Data quality checks failed:")
        print(failure_df[["user_id", "sleep_date", "failure_reason"]])
    else:
        print("All data quality checks passed!")

if __name__ == "__main__":
    main()
