# Exercise 05 — Late Events Problem

## Story
The dashboard said user 3 skipped sleep on May 2. Then wearable data arrived late.

## Learning goal
Understand late-arriving data, reprocessing, and backfills.

## Your task
1. Load `user_daily_sleep_before.csv`
2. Load `late_wearable_sync.csv`
3. Convert late events into daily sleep rows
4. Update the relevant rows
5. Save `output/user_daily_sleep_after_backfill.csv`
6. Print which rows changed

## Think like a data engineer
Should dashboards show only finalized data, or update when late data arrives?

## Bonus
Add `last_updated_at` for changed rows.
