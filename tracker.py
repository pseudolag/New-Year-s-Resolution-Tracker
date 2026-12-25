# New Year's Resolution Tracker
# Write your program in this file. It's the one you turn in.
# Work in order: Level 1 first, then 2, 3, 4, 5. Run "python check.py" any time.
#
# My plan:
#

from datetime import date, timedelta

from data import CHECKINS, GOALS, RAW_LOG, TODAY


# -------- Level 1 --------
# How many different days have a check in for this resolution.
def days_done(checkins, resolution):
    return len({
        date
        for date, res in checkins
            if res == resolution
               })


# -------- Level 2 --------
# (longest, current) streak of days in a row. A missed day breaks it.
def daily_streaks(checkins, resolution, today):
    dates = sorted({
        date(*map(int, d.split("-")))
        for d, r in checkins if r == resolution
    })

    if not dates:
        return (0, 0)

    longest = streak = 1

    for i in range(1, len(dates)):
        if dates[i] == dates[i-1] + timedelta(days=1):
            streak += 1
        else:
            streak = 1

        longest = max(longest, streak)

    today = date(*map(int, today.split("-")))

    if today not in dates:
        today -= timedelta(days=1)

    current = 0

    while today in dates:
        current += 1
        today -= timedelta(days=1)

    return (longest, current)


# -------- Level 3 --------
# Same as Level 2, with one freeze per calendar month.
def freeze_streaks(checkins, resolution, today):
    dates = {
        date(*map(int, d.split("-")))
        for d, r in checkins if r == resolution
    }

    if not dates:
        return (0, 0)

    today = date(*map(int, today.split("-")))
    day = min(dates)

    longest = 0
    streak = 0
    freezes = set()

    while day <= today:
        if day in dates:
            streak += 1
            longest = max(longest, streak)

        elif day != today:
            month = (day.year, day.month)

            if month not in freezes:
                freezes.add(month)
            else:
                streak = 0

        day += timedelta(days=1)

    return (longest, streak)


# -------- Level 4 --------
# (longest, current) streak of weeks in a row that met the goal.
def weekly_streaks(checkins, resolution, per_week, today):
    dates = {
        date(*map(int, d.split("-")))
        for d, r in checkins if r == resolution
    }

    if not dates:
        return (0, 0)

    weeks = {}

    for day in dates:
        monday = day - timedelta(days=day.weekday())

        if monday not in weeks:
            weeks[monday] = set()

        weeks[monday].add(day)

    today = date(*map(int, today.split("-")))
    current_week = today - timedelta(days=today.weekday())

    week = min(weeks)
    longest = streak = 0

    while week <= current_week:
        if len(weeks.get(week, set())) >= per_week:
            streak += 1
            longest = max(longest, streak)

        elif week != current_week:
            streak = 0

        week += timedelta(days=7)

    return (longest, streak)


# -------- Level 5 --------
# Turn the messy log into check ins. Returns (checkins, bad_lines).
def clean_log(lines, goals, today):
    return None


# One row per resolution: (resolution, days, longest, current, unit).
def report(lines, goals, today):
    return None


if __name__ == "__main__":
    # Try your functions here.
    print(days_done(CHECKINS, "read"))
