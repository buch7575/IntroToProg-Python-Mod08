# ------------------------------------------------------------------------------- #
# Title: Test Processing Classes Module
# # Description: A collection of tests for the processing classes module
# ChangeLog: (Who, When, What)
# RRoot,1.5.2030,Created Script
# Ed Buchmayer, 12/6/2025, Updated tests for EmployeeRatings
# ------------------------------------------------------------------------------- #

import unittest
import tempfile
import json

import data_classes as data
from processing_classes import FileProcessor


class TestFileProcessor(unittest.TestCase):

    def setUp(self):
        # Create a temporary file for testing
        self.temp_file = tempfile.NamedTemporaryFile(delete=False)
        self.temp_file_name = self.temp_file.name
        self.employee_data = []

    def tearDown(self):
        # Clean up and close the temporary file
        self.temp_file.close()

    def test_read_employee_data_from_file(self):
        """Test that employee data is correctly read from a JSON file into Employee objects."""

        # Sample data in the format expected by FileProcessor.read_employee_data_from_file
        sample_data = [
            {"FirstName": "John", "LastName": "Doe", "ReviewDate": "2030-01-01", "ReviewRating": 5},
            {"FirstName": "Alice", "LastName": "Smith", "ReviewDate": "2030-06-15", "ReviewRating": 3},
        ]

        # Write the sample data to the temporary file
        with open(self.temp_file_name, "w") as file:
            json.dump(sample_data, file)

        # Call the method under test
        FileProcessor.read_employee_data_from_file(
            file_name=self.temp_file_name,
            employee_data=self.employee_data,
            employee_type=data.Employee  # pass the Employee class
        )

        # Assertions
        self.assertEqual(len(self.employee_data), len(sample_data))

        first_emp = self.employee_data[0]
        self.assertIsInstance(first_emp, data.Employee)
        self.assertEqual(first_emp.first_name, "John")
        self.assertEqual(first_emp.last_name, "Doe")
        self.assertEqual(first_emp.review_date, "2030-01-01")
        self.assertEqual(first_emp.review_rating, 5)

        second_emp = self.employee_data[1]
        self.assertIsInstance(second_emp, data.Employee)
        self.assertEqual(second_emp.first_name, "Alice")
        self.assertEqual(second_emp.last_name, "Smith")
        self.assertEqual(second_emp.review_date, "2030-06-15")
        self.assertEqual(second_emp.review_rating, 3)

    def test_write_employee_data_to_file(self):
        """Test that Employee objects are correctly written to a JSON file."""

        # Create some Employee objects
        emp1 = data.Employee("John", "Doe", "2030-01-01", 5)
        emp2 = data.Employee("Alice", "Smith", "2030-06-15", 3)
        employee_list = [emp1, emp2]

        # Call the method under test
        FileProcessor.write_employee_data_to_file(
            file_name=self.temp_file_name,
            employee_data=employee_list
        )

        # Read back the JSON and verify its structure and values
        with open(self.temp_file_name, "r") as file:
            loaded_data = json.load(file)

        self.assertEqual(len(loaded_data), 2)

        self.assertEqual(
            loaded_data[0],
            {
                "FirstName": "John",
                "LastName": "Doe",
                "ReviewDate": "2030-01-01",
                "ReviewRating": 5,
            },
        )
        self.assertEqual(
            loaded_data[1],
            {
                "FirstName": "Alice",
                "LastName": "Smith",
                "ReviewDate": "2030-06-15",
                "ReviewRating": 3,
            },
        )


if __name__ == "__main__":
    unittest.main()