# Exercise 02 — Build `user_daily_sleep`

## Story
Product wants daily behavioral questions, but `sleep_logs` only has rows when users logged sleep.

## Learning goal
Understand how ETL creates analytical tables that do not exist in the app database.

## Your task
Create: `user_id, sleep_date, did_sleep, sleep_duration_hours, skipped_sleep_log`.

Steps:
1. Load `users.csv` and `clean_sleep_logs.csv`
2. Generate dates from `2024-05-01` to `2024-05-05`
3. Create one row per user per date
4. Join sleep logs by user and sleep date
5. Save `output/user_daily_sleep.csv`

## Think like a data engineer
Is “no sleep log” always equal to “did not sleep”?

## Bonus
Use wake-up date instead of sleep-start date and compare the result.
