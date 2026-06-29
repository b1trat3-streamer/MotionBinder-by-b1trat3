from PySide6.QtCore import QObject, Signal

from services.recording_session import RecordingSession


class RecordingController(QObject):

    recording_started = Signal()
    recording_stopped = Signal()
    event_count_changed = Signal(int)
    gesture_added = Signal()

    def __init__(self):
        super().__init__()

        self.session = RecordingSession()

    # -------------------------------------------------

    def add_input_source(self, source):

        self.session.connect_input_source(source)

        source.event_received.connect(
            self.on_event
        )

    # -------------------------------------------------

    def start_recording(self):

        self.session.start_recording()

        self.recording_started.emit()

    # -------------------------------------------------

    def stop_recording(self):

        self.session.stop_recording()

        self.recording_stopped.emit()

        self.gesture_added.emit()

    # -------------------------------------------------

    def on_event(self, event):

        self.event_count_changed.emit(
            self.session.captured_events
        )

    # -------------------------------------------------

    @property
    def recording(self):

        return self.session.recording

    # -------------------------------------------------

    @property
    def gestures(self):

        return self.session.gestures

    # -------------------------------------------------

    @property
    def captured_events(self):

        return self.session.captured_events