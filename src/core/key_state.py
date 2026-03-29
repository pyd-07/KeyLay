"""
Keyboard input formatter module.
Formats the keyboard inputs and forwards them via callbacks.
Decoupled from all other layers.
"""

# This module's job: define on_press_callback and on_release_callback and also ensure key grouping

# On key press:
#   - add it to the key_set
#   - format the keys
#   - pass it to the notifier

# On key release:
#   - discard it from the key_set

# Formatting:
#   - put the Key enums first, followed by KeyCode enums

# Notifies:
#   - use callback (injected from main.py) to get the set to UI

from pynput.keyboard import Key

class KeyState:
    """Contains on_press_callback and on_release_callback methods.
    Format the keys and accepts notifier callback injected"""

    def __init__(self, notifier_callback):
        self.key_map = {
            Key.ctrl: "Ctrl",
            Key.shift: "Shift",
            Key.alt: "Alt",
            Key.cmd: "Cmd",

            Key.enter: "Enter",
            Key.space: "Space",
            Key.backspace: "Backspace",
            Key.tab: "Tab",
            Key.esc: "Esc",
        }
        self.key_set = set()
        self.notifier_callback = notifier_callback

    def _format_and_notify(self):
        """Format the keyboard inputs and notify callback."""
        modifier = []
        characters = []

        try:
            for key in self.key_set:
                if key in self.key_map:
                    modifier.append(self.key_map[key])
                elif hasattr(key, 'char') and key.char is not None:
                    print(f"char key: {key.char}")  # ← add this
                    characters.append(key.char)
            modifier.extend(characters)
            final = " + ".join(modifier)
            self.notifier_callback(final)
        except Exception as e:
            print(f"[key_state] Format Error: {e}")

    def on_key_press(self, key):
        """Key Press Callback"""
        self.key_set.add(key)
        self._format_and_notify()

    def on_key_release(self, key):
        """Key Release Callback"""
        self.key_set.discard(key)