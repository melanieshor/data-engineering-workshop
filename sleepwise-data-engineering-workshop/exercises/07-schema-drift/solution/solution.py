from pathlib import Path
import pandas as pd

BASE_DIR = Path(__file__).resolve().parent.parent

DATA_DIR = BASE_DIR / "data"
OUTPUT_DIR = BASE_DIR / "output"
OUTPUT_DIR.mkdir(exist_ok=True)

def main():
    events = pd.read_json(DATA_DIR / "sleep_events.jsonl", lines=True)
    events["schema_version_detected"] = events.apply(lambda row: "v1" if pd.notna(row.get("sleep_minutes")) else "v2", axis=1)
    events["sleep_duration_minutes"] = events["sleep_duration_minutes"].fillna(events["sleep_minutes"])
    events["sleep_duration_hours"] = events["sleep_duration_minutes"] / 60

    normalized = events[["event_id", "user_id", "app_version", "created_at", "sleep_duration_minutes", "sleep_duration_hours", "schema_version_detected"]]
    normalized.to_csv(OUTPUT_DIR / "normalized_sleep_events.csv", index=False)
    print(normalized)

if __name__ == "__main__":
    main()
