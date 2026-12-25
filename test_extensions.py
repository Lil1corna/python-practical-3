import unittest
from task1 import create_students
from task2 import students_by_month, month_counts


class ExtensionTests(unittest.TestCase):
    def test_december(self):
        self.assertEqual(list(students_by_month(create_students(), 12)),
                         ["S01", "S05"])

    def test_empty_month(self):
        self.assertEqual(students_by_month(create_students(), 1), {})

    def test_invalid_month(self):
        for month in (0, 13):
            with self.subTest(month=month), self.assertRaises(ValueError):
                students_by_month(create_students(), month)

    def test_counts(self):
        counts = month_counts(create_students())
        self.assertEqual(len(counts), 12)
        self.assertEqual(counts[12], 2)
        self.assertEqual(sum(counts.values()), 10)

    def test_empty_counts(self):
        self.assertEqual(list(month_counts({}).values()), [0] * 12)


if __name__ == "__main__":
    unittest.main()
