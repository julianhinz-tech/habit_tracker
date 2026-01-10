import questionary
import sqlite3
from db import get_db, add_habit_event, delete_habit
from habit import Habit
from analyse import (
    list_all_habits,
    longest_streak_for_habit,
    longest_streak_overall,
    longest_streak_overall_by_periodicity,
    list_habits_by_periodicity,
)
from datetime import date
from seed import seed_demo_data


def cli() -> None:
    """
    Main command-line interface loop.
    Handles creating habits, checking them off, and viewing statistics.
    """
    db = get_db()
    ready = questionary.confirm("Welcome to the Habit Tracker. Are you ready to start?").ask()
    if not ready:
        print("Okay - exiting. See you next time!")
        db.close()
        return

    while True:
        choice = questionary.select(
            "What do you want to do?",
            choices=[
                "Create Habit",
                "Check off Habit",
                "Delete Habit",
                "List all Habits",
                "List Habits by Periodicity",
                "Show Habit stats",
                "Show longest streak overall",
                "Load demo data (4 weeks)",
                "Exit",
            ],
        ).ask()

        if choice == "Create Habit":
            create_habit_flow(db)
        elif choice == "Check off Habit":
            check_off_flow(db)
        elif choice == "Delete Habit":
            delete_habit_flow(db)
        elif choice == "List all Habits":
            list_habits_flow(db)
        elif choice == "List Habits by Periodicity":
            list_habits_by_periodicity_flow(db)
        elif choice == "Show Habit stats":
            habit_stats_flow(db)
        elif choice == "Show longest streak overall":
            show_longest_overall_flow(db)
        elif choice == "Load demo data (4 weeks)":
            seed_demo_data_flow(db)
        elif choice == "Exit":
            print("Goodbye, have a nice day!")
            db.close()
            break
        else:
            print("Invalid choice.")


def create_habit_flow(db) -> None:
    name = questionary.text("Habit Name:").ask()
    description = questionary.text("Habit Description:").ask()
    periodicity = questionary.select(
        "How often?",
        choices=["daily", "weekly"],
    ).ask()

    try:
        habit = Habit(name=name, description=description, periodicity=periodicity)
        habit.store(db)
        print(f"Habit {habit.name} created")
    except ValueError as e:
        print(f"Input Error: {e}")
    except sqlite3.IntegrityError:
        print (f"Habit {habit.name} already exists. Please choose a different name.")
    except Exception:
        # Detailed DB Error war already printed in db.add_habit
        print("Habit could not be created due to an internal Error.")


def check_off_flow(db) -> None:
    habits = [row[0] for row in list_all_habits(db)]
    if not habits:
        print("No habits available.")
        return

    name = questionary.select(
        "Which habit do you want to check off?",
        choices=habits
    ).ask()

    try:
        add_habit_event(db, habit_name=name, event_date=date.today())
        print(f"Habit {name} checked off for today.")
    except Exception:
        print("Could not record this completion event.")


def list_habits_flow(db) -> None:
    habits = list_all_habits(db)
    if not habits:
        print("No Habits defined yet.")
        return

    print("Current Habits:")
    for name, description, periodicity, created_at in habits:
        print(f" - {name} | {description} | {periodicity} (since {created_at})")


def list_habits_by_periodicity_flow(db) -> None:
    periodicity = questionary.select(
        "Which periodicity do you want to list?",
        choices=["daily", "weekly"],
    ).ask()

    habits = list_habits_by_periodicity(db, periodicity)
    if not habits:
        print(f"No {periodicity} habits found.")
        return

    print(f"{periodicity.capitalize()} habits:")
    for name, description, periodicity, created_at in habits:
        print(f" - {name} | {description} (since {created_at})")


def habit_stats_flow(db) -> None:
    habits= list_all_habits(db)
    if not habits:
        print("No Habits available.")
        return

    choices = [h[0] for h in habits]
    name = questionary.select("Show stats for which habit?", choices=choices).ask()

    habit_dict = {h[0]: h for h in habits}

    _, _, periodicity, _ = habit_dict[name]
    streak = longest_streak_for_habit(db, name, periodicity)
    print(f"Longest streak for '{name}' ({periodicity}): {streak}")


def show_longest_overall_flow(db) -> None:
    choice = questionary.select(
        "Longest streak - what do you want to see?",
        choices=["overall", "daily only", "weekly only"],
    ).ask()

    if choice == "overall":
        habit_name, streak = longest_streak_overall(db)
        label = "overall"
    elif choice == "daily only":
        habit_name, streak = longest_streak_overall_by_periodicity(db, "daily")
        label = "daily"
    else:
        habit_name, streak = longest_streak_overall_by_periodicity(db, "weekly")
        label = "weekly"

    if not habit_name:
        print(f"No streak data available yet. ({label}).")
    else:
        print(f"Longest streak ({label}): '{habit_name}' with {streak} completions in a row.")


def seed_demo_data_flow(db) -> None:
    """
    Load realistic demo data for 4 weeks (daily + weekly habits).
    Safe to run multiple times (duplicates are ignored).
    """
    try:
        seed_demo_data(db)
        print("Demo data (4 weeks) loaded successfully.")
        print("Tip: Use 'List all Habits' and 'Show longest streak overall' to see results.")
    except Exception:
        print("Could not load demo data due to an internal Error.")


def delete_habit_flow(db) -> None:
    habits = [row[0] for row in list_all_habits(db)]
    if not habits:
        print("No habits available.")
        return

    name = questionary.select("Which habit do you want to delete?", choices=habits).ask()

    if not name:
        print("No habit name entered.")
        return

    success = delete_habit(db, name)
    if success:
        print(f"Habit {name} deleted.")
    else:
        print(f"No habit named {name} exists.")


if __name__ == "__main__":
    cli()
