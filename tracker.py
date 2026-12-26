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
    checkins = []
    bad_lines = []

    today_date = date(*map(int, today.split("-")))

    for number, line in enumerate(lines, start=1):

        # Support already-cleaned tuple input too
        if isinstance(line, tuple):
            try:
                date_text, resolution = line
                resolution = resolution.strip().lower()

                if resolution not in goals:
                    raise ValueError

                parts = date_text.split("-")

                if len(parts) != 3 or len(parts[0]) != 4:
                    raise ValueError

                if not all(p.isdigit() for p in parts):
                    raise ValueError

                parsed_date = date(*map(int, parts))

                if parsed_date > today_date:
                    raise ValueError

                checkins.append((parsed_date.isoformat(), resolution))

            except (ValueError, AttributeError, TypeError):
                bad_lines.append(number)

            continue

        if not isinstance(line, str):
            bad_lines.append(number)
            continue

        parts = line.strip().lower().split(",")

        if len(parts) != 2:
            bad_lines.append(number)
            continue

        date_text = parts[0].strip()
        resolution = parts[1].strip()

        # Undo
        if date_text == "undo":
            if resolution not in goals:
                bad_lines.append(number)
                continue

            for i in range(len(checkins) - 1, -1, -1):
                if checkins[i][1] == resolution:
                    checkins.pop(i)
                    break
            else:
                bad_lines.append(number)

            continue

        if resolution not in goals:
            bad_lines.append(number)
            continue

        # Parse supported date formats
        try:
            if "-" in date_text:
                date_parts = date_text.split("-")

                if len(date_parts) != 3 or len(date_parts[0]) != 4:
                    raise ValueError

                if not all(p.isdigit() for p in date_parts):
                    raise ValueError

                year, month, day = map(int, date_parts)

            elif "/" in date_text:
                date_parts = date_text.split("/")

                if len(date_parts) != 3 or len(date_parts[2]) != 4:
                    raise ValueError

                if not all(p.isdigit() for p in date_parts):
                    raise ValueError

                month, day, year = map(int, date_parts)

            else:
                raise ValueError

            parsed_date = date(year, month, day)

            if parsed_date > today_date:
                raise ValueError

            checkins.append((parsed_date.isoformat(), resolution))

        except ValueError:
            bad_lines.append(number)

    return checkins, bad_lines


# One row per resolution: (resolution, days, longest, current, unit).
def report(lines, goals, today):
    checkins, bad_lines = clean_log(lines, goals, today)

    results = []

    for resolution, goal in goals.items():

        # DAILY GOALS: Level 3
        if goal == "daily":

            days = days_done(checkins, resolution)

            longest, current = freeze_streaks(
                checkins, resolution, today
            )

            unit = "days"

        # WEEKLY GOALS: Level 4
        else:

            # Count distinct check-in days
            days = days_done(checkins, resolution)

            longest, current = weekly_streaks(
                checkins, resolution, goal, today
            )

            unit = "weeks"

        results.append(
            (resolution, days, longest, current, unit)
        )

    # Sort by most days done, then alphabetically
    results.sort(key=lambda row: (-row[1], row[0]))

    return results

if __name__ == "__main__":
    # Try your functions here.
    print(days_done(CHECKINS, "read"))
