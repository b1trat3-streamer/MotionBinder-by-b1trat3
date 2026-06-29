from models.key_definition import KeyDefinition


KEYBOARD_KEYS = []

# A-Z
for letter in "ABCDEFGHIJKLMNOPQRSTUVWXYZ":
    KEYBOARD_KEYS.append(
        KeyDefinition(
            id=letter.lower(),
            display_name=letter,
            key_type="keyboard"
        )
    )

# 0-9
for digit in "0123456789":
    KEYBOARD_KEYS.append(
        KeyDefinition(
            id=digit,
            display_name=digit,
            key_type="keyboard"
        )
    )

# F1-F24
for i in range(1, 25):
    KEYBOARD_KEYS.append(
        KeyDefinition(
            id=f"f{i}",
            display_name=f"F{i}",
            key_type="keyboard"
        )
    )

SPECIAL_KEYS = [

    ("space", "Space"),
    ("enter", "Enter"),
    ("escape", "Escape"),
    ("tab", "Tab"),
    ("backspace", "Backspace"),

    ("left_shift", "Left Shift"),
    ("right_shift", "Right Shift"),

    ("left_ctrl", "Left Ctrl"),
    ("right_ctrl", "Right Ctrl"),

    ("left_alt", "Left Alt"),
    ("right_alt", "Right Alt"),

    ("caps_lock", "Caps Lock"),

    ("insert", "Insert"),
    ("delete", "Delete"),

    ("home", "Home"),
    ("end", "End"),

    ("page_up", "Page Up"),
    ("page_down", "Page Down"),

    ("up", "Arrow Up"),
    ("down", "Arrow Down"),
    ("left", "Arrow Left"),
    ("right", "Arrow Right"),

    ("print_screen", "Print Screen"),
    ("scroll_lock", "Scroll Lock"),
    ("pause", "Pause"),

    ("num_lock", "Num Lock"),

]

for key_id, display in SPECIAL_KEYS:

    KEYBOARD_KEYS.append(
        KeyDefinition(
            id=key_id,
            display_name=display,
            key_type="keyboard"
        )
    )

# NumPad

for i in range(10):

    KEYBOARD_KEYS.append(
        KeyDefinition(
            id=f"num{i}",
            display_name=f"NumPad {i}",
            key_type="keyboard"
        )
    )

MOUSE_KEYS = [

    KeyDefinition(
        id="mouse_left",
        display_name="Left Mouse",
        key_type="mouse"
    ),

    KeyDefinition(
        id="mouse_right",
        display_name="Right Mouse",
        key_type="mouse"
    ),

    KeyDefinition(
        id="mouse_middle",
        display_name="Middle Mouse",
        key_type="mouse"
    ),

    KeyDefinition(
        id="mouse_x1",
        display_name="Mouse Button 4",
        key_type="mouse"
    ),

    KeyDefinition(
        id="mouse_x2",
        display_name="Mouse Button 5",
        key_type="mouse"
    )

]

ALL_KEYS = KEYBOARD_KEYS + MOUSE_KEYS

KEY_LOOKUP = {
    key.id: key
    for key in ALL_KEYS
}