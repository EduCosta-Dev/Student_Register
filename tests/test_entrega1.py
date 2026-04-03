import io
import unittest
from contextlib import redirect_stdout
from unittest.mock import patch

from app.app import App
from business_rules.student import Student
from business_rules.teacher import Teacher


class TestEntrega1(unittest.TestCase):
    def test_student_average_is_calculated_with_two_notes(self):
        teacher = Teacher("Professor Teste")
        student = Student("Aluno Teste", teacher)

        student.add_note(7.0)
        student.add_note(9.0)

        self.assertEqual(student.get_average(), 8.0)

    def test_app_generates_classroom_report_for_two_students(self):
        user_inputs = [
            "1",
            "Professor Teste",
            "2",
            "Turma A",
            "7",
            "1",
            "3",
            "1",
            "Ana",
            "7",
            "8",
            "3",
            "1",
            "Bruno",
            "9",
            "10",
            "4",
            "1",
            "5",
        ]

        app = App()
        output = io.StringIO()

        with patch("builtins.input", side_effect=user_inputs):
            with redirect_stdout(output):
                app.run()

        report = output.getvalue()

        self.assertIn("=== RELATORIO DA TURMA ===", report)
        self.assertIn("Turma: Turma A", report)
        self.assertIn("Professor: Professor Teste", report)
        self.assertIn("Media da turma: 8.50", report)
        self.assertIn("Quantidade de alunos: 2", report)
        self.assertIn("Aluno com maior media da turma: Bruno (9.50)", report)
        self.assertIn("Aluno com menor media da turma: Ana (7.50)", report)
        self.assertIn("Encerrando o sistema.", report)

    def test_menu_always_shows_all_options(self):
        app = App()

        self.assertEqual(
            app._get_menu_options(),
            [
                "Registrar professor",
                "Registrar turma",
                "Registrar aluno",
                "Mostrar relatorio da turma",
                "Sair",
            ],
        )

    def test_menu_guides_user_when_teacher_is_missing(self):
        user_inputs = ["2", "5"]
        app = App()
        output = io.StringIO()

        with patch("builtins.input", side_effect=user_inputs):
            with redirect_stdout(output):
                app.run()

        report = output.getvalue()

        self.assertIn("Para registrar a turma, primeiro cadastre o professor.", report)
        self.assertIn("Encerrando o sistema.", report)

    def test_can_register_multiple_teachers(self):
        user_inputs = [
            "1",
            "Professor Teste",
            "1",
            "Professor Novo",
            "5",
        ]
        app = App()
        output = io.StringIO()

        with patch("builtins.input", side_effect=user_inputs):
            with redirect_stdout(output):
                app.run()

        report = output.getvalue()

        self.assertEqual(len(app.teachers), 2)
        self.assertEqual(app.teachers[0].name, "Professor Teste")
        self.assertEqual(app.teachers[1].name, "Professor Novo")

    def test_can_register_multiple_classrooms(self):
        user_inputs = [
            "1",
            "Professor Teste",
            "2",
            "Turma A",
            "7",
            "1",
            "2",
            "Turma B",
            "5",
            "1",
            "5",
        ]
        app = App()
        output = io.StringIO()

        with patch("builtins.input", side_effect=user_inputs):
            with redirect_stdout(output):
                app.run()

        report = output.getvalue()

        self.assertIn("Turma cadastrada com sucesso.", report)
        self.assertEqual(len(app.class_rooms), 2)
        self.assertEqual(app.class_rooms[0].name, "Turma A")
        self.assertEqual(app.class_rooms[1].name, "Turma B")

    def test_registering_more_than_classroom_limit_shows_message(self):
        user_inputs = [
            "1",
            "Professor Teste",
            "2",
            "Turma A",
            "2",
            "1",
            "3",
            "1",
            "Aluno 1",
            "7",
            "8",
            "3",
            "1",
            "Aluno 2",
            "7",
            "8",
            "3",
            "1",
            "Aluno 3",
            "7",
            "8",
            "5",
        ]
        app = App()
        output = io.StringIO()

        with patch("builtins.input", side_effect=user_inputs):
            with redirect_stdout(output):
                app.run()

        report = output.getvalue()

        self.assertIn("Cannot add more students. Maximum capacity reached.", report)
        self.assertEqual(len(app.class_rooms[0].students), 2)

    def test_student_and_report_choose_the_selected_classroom(self):
        user_inputs = [
            "1",
            "Professor A",
            "1",
            "Professor B",
            "2",
            "Turma A",
            "7",
            "1",
            "2",
            "Turma B",
            "7",
            "2",
            "3",
            "2",
            "Carlos",
            "5",
            "6",
            "3",
            "2",
            "Diana",
            "9",
            "10",
            "4",
            "2",
            "5",
        ]
        app = App()
        output = io.StringIO()

        with patch("builtins.input", side_effect=user_inputs):
            with redirect_stdout(output):
                app.run()

        report = output.getvalue()

        self.assertIn("Turma: Turma B", report)
        self.assertIn("Professor: Professor B", report)
        self.assertIn("Media da turma: 7.50", report)
        self.assertIn("Quantidade de alunos: 2", report)
        self.assertIn("Aluno com maior media da turma: Diana (9.50)", report)
        self.assertIn("Aluno com menor media da turma: Carlos (5.50)", report)
        self.assertEqual(len(app.class_rooms[0].students), 0)
        self.assertEqual(len(app.class_rooms[1].students), 2)
        self.assertEqual(app.class_rooms[0].teacher.name, "Professor A")
        self.assertEqual(app.class_rooms[1].teacher.name, "Professor B")

    def test_report_requires_at_least_two_students(self):
        user_inputs = [
            "1",
            "Professor Teste",
            "2",
            "Turma A",
            "7",
            "1",
            "3",
            "1",
            "Ana",
            "7",
            "8",
            "4",
            "1",
            "5",
        ]
        app = App()
        output = io.StringIO()

        with patch("builtins.input", side_effect=user_inputs):
            with redirect_stdout(output):
                app.run()

        report = output.getvalue()

        self.assertIn("Cadastre pelo menos 2 alunos para exibir as estatisticas da turma.", report)


if __name__ == "__main__":
    unittest.main()
