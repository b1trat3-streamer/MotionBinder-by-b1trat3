from PySide6.QtWidgets import (
    QDialog,
    QLabel,
    QVBoxLayout,
    QPushButton
)

from PySide6.QtCore import Qt

from services.input_capture import InputCapture
from data.key_registry import KEY_LOOKUP


class KeyCaptureDialog(QDialog):

    def __init__(self):

        super().__init__()

        self.capture = InputCapture()

        self.selected_key = None

        self.setWindowTitle("Press Key")

        self.setMinimumWidth(350)

        layout = QVBoxLayout()

        self.label = QLabel(
            "Press any key..."
        )

        layout.addWidget(
            self.label
        )

        self.ok_button = QPushButton("OK")

        self.ok_button.setEnabled(False)

        layout.addWidget(
            self.ok_button
        )

        self.setLayout(layout)

        self.capture.key_detected.connect(
            self.on_key_detected
        )

        self.ok_button.clicked.connect(
            self.accept
        )

    def keyPressEvent(self, event):

        self.capture.process_qt_key(
            event.key()
        )

    def on_key_detected(self, key_id):

        self.selected_key = key_id

        key = KEY_LOOKUP[key_id]

        self.label.setText(

            f"Detected:\n\n"

            f"{key.display_name}"

        )

        self.ok_button.setEnabled(True)

    def get_key(self):

        return self.selected_key