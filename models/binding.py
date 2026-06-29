from dataclasses import dataclass, asdict


@dataclass
class Binding:
    key: str
    device: str = "Right JoyCon"
    gesture: str = ""
    samples: int = 0

    def to_dict(self):
        return asdict(self)

    @staticmethod
    def from_dict(data):
        return Binding(
            key=data.get("key", ""),
            device=data.get("device", "Right JoyCon"),
            gesture=data.get("gesture", ""),
            samples=data.get("samples", 0)
        )