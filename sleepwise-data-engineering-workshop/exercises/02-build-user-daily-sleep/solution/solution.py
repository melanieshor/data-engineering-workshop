from pathlib import Path
import pandas as pd

BASE_DIR = Path(__file__).resolve().parent.parent

DATA_DIR = BASE_DIR / "data"
OUTPUT_DIR = BASE_DIR / "output"
OUTPUT_DIR.mkdir(exist_ok=True)


def main():
    users = pd.read_csv(DATA_DIR / "users.csv")
    sleep_logs = pd.read_csv(DATA_DIR / "clean_sleep_logs.csv")
    sleep_logs["sleep_start"] = pd.to_datetime(sleep_logs["sleep_start"])
    sleep_logs["sleep_end"] = pd.to_datetime(sleep_logs["sleep_end"])
    sleep_logs["sleep_duration_hours"] = (sleep_logs["sleep_end"] - sleep_logs["sleep_start"]).dt.total_seconds() / 3600
    sleep_logs["sleep_date"] = sleep_logs["sleep_start"].dt.date

    dates = pd.date_range("2024-05-01", "2024-05-05", freq="D")
    calendar = pd.MultiIndex.from_product([users["user_id"], dates.date], names=["user_id", "sleep_date"]).to_frame(index=False)
    daily_sleep = sleep_logs.groupby(["user_id", "sleep_date"], as_index=False)["sleep_duration_hours"].sum()

    result = calendar.merge(daily_sleep, on=["user_id", "sleep_date"], how="left")
    result["did_sleep"] = result["sleep_duration_hours"].notna()
    result["skipped_sleep_log"] = ~result["did_sleep"]
    result["sleep_duration_hours"] = result["sleep_duration_hours"].fillna(0)

    result.to_csv(OUTPUT_DIR / "user_daily_sleep.csv", index=False)
    print(result.head(15))

if __name__ == "__main__":
    main()
