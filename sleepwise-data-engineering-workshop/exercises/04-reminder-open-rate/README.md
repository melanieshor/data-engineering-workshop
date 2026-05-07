# Exercise 04 — Reminder Open Rate

## Story
Product wants to know whether bedtime reminders actually work.

## Learning goal
Practice event analytics and metrics definitions.

## Your task
Using `data/reminder_events.csv`:
1. Deduplicate by `event_id`
2. Count sent reminders by `device_type`
3. Count opened reminders by `device_type`
4. Calculate `open_rate = opened_count / sent_count`
5. Repeat by hour of day
6. Save `output/open_rate_by_device.csv` and `output/open_rate_by_hour.csv`

## Think like a data engineer
What happens if opened events exist but sent events are missing?

## Bonus
Add `open_rate_percent` rounded to 2 decimals.
