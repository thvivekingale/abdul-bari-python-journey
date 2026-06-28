# Setup Guide

## 1. First-time setup

```bash
cd abdul-bari-python-journey
git init
git add .
git commit -m "chore: scaffold repo"
git branch -M main
git remote add origin <your-repo-url>
git push -u origin main
```

Then turn on the homework gate for real (otherwise it's just a check that
runs and shows red without stopping anything):

1. GitHub repo → **Settings → Branches → Add branch protection rule**
2. Branch name pattern: `main`
3. Check **"Require a pull request before merging"**
4. Check **"Require status checks to pass before merging"** → search for and select **`check-homework`** (it'll show up after the workflow has run at least once)
5. Save

From this point on, `main` can only move forward via a PR, and that PR can't merge while a phase's homework is unfinished. That's the actual technical teeth behind "homework is a gate" — without this step, `homework-gate.yml` still runs and reports ❌/✅, but nothing stops you from merging anyway.

## 2. The daily workflow

Every day you study:

1. Do the lesson(s)/lecture(s) for whatever phase you're on.
2. Write notes in `phases/<phase>/lessons/pending/<topic>.md` as you go.
3. When a topic feels solid: `git mv phases/<phase>/lessons/pending/<topic>.md phases/<phase>/lessons/done/<topic>.md`
4. Same pattern for any homework/challenge: pending → done once it's solved and tested.
5. Copy `daily-log/_TEMPLATE.md` to `daily-log/<today's date>.md`, fill it in.
6. Commit and push **today** — this is what keeps the streak alive.

```bash
git add .
git commit -m "phase 01: variables + datatypes notes, daily log"
git push
```

The progress badge and PROGRESS.md update automatically on push (via
`progress-badges.yml`). The streak badge updates on push *and* on a daily
schedule, so a day you forget to push still gets reflected as a broken
streak the next morning.

## 3. The phase workflow (where the gate lives)

Work on each phase on its own branch, named to match the folder:

```bash
git checkout -b phase/01-language-basics
# ... do the daily workflow above for every day in this phase ...
git push -u origin phase/01-language-basics
```

When the phase's homework is genuinely done (`homework/pending/` empty),
open a PR from `phase/01-language-basics` into `main`. `homework-gate.yml`
runs automatically and either:
- ❌ fails, listing exactly which homework files are still pending, or
- ✅ passes, and the PR can be merged.

After merging, optionally tag the milestone — nice for a portfolio timeline:

```bash
git checkout main
git pull
git tag -a v0-phase01-complete -m "Phase 01: Language Basics complete"
git push origin v0-phase01-complete
```

Then branch off `phase/02-control-flow` and repeat.

## 4. What breaks the streak

- No `daily-log/YYYY-MM-DD.md` file for a given day → that day doesn't count.
- The most recent log entry being more than 1 day old → streak resets to 0
  (checked daily by the scheduled run, not just on push).

## 5. Running the trackers manually

You don't need to wait for Actions — both scripts are plain Python and
safe to run locally any time:

```bash
python scripts/compute_progress.py
python scripts/compute_streak.py
```
