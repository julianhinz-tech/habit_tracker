from habit import Habit
from db import get_db, add_habit_event, get_events_for_habit
from analyse import longest_streak_for_habit
import pytest
import sqlite3
from datetime import date


class TestHabit:
    def setup_method(self):
        self.db_name = "test_db.db"
        self.db = get_db(self.db_name)

        # Define one test habit
        habit = Habit(name="test_habit", description="desc", periodicity="daily")
        habit.store(self.db)

        # 3-day streak: 1, 2, 3; then a gap; then single day
        add_habit_event(self.db, "test_habit", date(2025, 11, 1))
        add_habit_event(self.db, "test_habit", date(2025, 11, 2))
        add_habit_event(self.db, "test_habit", date(2025, 11, 3))
        add_habit_event(self.db, "test_habit", date(2025, 11, 6))


    def teardown_method(self):
        self.db.close()
        import os
        if os.path.exists(self.db_name):
            os.remove(self.db_name)


    def test_events_inserted(self):
        events = get_events_for_habit(self.db, "test_habit")
        assert len(events) == 4


    def test_longest_streak(self):
        streak = longest_streak_for_habit(self.db, "test_habit", "daily")
        assert streak == 3


    def test_weekly_longest_streak(self):
        #create weekly habit
        weekly = Habit(name="weekly_habit", description="desc", periodicity="weekly")
        weekly.store(self.db)

        # 3-week streak on Mondays, then gap, then single week
        add_habit_event(self.db, "weekly_habit", date(2025, 11, 3)) # Monday
        add_habit_event(self.db, "weekly_habit", date(2025, 11, 10)) # Monday
        add_habit_event(self.db, "weekly_habit", date(2025, 11, 17)) # Monday
        add_habit_event(self.db, "weekly_habit", date(2025, 12, 1)) # Monday (gap: missing 2025-11-24)

        streak = longest_streak_for_habit(self.db, "weekly_habit", "weekly")
        assert streak == 3


    def test_delete_habit(self):
        from db import delete_habit, get_all_habits

        success = delete_habit(self.db, "test_habit")
        assert success is True

        habits =  get_all_habits(self.db)
        assert len(habits) == 0


    def test_invalid_periodicity_raises(self):
        with pytest.raises(ValueError):
            Habit(name="x", description="y", periodicity="monthly")


    def test_duplicate_habit_raises(self):
        h1 = Habit(name="dup", description="a", periodicity="daily")
        h1.store(self.db)

        h2 = Habit(name="dup", description="b", periodicity="daily")
        with pytest.raises(sqlite3.IntegrityError):
            h2.store(self.db)


    def test_no_duplicate_event_same_day(self):
        d = date(2025, 11, 10) # date NOT used in setup
        add_habit_event(self.db, "test_habit", d)
        add_habit_event(self.db, "test_habit", d) # duplicate

        events = get_events_for_habit(self.db, "test_habit")
        assert events.count("2025-11-10") == 1
