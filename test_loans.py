"""Unit tests for loans.py.

Run from this folder:  python -m unittest -v      (Windows: py -3 -m unittest -v)
"""
import unittest
from datetime import date

import loans


class DueDateTests(unittest.TestCase):
    def test_due_date_is_fourteen_days_after_borrowing(self):
        self.assertEqual(loans.due_date(date(2026, 3, 2)), date(2026, 3, 16))


class ShelfCodeTests(unittest.TestCase):
    def test_leading_the_is_ignored(self):
        self.assertEqual(loans.shelf_code("The Sample River"), "SAM")


class CanBorrowTests(unittest.TestCase):
    def test_member_with_two_loans_can_borrow(self):
        self.assertTrue(loans.can_borrow(2))

    def test_member_with_three_loans_cannot_borrow(self):
        self.assertFalse(loans.can_borrow(3))

    def test_negative_loan_count_raises_value_error(self):
        with self.assertRaises(ValueError):
            loans.can_borrow(-1)


class DaysLateTests(unittest.TestCase):
    def test_late_return_reports_whole_days_after_due_date(self):
        self.assertEqual(loans.days_late(date(2026, 3, 16), date(2026, 3, 19)), 3)

    def test_on_time_return_reports_zero_days_late(self):
        self.assertEqual(loans.days_late(date(2026, 3, 16), date(2026, 3, 16)), 0)

    def test_early_return_reports_zero_days_late(self):
        self.assertEqual(loans.days_late(date(2026, 3, 16), date(2026, 3, 14)), 0)


if __name__ == "__main__":
    unittest.main(verbosity=2)
