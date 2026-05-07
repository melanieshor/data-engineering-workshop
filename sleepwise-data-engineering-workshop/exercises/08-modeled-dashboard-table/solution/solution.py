from pathlib import Path
import pandas as pd

BASE_DIR = Path(__file__).resolve().parent.parent

DATA_DIR = BASE_DIR / "data"
OUTPUT_DIR = BASE_DIR / "output"
OUTPUT_DIR.mkdir(exist_ok=True)


def main():
    users = pd.read_csv(DATA_DIR / "users.csv")
    sessions = pd.read_csv(DATA_DIR / "app_sessions.csv")
    reminders = pd.read_csv(DATA_DIR / "reminder_events.csv").drop_duplicates("event_id")
    sleep = pd.read_csv(DATA_DIR / "user_daily_sleep.csv")

    sessions["started_at"] = pd.to_datetime(sessions["started_at"])
    sessions["activity_date"] = sessions["started_at"].dt.date
    session_metrics = sessions.groupby("user_id").agg(total_sessions=("session_id", "count"), active_days=("activity_date", "nunique")).reset_index()

    reminder_metrics = reminders.pivot_table(index="user_id", columns="event_type", values="event_id", aggfunc="count", fill_value=0).reset_index().rename(columns={"sent": "reminders_sent", "opened": "reminders_opened"})

    sleep_metrics = sleep.groupby("user_id").agg(avg_sleep_hours=("sleep_duration_hours", "mean"), skipped_sleep_days=("skipped_sleep_log", "sum")).reset_index()

    summary = users.merge(session_metrics, on="user_id", how="left").merge(reminder_metrics, on="user_id", how="left").merge(sleep_metrics, on="user_id", how="left").fillna(0)
    summary["engagement_score"] = (summary["active_days"] * 15 + summary["reminders_opened"] * 10 - summary["skipped_sleep_days"] * 5).clip(lower=0, upper=100)

    summary.to_csv(OUTPUT_DIR / "user_engagement_summary.csv", index=False)
    print(summary)

if __name__ == "__main__":
    main()
