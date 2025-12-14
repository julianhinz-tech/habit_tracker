import sqlite3
from datetime import date
from typing import List, Tuple


def get_db(name: str = "main.db"):
    """
    Open (or create) an SQLite database and ensure all tables exist.

    :param name: database file name.
    :return: sqlite3.Connection object.
    :raises sqlite3.Error: if the database cannot be opened/created.
    """

    try:
        db = sqlite3.connect(name)
        db.execute("PRAGMA foreign_keys = ON;")
        create_tables(db)
        return db

    except sqlite3.Error as e:
        # For a small project printing is acceptable; alternatively re-raise.
        print(f"Database error while opening {name}: {e}")
        raise


def create_tables(db) -> None:
    """
    Create database tables if they do not exist yet.
    """
    cur = db.cursor()

    cur.execute(
        """
        CREATE TABLE IF NOT EXISTS habit (
            name TEXT PRIMARY KEY,
            description TEXT NOT NULL,
            periodicity TEXT NOT NULL,
            created_at TEXT NOT NULL
        )
        """
    )

    cur.execute(
        """
        CREATE TABLE IF NOT EXISTS habit_event (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            habit_name TEXT NOT NULL,
            event_date TEXT NOT NULL,
            FOREIGN KEY (habit_name) REFERENCES habit (name) ON DELETE CASCADE,
            UNIQUE (habit_name, event_date)
        )
        """
    )

    db.commit()

def add_habit(db, name: str, description: str, periodicity: str, created_at: date) -> None:
    """
    Insert a new habit into the database.

    : raises sqlite3.IntegrityError: If a habit with the same name already exists.
    """
    cur = db.cursor()
    try:
        cur.execute(
            "INSERT INTO habit (name, description, periodicity, created_at) VALUES (?, ?, ?, ?)",
            (name, description, periodicity, created_at.isoformat()),
        )
        db.commit()
    except sqlite3.IntegrityError:
        print(f"A habit with the name {name} already exists.")
        raise
    except sqlite3.Error as e:
        print(f"Database error while adding habit {name}: {e}")
        raise

def add_habit_event(db, habit_name: str, event_date: date) -> None:
    """
    Insert a completion event for a habit.
    """
    cur = db.cursor()
    try:
        cur.execute(
            "INSERT INTO habit_event (habit_name, event_date) VALUES (?, ?)",
            (habit_name, event_date.isoformat()),
        )
        db.commit()
    except sqlite3.IntegrityError:
        print("This habit was already checked off for that date.")
        return

def get_all_habits(db) -> List[Tuple[str, str, str, str]]:
    """
    Return all habits as a list of tuples:
    (name, description, periodicity, created_at_iso)
    """
    cur = db.cursor()
    cur.execute("SELECT name, description, periodicity, created_at FROM habit")
    return cur.fetchall()

def get_habits_by_periodicity(db, periodicity: str) -> List[Tuple[str, str, str, str]]:
    """
    Return all habits with a given periodicity.
    """
    cur = db.cursor()
    cur.execute(
        "SELECT name, description, periodicity, created_at FROM habit WHERE periodicity = ?",
        (periodicity.lower(),),
    )
    return cur.fetchall()

def get_events_for_habit(db, habit_name: str) -> List[str]:
    """
    Return the event dates (ISO strings) for the given habit, sorted ascending.
    """
    cur = db.cursor()
    cur.execute(
        "SELECT event_date FROM habit_event WHERE habit_name = ? ORDER BY event_date ASC",
        (habit_name,),
    )
    rows = cur.fetchall()
    return [row[0] for row in rows]

def delete_habit(db, name: str) -> bool:
    """
    Delete a habit and all its events.
    Return True if a habit was deleted, False if not found.
    """
    cur = db.cursor()
    cur.execute("DELETE FROM habit WHERE name = ?", (name,))
    db.commit()
    return cur.rowcount > 0
