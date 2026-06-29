from PySide6.QtWidgets import (
    QDialog,
    QLabel,
    QPushButton,
    QVBoxLayout,
    QRadioButton,
    QButtonGroup,
    QHBoxLayout
)


class ChooseDeviceDialog(QDialog):

    def __init__(self):
        super().__init__()

        self.setWindowTitle("Choose Device")
        self.setFixedWidth(350)

        layout = QVBoxLayout()

        title = QLabel("Choose device for this gesture")

        title.setStyleSheet("""
            font-size:18px;
            font-weight:bold;
        """)

        layout.addWidget(title)

        self.group = QButtonGroup(self)

        self.right = QRadioButton("Right JoyCon")
        self.left = QRadioButton("Left JoyCon")
        self.pad = QRadioButton("Dance Pad")

        self.right.setChecked(True)

        self.group.addButton(self.right)
        self.group.addButton(self.left)
        self.group.addButton(self.pad)

        layout.addWidget(self.right)
        layout.addWidget(self.left)
        layout.addWidget(self.pad)

        buttons = QHBoxLayout()

        ok = QPushButton("Next")
        cancel = QPushButton("Cancel")

        ok.clicked.connect(self.accept)
        cancel.clicked.connect(self.reject)

        buttons.addWidget(ok)
        buttons.addWidget(cancel)

        layout.addLayout(buttons)

        self.setLayout(layout)

    def get_device(self):

        if self.right.isChecked():
            return "Right JoyCon"

        if self.left.isChecked():
            return "Left JoyCon"

        return "Dance Pad"