"""
Keyboard input listener module.
Captures global key events and forwards them via callbacks.
Decoupled from all other layers.
"""

# This module's job: capturing keyboard events and calling the callback function.

# It accepts a callback from outside (given by main.py)
# so that it stays decoupled from key_state

# On key press:
#   - capture it
#   - call on_press_callback function with captured key press

# On key release:
#   - call on_release_callback function for the released key press

# The listener runs in background
# so that it doesn't block main thread

# It exposes two methods to the outside world:
#   - start() → start listening to keypresses, with application startup
#   - stop()  → stop listening to the keypresses, with application closure.


from pynput import keyboard

class KeyListener:

    """Wraps pynput's keyboard listener,
    in a clean start/stop interface.
    Accepts press and release callbacks,
    injected from outside."""

    def __init__(self, on_press_callback, on_release_callback):
        self.on_press_callback = on_press_callback
        self.on_release_callback = on_release_callback
        self._listener = None

    def start(self):
        """Start the background keyboard listener thread."""
        self._listener = keyboard.Listener(
                            on_press=self.on_press_callback,
                            on_release=self.on_release_callback
                        )
        self._listener.start()

    def stop(self):
        """Stop the background keyboard listener thread."""
        if self._listener:
            self._listener.stop()
