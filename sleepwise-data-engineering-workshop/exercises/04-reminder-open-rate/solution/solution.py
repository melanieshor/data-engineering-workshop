from pathlib import Path
import pandas as pd

BASE_DIR = Path(__file__).resolve().parent.parent

DATA_DIR = BASE_DIR / "data"
OUTPUT_DIR = BASE_DIR / "output"
OUTPUT_DIR.mkdir(exist_ok=True)


def calculate_open_rate(df, group_col):
    sent = df[df["event_type"] == "sent"].groupby(group_col).size().rename("sent_count")
    opened = df[df["event_type"] == "opened"].groupby(group_col).size().rename("opened_count")
    out = pd.concat([sent, opened], axis=1).fillna(0).reset_index()
    out["open_rate"] = out["opened_count"] / out["sent_count"].replace(0, pd.NA)
    out["open_rate_percent"] = (out["open_rate"] * 100).round(2)
    return out

def main():
    df = pd.read_csv(DATA_DIR / "reminder_events.csv").drop_duplicates(subset=["event_id"])
    df["created_at"] = pd.to_datetime(df["created_at"])
    df["hour"] = df["created_at"].dt.hour

    by_device = calculate_open_rate(df, "device_type")
    by_hour = calculate_open_rate(df, "hour")

    by_device.to_csv(OUTPUT_DIR / "open_rate_by_device.csv", index=False)
    by_hour.to_csv(OUTPUT_DIR / "open_rate_by_hour.csv", index=False)

    print(by_device)
    print(by_hour)

if __name__ == "__main__":
    main()
