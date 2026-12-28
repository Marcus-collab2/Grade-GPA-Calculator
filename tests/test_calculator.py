"""Unit tests for calculations, validation and edge cases."""

import unittest

from calculator import (
    Category, Course, cumulative_gpa, letter_grade, number,
    required_grade, semester_gpa, weighted_grade,
)


class GradeTests(unittest.TestCase):
    def test_weighted_grade(self):
        self.assertAlmostEqual(weighted_grade([
            Category("Homework", 95, 20),
            Category("Midterm", 85, 30),
            Category("Final", 92, 50),
        ]), 90.5)

    def test_zero_weight(self):
        self.assertEqual(weighted_grade([Category("Exam", 80, 100),
                                        Category("Practice", 0, 0)]), 80)

    def test_decimal_weights(self):
        self.assertAlmostEqual(weighted_grade([Category("A", 80, 33.3),
                                              Category("B", 90, 66.7)]), 86.67)

    def test_incomplete_weights(self):
        with self.assertRaisesRegex(ValueError, "total 100"):
            weighted_grade([Category("Exam", 90, 80)])

    def test_excess_weights(self):
        with self.assertRaises(ValueError):
            weighted_grade([Category("A", 90, 70), Category("B", 80, 40)])

    def test_empty_categories(self):
        with self.assertRaises(ValueError):
            weighted_grade([])

    def test_letter_boundaries(self):
        for percent, expected in [(100, "A"), (90, "A"), (89.99, "B"),
                                  (80, "B"), (79.99, "C"), (70, "C"),
                                  (60, "D"), (59.99, "F"), (0, "F")]:
            with self.subTest(percent=percent):
                self.assertEqual(letter_grade(percent), expected)


class GPATests(unittest.TestCase):
    def test_credit_weighting(self):
        self.assertAlmostEqual(semester_gpa([Course("Math", 95, 4),
                                            Course("English", 85, 3)]), 25 / 7)

    def test_perfect_gpa(self):
        self.assertEqual(semester_gpa([Course("CS", 96, 3),
                                      Course("Math", 90, 4)]), 4.0)

    def test_failed_course_counts(self):
        self.assertEqual(semester_gpa([Course("CS", 90, 3),
                                      Course("Math", 50, 3)]), 2.0)

    def test_empty_courses(self):
        with self.assertRaises(ValueError):
            semester_gpa([])

    def test_cumulative_gpa(self):
        self.assertAlmostEqual(cumulative_gpa(3.0, 12, [Course("CS", 95, 3)]), 3.2)

    def test_first_semester(self):
        self.assertEqual(cumulative_gpa(0, 0, [Course("CS", 95, 3)]), 4.0)

    def test_invalid_previous_gpa(self):
        with self.assertRaises(ValueError):
            cumulative_gpa(4.1, 12, [Course("CS", 95, 3)])


class TargetTests(unittest.TestCase):
    def test_reachable_target(self):
        self.assertAlmostEqual(required_grade(85, 50, 90), 95)

    def test_impossible_target(self):
        self.assertGreater(required_grade(60, 80, 90), 100)

    def test_already_earned_target(self):
        self.assertEqual(required_grade(100, 80, 60), 0)

    def test_no_work_remaining(self):
        with self.assertRaises(ValueError):
            required_grade(90, 100, 90)


class ValidationTests(unittest.TestCase):
    def test_invalid_numbers(self):
        for bad in ["abc", None, float("nan"), float("inf"), True, -1, 101]:
            with self.subTest(bad=bad):
                with self.assertRaises(ValueError):
                    number(bad, "Score", 0, 100)

    def test_blank_names(self):
        with self.assertRaises(ValueError):
            Category(" ", 90, 100)
        with self.assertRaises(ValueError):
            Course("", 90, 3)

    def test_zero_credits(self):
        with self.assertRaises(ValueError):
            Course("Math", 90, 0)

    def test_out_of_range_grade_and_weight(self):
        with self.assertRaises(ValueError):
            Category("Exam", 110, 100)
        with self.assertRaises(ValueError):
            Category("Exam", 90, -1)
        with self.assertRaises(ValueError):
            Course("Math", -5, 3)


if __name__ == "__main__":
    unittest.main()
