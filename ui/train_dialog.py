from PySide6.QtCore import Qt
from PySide6.QtWidgets import (
    QDialog,
    QLabel,
    QPushButton,
    QVBoxLayout,
    QFrame,
    QListWidget,
    QMessageBox
)

from services.recording_session import RecordingSession
from services.keyboard_input import KeyboardInput


class TrainDialog(QDialog):

    def __init__(self, binding):
        super().__init__()

        self.binding = binding

        self.session = RecordingSession()

        self.keyboard = KeyboardInput()

        self.session.connect_input_source(
            self.keyboard
        )

        self.setWindowTitle("Train Action")
        self.resize(620, 560)

        layout = QVBoxLayout()

        # -------------------------------------------------
        # Action
        # -------------------------------------------------

        title = QLabel("Action")
        title.setStyleSheet("""
            font-size:18px;
            font-weight:bold;
        """)

        layout.addWidget(title)

        self.action_label = QLabel(binding.key)
        self.action_label.setStyleSheet("""
            font-size:24px;
            padding-bottom:10px;
        """)

        layout.addWidget(self.action_label)

        separator = QFrame()
        separator.setFrameShape(QFrame.HLine)
        layout.addWidget(separator)

        # -------------------------------------------------
        # Status
        # -------------------------------------------------

        status_title = QLabel("Status")
        status_title.setStyleSheet("""
            font-size:18px;
            font-weight:bold;
        """)

        layout.addWidget(status_title)

        self.status_label = QLabel("Idle")

        self.status_label.setAlignment(Qt.AlignCenter)

        self.status_label.setStyleSheet("""
            font-size:20px;
            color:green;
        """)

        layout.addWidget(self.status_label)

        # -------------------------------------------------
        # Events
        # -------------------------------------------------

        events_title = QLabel("Captured Events")

        events_title.setStyleSheet("""
            font-size:18px;
            font-weight:bold;
        """)

        layout.addWidget(events_title)

        self.counter_label = QLabel("0")

        self.counter_label.setAlignment(Qt.AlignCenter)

        self.counter_label.setStyleSheet("""
            font-size:32px;
            font-weight:bold;
        """)

        layout.addWidget(self.counter_label)

        # -------------------------------------------------
        # Gestures
        # -------------------------------------------------

        gestures_title = QLabel("Recorded Gestures")

        gestures_title.setStyleSheet("""
            font-size:18px;
            font-weight:bold;
        """)

        layout.addWidget(gestures_title)

        self.gesture_list = QListWidget()

        layout.addWidget(self.gesture_list)

        # -------------------------------------------------
        # Buttons
        # -------------------------------------------------

        self.record_button = QPushButton(
            "● Start Recording"
        )

        self.record_button.clicked.connect(
            self.toggle_recording
        )

        layout.addWidget(self.record_button)

        self.close_button = QPushButton("Close")

        self.close_button.clicked.connect(
            self.accept
        )

        layout.addWidget(self.close_button)

        self.setLayout(layout)

        self.refresh()

    # -------------------------------------------------

    def refresh(self):

        self.counter_label.setText(
            str(self.session.captured_events)
        )

        self.gesture_list.clear()

        if not self.session.gestures:

            self.gesture_list.addItem(
                "No gestures recorded."
            )

            return

        for gesture in self.session.gestures:

            status = "✓"

            if not gesture.trained:
                status = "○"

            self.gesture_list.addItem(
                f"{status}  {gesture.name}   |   {gesture.samples} events"
            )

    # -------------------------------------------------

    def toggle_recording(self):

        if not self.session.recording:

            self.session.start_recording()

            self.status_label.setText(
                "Recording..."
            )

            self.status_label.setStyleSheet("""
                font-size:20px;
                color:red;
                font-weight:bold;
            """)

            self.record_button.setText(
                "■ Stop Recording"
            )

            QMessageBox.information(
                self,
                "Recording",
                "Recording started.\n\nPress keyboard keys.\n\nWhen finished press Stop Recording."
            )

            return

        self.session.stop_recording()

        self.status_label.setText("Idle")

        self.status_label.setStyleSheet("""
            font-size:20px;
            color:green;
        """)

        self.record_button.setText(
            "● Start Recording"
        )

        self.refresh()