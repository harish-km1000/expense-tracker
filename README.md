# Expense Tracker

A simple command-line expense tracker written in Python, with data stored in SQLite.

## Features
- Add an expense with amount, category, description and date
- View the most recent expenses
- Category-wise summary with totals
- Input validation for amounts
- Unit tests for the database logic

## Tech Used
- Python 3 (sqlite3, unittest standard libraries)
- SQL (CREATE TABLE, INSERT, SELECT with GROUP BY and ORDER BY)

## How to Run
```bash
python expense_tracker.py      # start the menu
python -m unittest -v          # run tests
