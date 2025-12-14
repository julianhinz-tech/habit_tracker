import questionary
from db import get_db, add_habit_event, delete_habit
from habit import Habit
from analyse import (
    list_all_habits,
    longest_streak_for_habit,
    longest_streak_overall
)
from datetime import date


def cli() -> None:
    """
    Main command-line interface loop.
    Handles creating habits, checking them off, and viewing statistics.
    """
    db = get_db()
    questionary.confirm("Welcome to the Habit Tracker. Are you ready to start?").ask()

    while True:
        choice = questionary.select(
            "What do you want to do?",
            choices=[
                "Create Habit",
                "Check off Habit",
                "Delete Habit",
                "List all Habits",
                "Show Habit stats",
                "Show longest streak overall",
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
        elif choice == "Show Habit stats":
            habit_stats_flow(db)
        elif choice == "Show longest streak overall":
            show_longest_overall_flow(db)
        elif choice == "Exit":
            print("Goodbye, have a nice day!")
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
    habit_name, streak = longest_streak_overall(db)
    if not habit_name:
        print("No streak data available yet.")
    else:
        print(f"Longest streak overall: '{habit_name}' with {streak} completions in a row.")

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
