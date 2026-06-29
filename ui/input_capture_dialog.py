from PySide6.QtCore import Qt
from PySide6.QtWidgets import (
    QDialog,
    QLabel,
    QPushButton,
    QVBoxLayout
)


class InputCaptureDialog(QDialog):

    def __init__(self):
        super().__init__()

        self.selected_key = None

        self.setWindowTitle("Press Key")
        self.setFixedSize(350, 160)

        self.setFocusPolicy(Qt.StrongFocus)
        self.setFocus()

        layout = QVBoxLayout()

        self.label = QLabel(
            "Press any key..."
        )

        self.label.setAlignment(Qt.AlignCenter)

        layout.addWidget(self.label)

        self.ok_button = QPushButton("OK")

        self.ok_button.setEnabled(False)

        self.ok_button.clicked.connect(
            self.accept
        )

        layout.addWidget(self.ok_button)

        self.setLayout(layout)

    def showEvent(self, event):

        super().showEvent(event)

        self.activateWindow()
        self.raise_()
        self.setFocus()

    def keyPressEvent(self, event):

        if event.key() == Qt.Key_Escape:

            self.reject()
            return

        text = event.text()

        if text:

            self.selected_key = text.upper()

        else:

            self.selected_key = event.key()

        self.label.setText(
            f"Detected:\n\n{self.selected_key}"
        )

        self.ok_button.setEnabled(True)

    def get_key(self):

        return self.selected_key