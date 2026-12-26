import sqlite3
import unittest

from expense_tracker import add_expense, category_summary, get_connection, list_expenses, total_spent


class ExpenseTrackerTests(unittest.TestCase):
    def setUp(self):
        self.conn = get_connection(":memory:")

    def tearDown(self):
        self.conn.close()

    def test_add_and_list(self):
        add_expense(self.conn, 150, "food", "Lunch", "2026-12-01")
        rows = list_expenses(self.conn)
        self.assertEqual(len(rows), 1)
        self.assertEqual(rows[0][2], "Food")  # category is normalised to Title case

    def test_total_spent(self):
        add_expense(self.conn, 100, "Food", "", "2026-12-01")
        add_expense(self.conn, 50.5, "Travel", "", "2026-12-02")
        self.assertAlmostEqual(total_spent(self.conn), 150.5)

    def test_category_summary_groups_correctly(self):
        add_expense(self.conn, 100, "Food", "", "2026-12-01")
        add_expense(self.conn, 200, "food", "", "2026-12-02")
        add_expense(self.conn, 40, "Travel", "", "2026-12-03")
        summary = category_summary(self.conn)
        self.assertEqual(summary[0][0], "Food")
        self.assertAlmostEqual(summary[0][1], 300)
        self.assertEqual(summary[0][2], 2)

    def test_negative_amount_rejected(self):
        with self.assertRaises(sqlite3.IntegrityError):
            add_expense(self.conn, -10, "Food", "", "2026-12-01")

    def test_empty_database_total_is_zero(self):
        self.assertEqual(total_spent(self.conn), 0)


if __name__ == "__main__":
    unittest.main()
