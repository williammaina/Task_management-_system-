from datetime import datetime
import unittest


# Validation Functions

def validate_task_title(title):
    if title is None:
        print("Error: Task title cannot be empty.")
        return False

    if len(title.strip()) == 0:
        print("Error: Task title cannot be empty.")
        return False

    return True


def validate_task_description(description):
    if description is None:
        print("Error: Task description cannot be empty.")
        return False

    if len(description.strip()) == 0:
        print("Error: Task description cannot be empty.")
        return False

    return True


def validate_due_date(due_date):
    try:
        datetime.strptime(due_date, "%Y-%m-%d")
        return True
    except ValueError:
        print("Error: Invalid date format. Use YYYY-MM-DD.")
        return False


# Automated Tests

class TestTaskValidation(unittest.TestCase):

    def test_valid_title(self):
        self.assertTrue(validate_task_title("Complete Assignment"))

    def test_empty_title(self):
        self.assertFalse(validate_task_title(""))

    def test_whitespace_title(self):
        self.assertFalse(validate_task_title("   "))

    def test_none_title(self):
        self.assertFalse(validate_task_title(None))

    def test_valid_description(self):
        self.assertTrue(validate_task_description("Finish project report"))

    def test_empty_description(self):
        self.assertFalse(validate_task_description(""))

    def test_whitespace_description(self):
        self.assertFalse(validate_task_description("   "))

    def test_none_description(self):
        self.assertFalse(validate_task_description(None))

    def test_valid_due_date(self):
        self.assertTrue(validate_due_date("2026-12-31"))

    def test_invalid_due_date_format(self):
        self.assertFalse(validate_due_date("31-12-2026"))

    def test_invalid_due_date(self):
        self.assertFalse(validate_due_date("2026-02-30"))

    def test_empty_due_date(self):
        self.assertFalse(validate_due_date(""))


if __name__ == "__main__":
    unittest.main()