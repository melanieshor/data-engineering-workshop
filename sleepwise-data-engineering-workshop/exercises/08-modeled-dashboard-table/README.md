# Exercise 08 — Raw → Modeled → Dashboard Table

## Story
Leadership wants one dashboard showing user engagement.

## Learning goal
Learn analytical modeling.

## Your task
Using `users.csv`, `app_sessions.csv`, `reminder_events.csv`, and `user_daily_sleep.csv`, create:

```text
user_id, country, plan, active_days, total_sessions, reminders_sent,
reminders_opened, avg_sleep_hours, skipped_sleep_days
```

Save to `output/user_engagement_summary.csv`.

## Think like a data engineer
Which columns are raw facts, and which columns are business metrics?

## Bonus
Add `engagement_score` from 0 to 100.
