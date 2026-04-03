from business_rules.teacher import Teacher
from business_rules.student import Student
from business_rules.class_room import ClassRoom
from app.menu import Menu


class App:
    def __init__(self):
        self.teachers: list[Teacher] = []
        self.class_rooms: list[ClassRoom] = []

    def run(self):
        while True:
            menu = Menu(self._get_menu_options())
            menu.display()
            choice = menu.get_user_choice()

            if not self._execute_choice(choice):
                break

    def _get_menu_options(self) -> list[str]:
        return [
            "Registrar professor",
            "Registrar turma",
            "Registrar aluno",
            "Mostrar relatorio da turma",
            "Sair",
        ]

    def _execute_choice(self, choice: int) -> bool:
        selected_option = self._get_menu_options()[choice - 1]

        if selected_option == "Registrar professor":
            self.teachers.append(self._create_teacher())
            print("Professor cadastrado com sucesso.")
            return True

        if selected_option == "Registrar turma":
            if not self.teachers:
                print("Para registrar a turma, primeiro cadastre o professor.")
                return True

            try:
                class_room = self._create_class_room()
            except ValueError:
                return True

            if self._class_room_name_exists(class_room.name):
                print("Ja existe uma turma com esse nome.")
                return True

            self.class_rooms.append(class_room)
            print("Turma cadastrada com sucesso.")
            return True

        if selected_option == "Registrar aluno":
            if not self.teachers:
                print("Para registrar aluno, primeiro cadastre o professor.")
                return True

            if not self.class_rooms:
                print("Para registrar aluno, primeiro cadastre uma turma.")
                return True

            class_room = self._select_class_room("Selecione a turma para cadastrar o aluno:")
            if class_room is None:
                return True

            student = self._create_student(class_room.teacher)
            try:
                class_room.add_student(student)
            except ValueError as error:
                print(error)
                return True

            print("Aluno cadastrado com sucesso.")
            return True

        if selected_option == "Mostrar relatorio da turma":
            if not self.teachers:
                print("Para exibir o relatorio, primeiro cadastre o professor.")
                return True

            if not self.class_rooms:
                print("Para exibir o relatorio, primeiro cadastre uma turma.")
                return True

            class_room = self._select_class_room("Selecione a turma para exibir o relatorio:")
            if class_room is None:
                return True

            self._show_class_room_report(class_room)
            return True

        if selected_option == "Sair":
            print("Encerrando o sistema.")
            return False

        return True

    def _get_teacher_name(self) -> str:
        while True:
            name = input("Digite o nome do professor: ").strip()
            if name:
                return name
            print("O nome do professor nao pode ser vazio.")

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

    def _create_class_room(self) -> ClassRoom:
        class_room_name = self._get_class_room_name()
        max_students = self._get_class_room_size()
        teacher = self._select_teacher("Selecione o professor da turma:")
        if teacher is None:
            raise ValueError("Teacher not selected.")
        return ClassRoom(class_room_name, teacher, max_students)

    def _create_student(self, teacher: Teacher) -> Student:
        name, note1, note2 = self._get_student_data()
        student = Student(name=name, teacher=teacher)
        student.add_note(note1)
        student.add_note(note2)
        return student

    def _create_teacher(self) -> Teacher:
        teacher_name = self._get_teacher_name()
        return Teacher(name=teacher_name)

    def _class_room_name_exists(self, class_room_name: str) -> bool:
        return any(class_room.name == class_room_name for class_room in self.class_rooms)

    def _select_teacher(self, message: str) -> Teacher | None:
        print(message)
        options = [teacher.name for teacher in self.teachers]
        options.append("Cancelar")

        menu = Menu(options)
        menu.display()
        choice = menu.get_user_choice()

        if choice == len(options):
            print("Operacao cancelada.")
            return None

        return self.teachers[choice - 1]

    def _select_class_room(self, message: str) -> ClassRoom | None:
        print(message)
        options = [class_room.name for class_room in self.class_rooms]
        options.append("Cancelar")

        menu = Menu(options)
        menu.display()
        choice = menu.get_user_choice()

        if choice == len(options):
            print("Operacao cancelada.")
            return None

        return self.class_rooms[choice - 1]

    def _get_class_room_name(self) -> str:
        while True:
            class_room_name = input("Digite o nome da turma: ").strip()
            if class_room_name:
                return class_room_name
            print("O nome da turma nao pode ser vazio.")

    def _get_class_room_size(self) -> int:
        while True:
            try:
                class_room_size = int(input("Digite a quantidade maxima de alunos da turma (2 a 7): "))
                if 2 <= class_room_size <= 7:
                    return class_room_size
                print("Quantidade invalida. Digite um numero entre 2 e 7.")
            except ValueError:
                print("Entrada invalida. Digite um numero inteiro.")

    def _show_class_room_report(self, class_room: ClassRoom):
        if len(class_room.students) < 2:
            print("Cadastre pelo menos 2 alunos para exibir as estatisticas da turma.")
            return

        class_average = class_room.get_class_average()
        highest_average_student = class_room.get_highest_average_student()
        lowest_average_student = class_room.get_lowest_average_student()

        print("\n=== RELATORIO DA TURMA ===")
        print(f"Turma: {class_room.name}")
        print(f"Professor: {class_room.teacher.name}")
        print(f"Media da turma: {class_average:.2f}")
        print(f"Quantidade de alunos: {len(class_room.students)}")
        print(
            "Aluno com maior media da turma: "
            f"{highest_average_student.name} ({highest_average_student.get_average():.2f})"
        )
        print(
            "Aluno com menor media da turma: "
            f"{lowest_average_student.name} ({lowest_average_student.get_average():.2f})"
        )
