# This module's job: define/design and present an overlay for key visualisation

# __init__:
#   - set up the window with these properties: bottom right, transparent, decent size
#   - create a label for displaying key string
#   - create a queue to update the overlay
#   - track last_update time for fading
#   - start timer 1 → polls Queue every 50ms
#   - start timer 2 → checks last_update_time every 100ms

# How it receives key strings:
#   - queue

# How it updates safely across threads:
#   - polling via Queue

# Fade behaviour:
#   - last_update_time exceeds 100ms, fades out the window

# Window properties:
#   - bottom-right, transparent, decent sized configurable


from PyQt6.QtWidgets import QApplication, QLabel, QWidget
from PyQt6.QtCore import Qt, QTimer
import queue
import time

class Overlay(QWidget):
    def __init__(self):
        super().__init__()
        self.FADE_TIMEOUT = 2

        self.queue = queue.Queue()
        self.last_update = time.time()

        self._init_window()
        self._init_label()
        self._init_timers()

    def _init_window(self):
        self.setWindowFlags(
            Qt.WindowType.FramelessWindowHint |
            Qt.WindowType.WindowStaysOnTopHint |
            Qt.WindowType.Tool |
            Qt.WindowType.X11BypassWindowManagerHint  # ← add this
        )
        self.setAttribute(Qt.WidgetAttribute.WA_TranslucentBackground)
        self.setFixedSize(400, 80)
        # screen positioning after size is set
        screen = QApplication.primaryScreen().geometry()
        x = screen.width() - 420
        y = screen.height() - 100
        self.move(x, y)
        self.setStyleSheet("background: transparent;")

    def _init_label(self):

        self.label = QLabel(self)  # text, parent widget
        self.label.setStyleSheet("color: white; font-size: 28px;")
        self.label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.label.setGeometry(0, 0, 400, 80)  # x, y, width, height

    def _init_timers(self):
        self._check_timer = QTimer()
        # noinspection PyUnresolvedReferences
        self._check_timer.timeout.connect(self._poll_queue)
        self._check_timer.start(50)

        self._fade_timer = QTimer()
        # noinspection PyUnresolvedReferences
        self._fade_timer.timeout.connect(self._check_fade)
        self._fade_timer.start(100)

    def _poll_queue(self):
        try:
            lay = self.queue.get_nowait()
            self.label.setText(lay)
            self.last_update = time.time()
        except queue.Empty:
            pass

    def _check_fade(self):
        if time.time() - self.last_update > self.FADE_TIMEOUT:
            self.label.hide()
        else:
            self.label.show()

    def update_keys(self, key_string):
        self.queue.put(key_string)