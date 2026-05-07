from pathlib import Path
import pandas as pd

BASE_DIR = Path(__file__).resolve().parent.parent

DATA_DIR = BASE_DIR / "data"
OUTPUT_DIR = BASE_DIR / "output"
OUTPUT_DIR.mkdir(exist_ok=True)


def main():
    events = pd.read_csv(DATA_DIR / "app_events.csv")
    duplicates = events[events.duplicated(subset=["event_id"], keep="first")]
    deduped = events.drop_duplicates(subset=["event_id"], keep="first").copy()

    deduped["created_at"] = pd.to_datetime(deduped["created_at"])
    deduped["event_date"] = deduped["created_at"].dt.date
    counts = deduped.groupby(["event_date", "event_type"]).size().reset_index(name="event_count")

    counts.to_csv(OUTPUT_DIR / "daily_event_counts.csv", index=False)
    duplicates.to_csv(OUTPUT_DIR / "duplicate_events.csv", index=False)
    print(counts)

if __name__ == "__main__":
    main()
