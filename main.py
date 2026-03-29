import sys
from PyQt6.QtWidgets import QApplication
from src.ui.overlay import Overlay
from src.core.key_state import KeyState
from src.input.listener import KeyListener

app = QApplication(sys.argv)
overlay = Overlay()

keystate = KeyState(overlay.update_keys)
listener = KeyListener(on_press_callback=keystate.on_key_press, on_release_callback=keystate.on_key_release)

listener.start()
overlay.show()

app.exec()