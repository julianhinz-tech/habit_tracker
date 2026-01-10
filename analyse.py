from db import get_all_habits, get_habits_by_periodicity, get_events_for_habit
from datetime import datetime, timedelta
from typing import List, Tuple, Optional


def _parse_dates(date_strings: List[str]) -> List[datetime]:
    """
    Convert ISO date strings (YYYY-MM-DD) into datetime objects.
    """
    return [datetime.fromisoformat(d) for d in date_strings]


def _longest_streak_from_dates(dates: List[datetime], periodicity: str) -> int:
    """
    Compute the longest streak for a habit, given its event dates.

    :param dates: sorted list of datetime objects.
    :param periodicity: "daily" or "weekly".
    :return: longest streak length (0 if no events).
    """
    if not dates:
        return 0

    if periodicity == "daily":
        step = timedelta(days=1)
    elif periodicity == "weekly":
        step = timedelta(weeks=1)
    else:
        # Should not happen if we validate periodicity earlier.
        raise ValueError("periodicity must be 'daily' or 'weekly' ")

    longest = 1
    current = 1

    for prev, curr in zip(dates, dates[1:]):
        if curr - prev == step:
            current += 1
        elif curr - prev > step:
            # Gap -> streak broken
            current = 1
        # if curr == prev -> same day/week: ignore for streak and keep current
        longest = max(longest, current)

    return longest


def list_all_habits(db) -> List[Tuple[str, str, str, str]]:
    """
    Return all habits stored in the database.
    """
    return get_all_habits(db)


def list_habits_by_periodicity(db, periodicity: str):
    """
    Return all habits with the given periodicity.
    """
    return get_habits_by_periodicity(db, periodicity.lower())


def longest_streak_for_habit(db, habit_name: str, periodicity: str) -> int:
    """
    Compute the longest streak for a specific habit.

    :param db: database connection.
    :param habit_name: name of the habit.
    :param periodicity: "daily" or "weekly".
    """

    events = get_events_for_habit(db, habit_name)
    dates = _parse_dates(events)
    return _longest_streak_from_dates(dates, periodicity)


def longest_streak_overall(db) -> Tuple[Optional[str], int]:
    """
    Compute the habit with the longest streak across all habits.
    :return: (habit_name, longest_streak)
    """
    habits = get_all_habits(db)

    longest_value = 0
    longest_name = None

    for name, description, periodicity, created_at in habits:
        events = get_events_for_habit(db, name)
        dates = _parse_dates(events)
        streak= _longest_streak_from_dates(dates, periodicity)

        if streak > longest_value:
            longest_value = streak
            longest_name = name

    return longest_name, longest_value


def longest_streak_overall_by_periodicity(db, periodicity: str) -> Tuple[Optional[str], int]:
    """
    Compute the habit with the longest streak for a given periodicity (daily/weekly).
    :return: (habit_name, longest_streak)
    """
    habits = get_habits_by_periodicity(db, periodicity.lower())

    longest_value = 0
    longest_name = None

    for name, description, periodicity, created_at in habits:
        events = get_events_for_habit(db, name)
        dates = _parse_dates(events)
        streak= _longest_streak_from_dates(dates, periodicity)

        if streak > longest_value:
            longest_value = streak
            longest_name = name

    return longest_name, longest_value
