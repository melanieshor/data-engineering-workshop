# Exercise 06 — Duplicate Events & Idempotency

## Story
The mobile app retries sending events when the network is unstable. This creates duplicate events.

## Learning goal
Understand deduplication and idempotent pipelines.

## Your task
1. Load `app_events.csv`
2. Remove duplicates by `event_id`
3. Create daily counts: `event_date, event_type, event_count`
4. Save `output/daily_event_counts.csv`
5. Make sure running the script twice produces the same result

## Think like a data engineer
Why is idempotency important in production pipelines?

## Bonus
Create `output/duplicate_events.csv`.
