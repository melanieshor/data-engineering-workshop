from pathlib import Path
import pandas as pd

BASE_DIR = Path(__file__).resolve().parent.parent

DATA_DIR = BASE_DIR / "data"
OUTPUT_DIR = BASE_DIR / "output"
OUTPUT_DIR.mkdir(exist_ok=True)


def main():
    daily = pd.read_csv(DATA_DIR / "user_daily_sleep_before.csv", parse_dates=["sleep_date"])
    late = pd.read_csv(DATA_DIR / "late_wearable_sync.csv")
    late["sleep_start"] = pd.to_datetime(late["sleep_start"])
    late["sleep_end"] = pd.to_datetime(late["sleep_end"])
    late["sleep_date"] = late["sleep_start"].dt.normalize()
    late["sleep_duration_hours"] = (late["sleep_end"] - late["sleep_start"]).dt.total_seconds() / 3600

    changed_rows = []
    for _, event in late.iterrows():
        mask = (daily["user_id"] == int(event["user_id"])) & (daily["sleep_date"] == event["sleep_date"])
        before = daily.loc[mask].copy()
        daily.loc[mask, "did_sleep"] = True
        daily.loc[mask, "skipped_sleep_log"] = False
        daily.loc[mask, "sleep_duration_hours"] = event["sleep_duration_hours"]
        daily.loc[mask, "last_updated_at"] = "2024-05-06 09:30"
        after = daily.loc[mask].copy()
        changed_rows.append(pd.concat([before.assign(version="before"), after.assign(version="after")]))

    result = pd.concat(changed_rows) if changed_rows else pd.DataFrame()
    daily.to_csv(OUTPUT_DIR / "user_daily_sleep_after_backfill.csv", index=False)
    result.to_csv(OUTPUT_DIR / "changed_rows.csv", index=False)
    print(result)

if __name__ == "__main__":
    main()
