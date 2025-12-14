# Habit Tracker (CLI Application)

This project is a simple command-line habit tracking tool written in Python.
It was developed as part of the module Object-Oriented and Functional Programming with Python and focuses on applying OOP concepts, working with a small database, and building a practical terminal application.

## What the Application does

### The program allows users to:

- Create new habits (name + description + periodicity)
- Record when a habit was completed
- View how often a habit has been completed
- Analyse existing streaks
- Delete habits
- Interact with a small menu in the terminal
- Store all data permanently in an SQLite database
- Run automated tests for the core functions

At this stage of the project, the focus is on basic functionality.

## Installation

Clone or download the project folder and install all dependencies
```shell
pip install -r requirements.txt
```
The project was developed using Python 3.12, but it should work with most modern Python versions.

## How to run the Application

This application uses questionary (prompt_toolkit) for interactive dialogs.
These libraries require a real system terminal (Windows PowerShell).
Please run the application via:

```shell
python main.py
```

from a real terminal opened inside the project directory and follow the instructions on screen.
Running via the PyCharm built-in console is not supported.

## Running the Tests

The project includes simple unit tests that check database operations and basic counter behaviour.
To execute them, run:

```shell
pytest .
```
A temporary test database is created automatically and removed again after tests.

## Technologies used
- Python (object-oriented and functional parts)
- SQLite3 (built-in database engine)
- Questionary (for CLI menus)
- Pytest (for unit testing)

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

## Important Note

This application uses questionary (prompt_toolkit) for interactive dialogs.
These libraries require a real system terminal (Windows PowerShell).
Please run the application via:

```shell
python main.py
```
from a terminal opened inside the project directory.

Running a program from the PyCharm built-in console is not supported and may lead to errors due to missing terminal features.

