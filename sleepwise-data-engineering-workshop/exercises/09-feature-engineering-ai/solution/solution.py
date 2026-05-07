from pathlib import Path
import pandas as pd

BASE_DIR = Path(__file__).resolve().parent.parent

DATA_DIR = BASE_DIR / "data"
OUTPUT_DIR = BASE_DIR / "output"
OUTPUT_DIR.mkdir(exist_ok=True)


TODAY = pd.Timestamp("2024-05-08")

def main():
    sleep = pd.read_csv(DATA_DIR / "user_daily_sleep.csv", parse_dates=["sleep_date"])
    reminders = pd.read_csv(DATA_DIR / "reminder_events.csv").drop_duplicates("event_id")
    sessions = pd.read_csv(DATA_DIR / "app_sessions.csv")

    sleep_7d = sleep[sleep["sleep_date"] >= TODAY - pd.Timedelta(days=7)]
    sleep_features = sleep_7d.groupby("user_id").agg(avg_sleep_7d=("sleep_duration_hours", "mean"), skipped_days_7d=("skipped_sleep_log", "sum")).reset_index()

    reminders["created_at"] = pd.to_datetime(reminders["created_at"])
    reminders_7d = reminders[reminders["created_at"] >= TODAY - pd.Timedelta(days=7)]
    sent = reminders_7d[reminders_7d["event_type"] == "sent"].groupby("user_id").size().rename("sent")
    opened = reminders_7d[reminders_7d["event_type"] == "opened"].groupby("user_id").size().rename("opened")
    reminder_features = pd.concat([sent, opened], axis=1).fillna(0).reset_index()
    reminder_features["reminder_open_rate_7d"] = reminder_features["opened"] / reminder_features["sent"].replace(0, pd.NA)
    reminder_features = reminder_features[["user_id", "reminder_open_rate_7d"]]

    sessions["started_at"] = pd.to_datetime(sessions["started_at"])
    session_features = sessions.groupby("user_id").agg(last_session=("started_at", "max")).reset_index()
    session_features["days_since_last_session"] = (TODAY - session_features["last_session"]).dt.days
    session_features = session_features[["user_id", "days_since_last_session"]]

    user_ids = pd.DataFrame({"user_id": sorted(set(sleep["user_id"]) | set(reminders["user_id"]) | set(sessions["user_id"]))})
    features = user_ids.merge(sleep_features, on="user_id", how="left").merge(reminder_features, on="user_id", how="left").merge(session_features, on="user_id", how="left").fillna({"avg_sleep_7d": 0, "skipped_days_7d": 0, "reminder_open_rate_7d": 0, "days_since_last_session": 999})
    features["churn_risk_label"] = features.apply(lambda r: "high" if r["skipped_days_7d"] >= 3 or r["days_since_last_session"] >= 4 else "low", axis=1)

    features.to_csv(OUTPUT_DIR / "user_ai_features.csv", index=False)
    print(features)

if __name__ == "__main__":
    main()
