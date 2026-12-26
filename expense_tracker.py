import sqlite3
from datetime import date

DB_FILE = "expenses.db"


def get_connection(db_file=DB_FILE):
    """Open the database and create the expenses table if it does not exist."""
    conn = sqlite3.connect(db_file)
    conn.execute(
        """
        CREATE TABLE IF NOT EXISTS expenses (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            expense_date TEXT NOT NULL,
            category TEXT NOT NULL,
            description TEXT,
            amount REAL NOT NULL CHECK (amount > 0)
        )
        """
    )
    conn.commit()
    return conn


def add_expense(conn, amount, category, description="", expense_date=None):
    """Insert a new expense record."""
    if expense_date is None:
        expense_date = date.today().isoformat()
    conn.execute(
        "INSERT INTO expenses (expense_date, category, description, amount) VALUES (?, ?, ?, ?)",
        (expense_date, category.strip().title(), description.strip(), float(amount)),
    )
    conn.commit()


def list_expenses(conn, limit=20):
    """Return the most recent expenses, newest first."""
    cursor = conn.execute(
        "SELECT id, expense_date, category, description, amount "
        "FROM expenses ORDER BY expense_date DESC, id DESC LIMIT ?",
        (limit,),
    )
    return cursor.fetchall()


def category_summary(conn):
    """Return (category, total, count) for each category, highest total first."""
    cursor = conn.execute(
        "SELECT category, SUM(amount), COUNT(*) FROM expenses "
        "GROUP BY category ORDER BY SUM(amount) DESC"
    )
    return cursor.fetchall()


def total_spent(conn):
    """Return the sum of all expenses."""
    row = conn.execute("SELECT COALESCE(SUM(amount), 0) FROM expenses").fetchone()
    return row[0]


def _ask_amount():
    while True:
        raw = input("Amount (Rs): ").strip()
        try:
            value = float(raw)
            if value > 0:
                return value
            print("Amount 0-vida periya irukanum.")
        except ValueError:
            print("Number-ah type pannunga.")


def run_menu():
    conn = get_connection()
    while True:
        print("\n1. Add expense\n2. Show recent expenses\n3. Category summary\n4. Quit")
        choice = input("Choose (1-4): ").strip()

        if choice == "1":
            amount = _ask_amount()
            category = input("Category (Food, Travel, Bills, etc.): ").strip() or "Other"
            description = input("Description (optional): ")
            add_expense(conn, amount, category, description)
            print("Saved.")

        elif choice == "2":
            rows = list_expenses(conn)
            if not rows:
                print("Innum expense records illa.")
            for _id, d, cat, desc, amt in rows:
                print(f"{d} | {cat:<12} | Rs {amt:>8.2f} | {desc}")

        elif choice == "3":
            summary = category_summary(conn)
            if not summary:
                print("Innum expense records illa.")
            for cat, total, count in summary:
                print(f"{cat:<12} Rs {total:>10.2f}  ({count} entries)")
            print(f"Total spent: Rs {total_spent(conn):.2f}")

        elif choice == "4":
            conn.close()
            print("Bye!")
            break
        else:
            print("1 to 4 la oru number type pannunga.")


if __name__ == "__main__":
    run_menu()
