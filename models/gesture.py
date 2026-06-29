from dataclasses import dataclass, field
from typing import List

from models.input_event import InputEvent


@dataclass
class Gesture:

    name: str

    events: List[InputEvent] = field(default_factory=list)

    trained: bool = False

    @property
    def samples(self):

        return len(self.events)