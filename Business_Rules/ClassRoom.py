from datetime import datetime
import uuid
from .Student import Student
from .Teacher import Teacher


class Class_Room:
    def __init__(self, name: str, teacher: Teacher):
        if not name.strip():
            raise ValueError("Classroom name cannot be empty.")

        self.id = uuid.uuid4()
        self.name = name
        self.teacher = teacher
        self._max_students = 7
        self._min_students = 2
        self.students: list[Student] = []
        self._students_update: list[dict] = []

    def add_student(self, student: Student):
        if len(self.students) >= self._max_students:
            raise ValueError("Cannot add more students. Maximum capacity reached.")

        if student.teacher.id != self.teacher.id:
            raise ValueError("Student teacher must match the classroom teacher.")

        if self._student_exists(student):
            raise ValueError("Student with this ID already exists in the class.")

        self.students.append(student)

        update_record = {
            "timestamp": datetime.now(),
            "action": "add_student",
            "student_id": student.id,
            "student_name": student.name,
            "teacher_id": self.teacher.id,
            "teacher_name": self.teacher.name,
        }
        self._students_update.append(update_record)

    def remove_student(self, student: Student):
        if not self._student_exists(student):
            raise ValueError("Student does not exist in the class.")

        self.students.remove(student)

        update_record = {
            "timestamp": datetime.now(),
            "action": "remove_student",
            "student_id": student.id,
            "student_name": student.name,
            "teacher_id": self.teacher.id,
            "teacher_name": self.teacher.name,
        }
        self._students_update.append(update_record)

    def get_class_average(self) -> float:
        if len(self.students) < self._min_students:
            raise ValueError("The class must have at least 2 students.")

        averages = [student.get_average() for student in self.students]
        return sum(averages) / len(averages)

    def get_highest_average_student(self) -> Student:
        if len(self.students) < self._min_students:
            raise ValueError("The class must have at least 2 students.")

        return max(self.students, key=lambda student: student.get_average())

    def get_lowest_average_student(self) -> Student:
        if len(self.students) < self._min_students:
            raise ValueError("The class must have at least 2 students.")

        return min(self.students, key=lambda student: student.get_average())

    def get_students_history(self) -> list[dict]:
        return self._students_update.copy()

    def _student_exists(self, student: Student) -> bool:
        return any(s.id == student.id for s in self.students)
