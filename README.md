# Habit Tracker (CLI Application)

This project is a command-line habit tracking application written in Python.
It was developed as part of the module **Object-Oriented and Functional Programming with Python**.

The goal of the project is to help users define habits, record their completion, and analyse habit consistency over time using streak calculations.

The application deliberately uses a **command-line interface (CLI)** to focus on software structure, data persistence, and analytical logic rather than a graphical UI.

## What the Application does

### Features:

- Create new habits (name + description + periodicity)
- Record habit completions
- Analyse habit streaks (daily and weekly)
- View the longest streak per habit
- View the longest streak overall and per periodicity
- Delete existing habits
- Load predefined demo data (4 weeks)
- Store all data persistently using SQLite
- Run automated unit tests

## Installation

Clone or download the repository and install the required dependencies:
```shell
pip install -r requirements.txt
```
The project was developed using Python 3.12, but it should work with most modern Python versions.

## Running the Application (CLI)

This application uses questionary (prompt_toolkit) for interactive dialogs.
These libraries require a real system terminal.

Please run the application from the project directory using:

```shell
python main.py
```

Recommended terminals:
- Windows PowerShell
- Windows Terminal
- PyCharm Terminal (not Python Console)

## Demo / Seed Data (4 weeks)
For demonstration and testing purposes, the application provides predefined demo data.

The demo data includes:
- 3 daily habits
- 2 weekly habits
- 4 weeks of realistic time-series completion data
- Intentional gaps to demonstrate streak breaks

To load the demo data:
1. Start the application
2. Select "Load demo data (4 weeks)" from the menu

The demo data can be loaded multiple times safely.

## Analytics
The analytics module provides functions to:
- Calculate the longest streak for a specific habit
- Calculate the longest streak across all habits
- Respect habit periodicity (daily vs. weekly)

The analytical logic is separated from the database und CLI code to improve testability and maintainability.

## Running the Tests

The project includes automated unit tests using pytest.

To execute the tests, run:

```shell
pytest
```
During the testing:
- A temporary test database is created
- Test data is inserted programmatically
- The database is removed after the tests finish

## Screenshots
Screenshots are included to demonstrate functionality and test results.

### CLI Menu
![CLI Menu](docs/screenshots/01_cli_menu.png)


### Demo Data Loaded
![Load Demo Data](docs/screenshots/02_load_demo_data.png)

### Analytics Output
![Habit Streak](docs/screenshots/03_habit_streak.png)

### Pytest Results
![Pytest Results](docs/screenshots/04_pytest_results.png)

Screenshots can be found in the docs/screenshots/directory.

## Project Structure
```
project/
│
├── main.py # Entry point and CLI menu
├── habit.py # Habit class
├── db.py # Database handling and table creation
├── analyse.py # Simple analysis utilities
├── test_project.py # Unit tests
├── requirements.txt # Dependencies
└── README.md # Documentation
```

## Development Status
This repository represents the Phase 3 work-in-progress version of the project. The focus is on correctness, structure, and clarity rather than feature completeness.


## Technologies used
- Python (object-oriented and functional programming)
- SQLite3 (built-in database engine)
- Questionary (for CLI menus)
- Pytest (for unit testing)


## Important Note

This application uses questionary (prompt_toolkit) for interactive dialogs.
These libraries require a real system terminal (Windows PowerShell).
Please run the application via:

```shell
python main.py
```
from a terminal opened inside the project directory.

Running a program from the PyCharm built-in console is not supported and may lead to errors due to missing terminal features.

