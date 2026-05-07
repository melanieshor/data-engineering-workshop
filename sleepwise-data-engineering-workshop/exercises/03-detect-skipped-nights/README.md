# Exercise 03 — Detect 3 Skipped Nights in a Row

## Story
The wellness team wants to know which users may be disengaging.

## Learning goal
Practice time-window thinking on modeled analytical data.

## Your task
Using `data/user_daily_sleep.csv`:
1. Load the table
2. Sort by `user_id` and `sleep_date`
3. Detect streaks of `skipped_sleep_log = true`
4. Return users with a streak of 3 or more skipped nights
5. Save `output/skipped_3_nights.csv`

Expected columns: `user_id, streak_start, streak_end, skipped_nights`.

## Think like a data engineer
Would you calculate this every time a dashboard loads, or precompute it daily?

## Bonus
Add `risk_level`: 3 skipped nights = medium, 4+ = high.
