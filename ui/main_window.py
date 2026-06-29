from PySide6.QtWidgets import (
    QMainWindow,
    QWidget,
    QLabel,
    QPushButton,
    QVBoxLayout
)

from models.binding import Binding
from services.binding_repository import BindingRepository
from ui.create_binding_dialog import CreateBindingDialog
from ui.train_dialog import TrainDialog
from ui.widgets.binding_table import BindingTable


class MainWindow(QMainWindow):

    def __init__(self):
        super().__init__()

        self.repository = BindingRepository()

        self.setWindowTitle("MotionBinder")
        self.resize(1000, 700)

        central_widget = QWidget()
        self.setCentralWidget(central_widget)

        self.main_layout = QVBoxLayout()
        central_widget.setLayout(self.main_layout)

        self.create_header()
        self.create_table()
        self.create_buttons()

        self.refresh_table()

    # -------------------------------------------------

    def create_header(self):

        title = QLabel("MotionBinder")

        title.setStyleSheet("""
            font-size:28px;
            font-weight:bold;
        """)

        self.main_layout.addWidget(title)

        subtitle = QLabel("Actions")

        subtitle.setStyleSheet("""
            font-size:18px;
            font-weight:bold;
        """)

        self.main_layout.addWidget(subtitle)

    # -------------------------------------------------

    def create_table(self):

        self.table = BindingTable()

        self.main_layout.addWidget(self.table)

    # -------------------------------------------------

    def create_buttons(self):

        self.add_button = QPushButton("+ New Action")

        self.add_button.clicked.connect(
            self.add_binding
        )

        self.main_layout.addWidget(self.add_button)

    # -------------------------------------------------

    def refresh_table(self):

        self.table.populate(
            self.repository.bindings,
            self.train_binding,
            self.edit_binding,
            self.delete_binding
        )

    # -------------------------------------------------

    def add_binding(self):

        dialog = CreateBindingDialog()

        if dialog.exec():

            key = dialog.get_data()

            if key:

                self.repository.add(
                    Binding(
                        key=key
                    )
                )

                self.refresh_table()

    # -------------------------------------------------

    def edit_binding(self, row):

        print(f"Edit action #{row}")

    # -------------------------------------------------

    def delete_binding(self, row):

        self.repository.remove(row)

        self.refresh_table()

    # -------------------------------------------------

    def train_binding(self, row):

        binding = self.repository.bindings[row]

        dialog = TrainDialog(binding)

        dialog.exec()