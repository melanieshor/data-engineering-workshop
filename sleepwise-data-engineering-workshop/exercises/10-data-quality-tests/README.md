# Exercise 10 — Data Quality Tests

## Story
The team has dashboards and AI features now. But how do we know the pipeline did not create bad data?

## Learning goal
Write basic data quality checks.

## Your task
Validate `user_daily_sleep.csv`.

Checks:
1. No null `user_id`
2. No duplicate `(user_id, sleep_date)`
3. `sleep_duration_hours` between 0 and 16
4. Required columns exist:
   - `user_id`
   - `sleep_date`
   - `did_sleep`
   - `sleep_duration_hours`
   - `skipped_sleep_log`

If a check fails, print a helpful error.

## Expected behavior
The provided data has intentional issues. Your code should catch them.

## Think like a data engineer
Should bad data fail the pipeline or only create a warning?

## Bonus
Write failed rows to `output/data_quality_failures.csv`.
