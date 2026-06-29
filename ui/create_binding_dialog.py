from PySide6.QtWidgets import (
    QDialog,
    QVBoxLayout,
    QLabel,
    QPushButton,
    QHBoxLayout,
    QLineEdit
)

from ui.input_capture_dialog import InputCaptureDialog


class CreateBindingDialog(QDialog):

    def __init__(self):
        super().__init__()

        self.setWindowTitle("New Action")
        self.setFixedWidth(420)

        layout = QVBoxLayout()

        # ---------- Action ----------

        layout.addWidget(QLabel("Action"))

        key_layout = QHBoxLayout()

        self.key_edit = QLineEdit()
        self.key_edit.setReadOnly(True)
        self.key_edit.setPlaceholderText("No key selected")

        self.capture_button = QPushButton("Press Key...")

        self.capture_button.clicked.connect(
            self.capture_key
        )

        key_layout.addWidget(self.key_edit)
        key_layout.addWidget(self.capture_button)

        layout.addLayout(key_layout)

        # ---------- Buttons ----------

        buttons = QHBoxLayout()

        self.create_button = QPushButton("Create")
        self.cancel_button = QPushButton("Cancel")

        self.create_button.clicked.connect(self.accept)
        self.cancel_button.clicked.connect(self.reject)

        buttons.addWidget(self.create_button)
        buttons.addWidget(self.cancel_button)

        layout.addLayout(buttons)

        self.setLayout(layout)

    def capture_key(self):

        dialog = InputCaptureDialog()

        if dialog.exec():

            self.key_edit.setText(
                str(dialog.get_key())
            )

    def get_data(self):

        return self.key_edit.text()