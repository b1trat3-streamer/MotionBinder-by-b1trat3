import json
from pathlib import Path

from models.binding import Binding


class BindingRepository:

    def __init__(self):

        self.file_path = Path("bindings.json")

        self.bindings = []

        self.load()

    def load(self):

        if not self.file_path.exists():

            self.bindings = [
                Binding("Q"),
                Binding("Left Mouse"),
                Binding("Space")
            ]

            self.save()

            return

        with open(self.file_path, "r", encoding="utf-8") as file:

            data = json.load(file)

        self.bindings = [
            Binding.from_dict(item)
            for item in data
        ]

    def save(self):

        with open(self.file_path, "w", encoding="utf-8") as file:

            json.dump(
                [binding.to_dict() for binding in self.bindings],
                file,
                indent=4,
                ensure_ascii=False
            )

    def add(self, binding):

        self.bindings.append(binding)

        self.save()

    def remove(self, index):

        if 0 <= index < len(self.bindings):

            self.bindings.pop(index)

            self.save()

    def update(self):

        self.save()