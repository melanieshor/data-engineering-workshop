# Git & GitHub Cheatsheet for Students

## Clone the project

```bash
git clone <PROJECT_URL>
cd sleepwise-data-engineering-workshop
```

## Create your own GitHub repo

1. Go to GitHub.
2. Click **New repository**.
3. Name it, for example: `my-sleepwise-workshop`.
4. Do not add a README if this project already has one.
5. Copy the new repo URL.

## Connect this local folder to your repo

```bash
git remote -v
git remote remove origin
git remote add origin <YOUR_NEW_REPO_URL>
```

## Save and push your work

```bash
git status
git add .
git commit -m "Complete SleepWise data engineering exercises"
git branch -M main
git push -u origin main
```

## Daily workflow

```bash
git status
git add .
git commit -m "Describe what you changed"
git push
```
