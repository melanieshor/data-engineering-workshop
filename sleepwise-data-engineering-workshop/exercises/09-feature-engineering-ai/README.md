# Exercise 09 — Feature Engineering for AI

## Story
The AI team wants to predict which users are likely to churn.

## Learning goal
Understand how data engineering prepares ML-ready feature tables.

## Your task
Create:

```text
user_id
avg_sleep_7d
skipped_days_7d
reminder_open_rate_7d
days_since_last_session
```

Assume today is `2024-05-08`.

Save to `output/user_ai_features.csv`.

## Think like a data engineer
Why is feature consistency important between training and production?

## Bonus
Add `churn_risk_label`: high if skipped_days_7d >= 3 or days_since_last_session >= 4.
