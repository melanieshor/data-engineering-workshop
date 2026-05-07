# Exercise 01 — Raw App Data → Clean Table

## Story
SleepWise started collecting sleep logs from the app. The data looks simple, but some records are broken.

## Learning goal
Learn that raw app data is not immediately trustworthy.

## Your task
Complete the TODOs in `main.py`:
1. Load `data/sleep_logs.csv`
2. Convert `sleep_start` and `sleep_end` to datetime
3. Remove rows with missing `user_id`, invalid timestamps, `sleep_end <= sleep_start`, or sleep duration greater than 16 hours
4. Add `sleep_duration_hours`
5. Save `output/clean_sleep_logs.csv`

## Think like a data engineer
What is worse: dropping a suspicious row, or keeping a wrong row?

## Bonus
Create `output/rejected_sleep_logs.csv`.
