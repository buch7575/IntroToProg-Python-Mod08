# ------------------------------------------------------------------------------- #
# Title: Test Data Classes Module
# # Description: A collection of tests for the data classes module
# ChangeLog: (Who, When, What)
# RRoot,1.5.2030,Created Script
# Ed Buchmayer, 12/6/2025, Updated tests for EmployeeRatings
# ------------------------------------------------------------------------------- #

import unittest
from data_classes import Person, Employee


class TestPerson(unittest.TestCase):

    def test_person_init(self):  # Tests the constructor
        person = Person("John", "Doe")
        self.assertEqual(person.first_name, "John")
        self.assertEqual(person.last_name, "Doe")

    def test_person_invalid_name(self):  # Test the first and last name validations
        # Invalid first name
        with self.assertRaises(ValueError):
            Person("123", "Doe")
        # Invalid last name
        with self.assertRaises(ValueError):
            Person("John", "123")

    def test_person_str(self):  # Tests the __str__() magic method
        person = Person("John", "Doe")
        self.assertEqual(str(person), "John,Doe")


class TestEmployee(unittest.TestCase):

    def test_employee_init_defaults(self):  # Tests the constructor and default values
        employee = Employee("Alice", "Smith")
        self.assertEqual(employee.first_name, "Alice")
        self.assertEqual(employee.last_name, "Smith")
        # Default review date and rating from data_classes.py
        self.assertEqual(employee.review_date, "1900-01-01")
        self.assertEqual(employee.review_rating, 3)

    def test_employee_invalid_review_date(self):  # Test invalid date format
        # Bad date format should raise ValueError
        with self.assertRaises(ValueError):
            Employee("Bob", "Johnson", review_date="2025/01/01", review_rating=3)

    def test_employee_invalid_review_rating(self):  # Test rating validation (must be 1–5)
        # Rating outside 1–5 should raise ValueError
        with self.assertRaises(ValueError):
            Employee("Bob", "Johnson", review_date="2025-01-01", review_rating=6)
        with self.assertRaises(ValueError):
            Employee("Bob", "Johnson", review_date="2025-01-01", review_rating=0)

    def test_employee_str(self):  # Tests the __str__() magic method
        employee = Employee("Eve", "Brown", review_date="2025-12-06", review_rating=5)
        self.assertEqual(str(employee), "Eve,Brown,2025-12-06,5")


if __name__ == '__main__':
    unittest.main()