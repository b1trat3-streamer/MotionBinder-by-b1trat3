from dataclasses import dataclass
from time import time


@dataclass
class InputEvent:

    timestamp: float

    device: str

    control: str

    event_type: str

    value: float = 1.0

    @staticmethod
    def keyboard(key):

        return InputEvent(
            timestamp=time(),
            device="Keyboard",
            control=key,
            event_type="press",
            value=1.0
        )