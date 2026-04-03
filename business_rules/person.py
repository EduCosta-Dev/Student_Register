import uuid

class Person:
    def __init__(self, name: str):
        if not name.strip():
            raise ValueError("Name cannot be empty.")

        self.id = uuid.uuid4()
        self.name = name
