from models.gesture import Gesture
from models.input_event import InputEvent


class RecordingSession:

    def __init__(self):

        self.recording = False

        self.current_events = []

        self.gestures = []

        self.input_sources = []

    # ---------------------------------------------------------

    def connect_input_source(self, source):

        source.event_received.connect(
            self.add_event
        )

        self.input_sources.append(source)

    # ---------------------------------------------------------

    def start_recording(self):

        if self.recording:
            return

        self.recording = True

        self.current_events.clear()

        for source in self.input_sources:
            source.start()

    # ---------------------------------------------------------

    def stop_recording(self):

        if not self.recording:
            return

        self.recording = False

        for source in self.input_sources:
            source.stop()

        gesture = Gesture(
            name=f"Gesture {len(self.gestures)+1}",
            events=self.current_events.copy(),
            trained=True
        )

        self.gestures.append(gesture)

        self.current_events.clear()

    # ---------------------------------------------------------

    def add_event(self, event: InputEvent):

        if not self.recording:
            return

        self.current_events.append(event)

    # ---------------------------------------------------------

    @property
    def captured_events(self):

        return len(self.current_events)