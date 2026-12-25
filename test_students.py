import io
import unittest
from contextlib import redirect_stdout
from datetime import date
from task1 import (create_students, add_student, delete_student,
                   find_birthdays, show_all, show_sorted)


class StudentTests(unittest.TestCase):
    def setUp(self):
        self.students = create_students()

    def test_initial_count(self):
        self.assertEqual(len(self.students), 10)

    def test_birthdays_ignore_year(self):
        self.assertEqual(find_birthdays(self.students, date(2026, 12, 25)),
                         ["Olena Petrenko", "Sofia Melnyk"])

    def test_no_birthdays(self):
        self.assertEqual(find_birthdays(self.students, date(2026, 1, 1)), [])

    def test_add_delete(self):
        add_student(self.students, " s11 ", "Bilan", "Oleh", "Ivanovych",
                    date(2008, 12, 25))
        self.assertIn("Oleh Bilan", find_birthdays(self.students, date(2026, 12, 25)))
        delete_student(self.students, "s11")
        self.assertEqual(len(self.students), 10)

    def test_duplicate(self):
        with self.assertRaises(ValueError):
            add_student(self.students, "S01", "Bilan", "Oleh", "Ivanovych",
                        date(2008, 1, 1))

    def test_empty_name(self):
        with self.assertRaises(ValueError):
            add_student(self.students, "S11", "", "Oleh", "Ivanovych",
                        date(2008, 1, 1))

    def test_future_date(self):
        with self.assertRaises(ValueError):
            add_student(self.students, "S11", "Bilan", "Oleh", "Ivanovych",
                        date(9999, 1, 1))

    def test_missing_id(self):
        with self.assertRaises(KeyError):
            delete_student(self.students, "S99")

    def test_sorted(self):
        reverse = dict(reversed(list(self.students.items())))
        out = io.StringIO()
        with redirect_stdout(out):
            show_sorted(reverse)
        self.assertEqual([line.split(":")[0] for line in out.getvalue().splitlines()],
                         sorted(reverse))

    def test_all_and_empty(self):
        out = io.StringIO()
        with redirect_stdout(out):
            show_all(self.students)
        self.assertEqual(len(out.getvalue().splitlines()), 10)
        out = io.StringIO()
        with redirect_stdout(out):
            show_sorted({})
        self.assertIn("empty", out.getvalue())


if __name__ == "__main__":
    unittest.main()
