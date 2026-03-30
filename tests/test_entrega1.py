import io
import unittest
from contextlib import redirect_stdout
from unittest.mock import patch

from App.App import App
from Business_Rules.Student import Student
from Business_Rules.Teacher import Teacher


class TestEntrega1(unittest.TestCase):
    def test_student_average_is_calculated_with_two_notes(self):
        teacher = Teacher("Professor Teste")
        student = Student("Aluno Teste", teacher)

        student.add_note(7.0)
        student.add_note(9.0)

        self.assertEqual(student.get_average(), 8.0)

    def test_app_generates_final_report_for_two_students(self):
        user_inputs = [
            "Professor Teste",
            "2",
            "Ana",
            "7",
            "8",
            "Bruno",
            "9",
            "10",
        ]

        app = App()
        output = io.StringIO()

        with patch("builtins.input", side_effect=user_inputs):
            with redirect_stdout(output):
                app.run()

        report = output.getvalue()

        self.assertIn("=== RESULTADO FINAL ===", report)
        self.assertIn("Aluno: Ana", report)
        self.assertIn("Media: 7.5", report)
        self.assertIn("Aluno: Bruno", report)
        self.assertIn("Media: 9.5", report)

    def test_quantity_validation_retries_until_valid_number(self):
        app = App()

        with patch("builtins.input", side_effect=["1", "8", "3"]):
            quantity = app._get_students_quantity()

        self.assertEqual(quantity, 3)


if __name__ == "__main__":
    unittest.main()
