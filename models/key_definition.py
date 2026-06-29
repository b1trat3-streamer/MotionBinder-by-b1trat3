from dataclasses import dataclass


@dataclass(frozen=True)
class KeyDefinition:

    id: str
    display_name: str
    key_type: str