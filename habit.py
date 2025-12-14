from datetime import date
from typing import Optional
from db import add_habit, add_habit_event, delete_habit

class Habit:

    """
    Represents a user habit with a given periodicity (daily/weekly)
    and provides methods to persist it and record completion events.
    """

    def __init__(self, name: str, description: str, periodicity: str, created_at: Optional[date] = None) -> None:
        """
        Initializes a new habit instance.

        :param name: unique name of the habit.
        :param description: short description of the habit
        :param periodicity: "daily" or "weekly".
        :param created_at: date of habit creation (defaults to today´s date).
        :param ValueError: if periodicity is not "daily" or "weekly".
        """
        periodicity = periodicity.lower().strip()
        if periodicity not in ["daily", "weekly"]:
            raise ValueError("periodicity must be 'daily' or 'weekly'")

        self.name = name
        self.description = description
        self.periodicity = periodicity
        self.created_at = created_at or date.today()

    def __str__(self) -> str:
        return f"{self.name} ({self.periodicity})"

    def store(self, db) -> None:
        """r
        Persist the habit to the database.

        :param db: open sqlite3 connection.
        """
        add_habit(
            db,
            name=self.name,
            description=self.description,
            periodicity=self.periodicity,
            created_at=self.created_at,
        )

    def check_off(self,db, event_date: Optional[date] = None) -> None:
        """
        Record a completion event for this habit.

        :param db: open sqlite3 connection.
        :param event_date: date of completion, defaults to today´s date.
        """

        add_habit_event(db, habit_name=self.name, event_date=event_date or date.today())

    def delete(self, db) -> None:
        """
        Delete this habit from the database.
        """
        delete_habit(db, self.name)
