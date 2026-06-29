from pynput import keyboard

from PySide6.QtCore import QObject, Signal

from models.input_event import InputEvent


class KeyboardInput(QObject):

    event_received = Signal(object)

    def __init__(self):
        super().__init__()

        self.listener = None

    # -------------------------------------------------

    def start(self):

        if self.listener is not None:
            return

        self.listener = keyboard.Listener(
            on_press=self.on_press
        )

        self.listener.start()

    # -------------------------------------------------

    def stop(self):

        if self.listener is None:
            return

        self.listener.stop()

        self.listener = None

    # -------------------------------------------------

    def on_press(self, key):

        key_name = self.convert_key(key)

        event = InputEvent.keyboard(
            key_name
        )

        self.event_received.emit(
            event
        )

    # -------------------------------------------------

    def convert_key(self, key):

        try:

            return key.char.upper()

        except AttributeError:

            return str(key).replace(
                "Key.",
                ""
            )