from PySide6.QtWidgets import (
    QTableWidget,
    QTableWidgetItem,
    QPushButton,
    QHeaderView
)


class BindingTable(QTableWidget):

    def __init__(self):
        super().__init__()

        self.setColumnCount(5)

        self.setHorizontalHeaderLabels([
            "Action",
            "Gestures",
            "Train",
            "Edit",
            "Delete"
        ])

        self.horizontalHeader().setSectionResizeMode(
            QHeaderView.Stretch
        )

    def populate(
        self,
        bindings,
        train_callback,
        edit_callback,
        delete_callback
    ):

        self.setRowCount(len(bindings))

        for row, binding in enumerate(bindings):

            self.setItem(
                row,
                0,
                QTableWidgetItem(binding.key)
            )

            self.setItem(
                row,
                1,
                QTableWidgetItem(
                    str(binding.samples)
                )
            )

            train_button = QPushButton("Train")

            train_button.clicked.connect(
                lambda _, r=row: train_callback(r)
            )

            self.setCellWidget(
                row,
                2,
                train_button
            )

            edit_button = QPushButton("Edit")

            edit_button.clicked.connect(
                lambda _, r=row: edit_callback(r)
            )

            self.setCellWidget(
                row,
                3,
                edit_button
            )

            delete_button = QPushButton("🗑")

            delete_button.clicked.connect(
                lambda _, r=row: delete_callback(r)
            )

            self.setCellWidget(
                row,
                4,
                delete_button
            )