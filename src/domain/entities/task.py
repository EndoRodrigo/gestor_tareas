
from dataclasses import dataclass, field
from datetime import datetime


@dataclass
class Task:

    id: int | None
    title: str
    description: str = ""
    completed: bool = False
    created_at: datetime = field(
        default_factory=datetime.now
    )

    def validate(self):
        self.title = self.title.strip()

        if not self.title:
            raise ValueError("El título de la tarea es obligatorio")

    def __post_init__(self):
        self.validate()

    def complete(self):
        self.completed = True

    def reopen(self):
        self.completed = False
