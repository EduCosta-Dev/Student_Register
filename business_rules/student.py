from datetime import datetime
from .person import Person
from .teacher import Teacher


class Student(Person):
    def __init__(self, name: str, teacher: Teacher):
        super().__init__(name)
        self.teacher = teacher
        self.student_notes: list[float] = []
        self._student_notes_update: list[dict] = []

    def add_note(self, note: float):
        if not self._check_valid_note(note):
            raise ValueError("Invalid note. Note must be between 0 and 10.")

        if len(self.student_notes) >= 2:
            raise ValueError("Cannot add more than 2 notes.")

        self.student_notes.append(note)

        update_record = {
            "timestamp": datetime.now(),
            "action": "add_note",
            "note": note,
            "student_id": self.id,
            "student_name": self.name,
            "teacher_id": self.teacher.id,
            "teacher_name": self.teacher.name,
        }
        self._student_notes_update.append(update_record)

    def alter_note(self, old_note: float, new_note: float):
        if not self._check_existing_note(old_note):
            raise ValueError("Note not found.")

        if not self._check_valid_note(new_note):
            raise ValueError("Invalid note. Note must be between 0 and 10.")

        index = self.student_notes.index(old_note)
        self.student_notes[index] = new_note

        update_record = {
            "timestamp": datetime.now(),
            "action": "alter_note",
            "old_note": old_note,
            "new_note": new_note,
            "student_id": self.id,
            "student_name": self.name,
            "teacher_id": self.teacher.id,
            "teacher_name": self.teacher.name,
        }
        self._student_notes_update.append(update_record)

    def get_average(self) -> float:
        if len(self.student_notes) != 2:
            raise ValueError("Student must have exactly 2 notes.")
        return (self.student_notes[0] + self.student_notes[1]) / 2

    def get_notes_history(self) -> list[dict]:
        return self._student_notes_update.copy()

    def _check_valid_note(self, note: float) -> bool:
        return 0 <= note <= 10

    def _check_existing_note(self, note: float) -> bool:
        return note in self.student_notes
