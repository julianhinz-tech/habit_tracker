from __future__ import annotations
from datetime import date, timedelta
from db import add_habit, add_habit_event

def _last_monday(d: date) -> date:
    """ Return the Monday of the week of date d."""
    return d - timedelta(days=d.weekday())


def seed_demo_data(db) -> None:
    """
    Insert realistic demo data:
    - 3 daily habits with 4 weeks of time series data (some gaps)
    - 2 weekly habits with 4 weeks of time series data (one with a gap)
    """
    today = date.today()

    # -------------1) Create demo habits (ignore if they already exist) -------
    demo_habits = [
        ("drink_water", "Drink at least 2L water", "daily"),
        ("walk_30min", "Walk 30 minutes", "daily"),
        ("read_10pages", "Read 10 pages", "daily"),
        ("gym_3x", "Gym (weekly habit)", "weekly"),
        ("meal_prep", "Meal prep for the week", "weekly"),
    ]

    for name, desc, periodicity in demo_habits:
        try:
            add_habit(db, name=name, description=desc, periodicity=periodicity, created_at=today)
        except Exception:
            # If it already exists (IntegrityError) or any DB issue already printed elsewhere,
            # We simply continue to allow re-seeding without breaking the CLI.
            pass

    # -------------2) Daily data (Last 28 days) -------
    # Build a list of the last 28 dates (inclusive of today): today-27 .. today
    last_28_days = [today - timedelta(days=i) for i in range(27, -1, -1)]

    # drink_water: mostly consistent but misses a few days (realistic)
    missing_water = {
        today - timedelta(days=3),
        today - timedelta(days=11),
        today - timedelta(days=19),
    }
    for d in last_28_days:
        if d not in missing_water:
            add_habit_event(db, "drink_water", d)

    # walk_30min: strong recent streak (last 10 days), before that sporadic
    for d in last_28_days:
        if d >= today - timedelta(days=9):
            add_habit_event(db, "walk_30min", d)
        else:
            # sporadic: every 3rd day
            if (today - d).days % 3 == 0:
                add_habit_event(db, "walk_30min", d)

    # read_10pages: two medium streaks with a gap (shows streak breaks)
    # streak 1: days - 24 .. -20 (5 days)
    # gap: -19 .. -17 (3 days missing)
    # streak 2: days - 16 .. -10 (7 days)
    for d in last_28_days:
        days_ago = (today - d).days

        in_streak_1 = 20 <= days_ago <= 24
        in_streak_2 = 10 <= days_ago <= 16

        if in_streak_1 or in_streak_2:
            add_habit_event(db, "read_10pages", d)

    # ------------3) Weekly data (4 weeks) -------
    monday_0 = _last_monday(today)
    mondays = [monday_0 - timedelta(weeks=w) for w in (3, 2, 1, 0)] # 4 Mondays, oldest -> newest

    # gym_3x: perfect weekly streak (4 weeks in a row)
    for d in mondays:
        add_habit_event(db, "gym_3x", d)

    # meal_prep: one missing week (breaks the streak)
    # skip the 2nd Monday (index 1) to create a gap
    for i, d in enumerate(mondays):
        if i == 1:
            continue
        add_habit_event(db, "meal_prep", d)

