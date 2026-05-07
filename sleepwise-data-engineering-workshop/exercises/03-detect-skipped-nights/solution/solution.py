from pathlib import Path
import pandas as pd

BASE_DIR = Path(__file__).resolve().parent.parent

DATA_DIR = BASE_DIR / "data"
OUTPUT_DIR = BASE_DIR / "output"
OUTPUT_DIR.mkdir(exist_ok=True)


def main():
    df = pd.read_csv(DATA_DIR / "user_daily_sleep.csv", parse_dates=["sleep_date"])
    df = df.sort_values(["user_id", "sleep_date"])
    results = []

    for user_id, group in df.groupby("user_id"):
        streak_start = None
        streak_count = 0
        last_date = None

        for _, row in group.iterrows():
            if bool(row["skipped_sleep_log"]):
                if streak_count == 0:
                    streak_start = row["sleep_date"]
                streak_count += 1
                last_date = row["sleep_date"]
            else:
                if streak_count >= 3:
                    results.append({
                        "user_id": user_id,
                        "streak_start": streak_start.date(),
                        "streak_end": last_date.date(),
                        "skipped_nights": streak_count,
                        "risk_level": "high" if streak_count >= 4 else "medium"
                    })
                streak_count = 0
                streak_start = None

        if streak_count >= 3:
            results.append({
                "user_id": user_id,
                "streak_start": streak_start.date(),
                "streak_end": last_date.date(),
                "skipped_nights": streak_count,
                "risk_level": "high" if streak_count >= 4 else "medium"
            })

    out = pd.DataFrame(results)
    out.to_csv(OUTPUT_DIR / "skipped_3_nights.csv", index=False)
    print(out)

if __name__ == "__main__":
    main()
