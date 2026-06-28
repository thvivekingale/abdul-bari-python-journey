#!/usr/bin/env python3
"""Scan daily-log/ and update the streak badge in README.md.

Streak rule for this repo: a day counts only if a `daily-log/YYYY-MM-DD.md`
file exists for it (a commit alone is not enough -- you have to actually
log what you studied). The streak is "current" if the most recent log is
today or yesterday; otherwise it has been broken.

Run manually any time with:  python scripts/compute_streak.py
It is also run automatically (daily, via cron) by .github/workflows/streak-counter.yml
"""
import datetime as dt
import pathlib
import re

ROOT = pathlib.Path(__file__).resolve().parent.parent
LOG_DIR = ROOT / "daily-log"
README = ROOT / "README.md"

DATE_RE = re.compile(r"^(\d{4}-\d{2}-\d{2})\.md$")


def logged_dates() -> set:
    dates = set()
    if not LOG_DIR.exists():
        return dates
    for f in LOG_DIR.glob("*.md"):
        m = DATE_RE.match(f.name)
        if m:
            try:
                dates.add(dt.date.fromisoformat(m.group(1)))
            except ValueError:
                pass
    return dates


def current_streak(dates: set) -> int:
    if not dates:
        return 0
    today = dt.date.today()
    most_recent = max(dates)
    # Streak is broken if the newest log entry is more than 1 day old.
    if (today - most_recent).days > 1:
        return 0
    streak = 0
    cursor = most_recent
    while cursor in dates:
        streak += 1
        cursor -= dt.timedelta(days=1)
    return streak


def longest_streak(dates: set) -> int:
    longest = run = 0
    for d in sorted(dates):
        if (d - dt.timedelta(days=1)) in dates:
            run += 1
        else:
            run = 1
        longest = max(longest, run)
    return longest


def main() -> None:
    dates = logged_dates()
    streak = current_streak(dates)
    longest = longest_streak(dates)

    badge = (
        f"🔥 Current streak: **{streak} day{'s' if streak != 1 else ''}** &nbsp;|&nbsp; "
        f"Longest streak: **{longest}** &nbsp;|&nbsp; "
        f"Total days logged: **{len(dates)}**"
    )

    readme_text = README.read_text()
    new_block = f"<!--STREAK_START-->\n{badge}\n<!--STREAK_END-->"
    updated = re.sub(
        r"<!--STREAK_START-->.*?<!--STREAK_END-->",
        new_block,
        readme_text,
        flags=re.DOTALL,
    )
    README.write_text(updated)
    print(badge)


if __name__ == "__main__":
    main()
