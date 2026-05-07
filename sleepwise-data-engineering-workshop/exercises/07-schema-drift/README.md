# Exercise 07 — Schema Drift

## Story
Version 1 of the app sent `sleep_minutes`. Version 2 changed it to `sleep_duration_minutes`.

## Learning goal
Understand schema drift and normalization.

## Your task
1. Load `sleep_events.jsonl`
2. Normalize both old and new fields into `sleep_duration_minutes`
3. Add `sleep_duration_hours`
4. Save `output/normalized_sleep_events.csv`

## Think like a data engineer
Who should be responsible for communicating schema changes?

## Bonus
Add `schema_version_detected`.
