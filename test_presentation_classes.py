# ------------------------------------------------------------------------------- #
# Title: Test Presentation Classes Module
# # Description: A collection of tests for the presentation classes module
# ChangeLog: (Who, When, What)
# RRoot,1.5.2030,Created Script
# Ed Buchmayer, 12/6/2025, Updated tests for EmployeeRatings
# ------------------------------------------------------------------------------- #

import unittest
from unittest.mock import patch
from io import StringIO

from presentation_classes import IO
from data_classes import Employee


class TestIO(unittest.TestCase):

    def setUp(self):
        # This will hold Employee objects added by input_employee_data
        self.employee_data = []

    def test_input_menu_choice_valid(self):
        """User enters a valid menu choice; should be returned unchanged."""
        with patch('builtins.input', return_value='2'):
            choice = IO.input_menu_choice()
            self.assertEqual(choice, '2')

    def test_input_menu_choice_invalid(self):
        """
        User enters an invalid menu choice.
        Function prints an error and returns the default '0'.
        """
        with patch('builtins.input', return_value='9'):
            # Capture stdout just to avoid clutter; we don't have to assert on it
            with patch('sys.stdout', new_callable=StringIO):
                choice = IO.input_menu_choice()
        self.assertEqual(choice, '0')

    def test_input_employee_data_valid(self):
        """
        Simulate valid input for an employee:
        first name, last name, review date, rating (1–5).
        """
        inputs = ['John', 'Doe', '2030-01-01', '5']
        with patch('builtins.input', side_effect=inputs):
            IO.input_employee_data(self.employee_data, Employee)

        # One employee should have been added
        self.assertEqual(len(self.employee_data), 1)
        emp = self.employee_data[0]
        self.assertEqual(emp.first_name, 'John')
        self.assertEqual(emp.last_name, 'Doe')
        self.assertEqual(emp.review_date, '2030-01-01')
        self.assertEqual(emp.review_rating, 5)

    def test_input_employee_data_invalid_rating_not_int(self):
        """
        If the rating cannot be converted to int, a ValueError is raised
        inside the method and handled, so no employee should be added.
        """
        inputs = ['Alice', 'Smith', '2030-01-01', 'invalid']
        with patch('builtins.input', side_effect=inputs):
            with patch('sys.stdout', new_callable=StringIO):
                IO.input_employee_data(self.employee_data, Employee)

        # Still no employees added
        self.assertEqual(len(self.employee_data), 0)

    def test_input_employee_data_invalid_rating_out_of_range(self):
        """
        If the rating is converted to int but not in 1–5,
        the Employee.review_rating setter raises ValueError and is handled,
        so no employee should be added.
        """
        inputs = ['Bob', 'Johnson', '2030-01-01', '6']  # 6 is out of range
        with patch('builtins.input', side_effect=inputs):
            with patch('sys.stdout', new_callable=StringIO):
                IO.input_employee_data(self.employee_data, Employee)

        # Still no employees added
        self.assertEqual(len(self.employee_data), 0)


if __name__ == "__main__":
    unittest.main()