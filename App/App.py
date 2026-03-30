from Business_Rules.Teacher import Teacher
from Business_Rules.Student import Student
from Business_Rules.ClassRoom import Class_Room
class App:
    def __init__(self):
        self.teacher = None
        self.classroom = None

    def run(self):
        self.teacher = Teacher(name=self._get_teacher_name())
        self.classroom = Class_Room(name="Entrega 1", teacher=self.teacher)
        quantity = self._get_students_quantity()

        for i in range(quantity):
            print(f"\n=== Cadastro do aluno {i + 1} ===")
            student = self._create_student()
            self.classroom.add_student(student)

        self._show_students_report()

    def _get_teacher_name(self) -> str:
        while True:
            name = input("Digite o nome do professor: ").strip()
            if name:
                return name
            print("O nome do professor nao pode ser vazio.")

    def _get_students_quantity(self) -> int:
        while True:
            try:
                quantity = int(input("Informe a quantidade de alunos (2 a 7): "))
                if 2 <= quantity <= 7:
                    return quantity
                print("Quantidade invalida. Digite um numero entre 2 e 7.")
            except ValueError:
                print("Entrada invalida. Digite um numero inteiro.")

    def _create_student(self) -> Student:
        if self.teacher is None:
            raise ValueError("Teacher not initialized.")

        name, note1, note2 = self._get_student_data()
        student = Student(name=name, teacher=self.teacher)
        student.add_note(note1)
        student.add_note(note2)
        return student

    def _get_student_data(self) -> tuple[str, float, float]:
        name = self._get_student_name()
        note1 = self._get_note("Digite a nota 1: ")
        note2 = self._get_note("Digite a nota 2: ")
        return name, note1, note2

    def _get_student_name(self) -> str:
        while True:
            name = input("Digite o nome do aluno: ").strip()
            if name:
                return name
            print("O nome do aluno nao pode ser vazio.")

    def _get_note(self, message: str) -> float:
        while True:
            try:
                note = float(input(message))
                if 0 <= note <= 10:
                    return note
                print("Nota invalida. Digite um valor entre 0 e 10.")
            except ValueError:
                print("Entrada invalida. Digite um numero.")

    def _show_students_report(self):
        if self.classroom is None:
            raise ValueError("Classroom not initialized.")

        print("\n=== RESULTADO FINAL ===")
        for student in self.classroom.students:
            print(f"Aluno: {student.name}")
            print(f"Nota 1: {student.student_notes[0]}")
            print(f"Nota 2: {student.student_notes[1]}")
            print(f"Media: {student.get_average():.1f}")
            print("-" * 30)
