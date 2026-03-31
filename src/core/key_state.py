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
            # Modifiers
            Key.alt: "Alt",
            Key.alt_r: "Alt",
            Key.alt_l: "Alt",
            Key.alt_gr: "Alt Gr",
            Key.ctrl: "Ctrl",
            Key.ctrl_r: "Ctrl",
            Key.ctrl_l: "Ctrl",
            Key.shift: "Shift",
            Key.shift_r: "Shift",
            Key.shift_l: "Shift",
            Key.cmd: "Cmd",
            Key.cmd_r: "Cmd",
            Key.cmd_l: "Cmd",

            # Navigation
            Key.up: "↑",
            Key.down: "↓",
            Key.left: "←",
            Key.right: "→",
            Key.home: "Home",
            Key.end: "End",
            Key.page_up: "Page Up",
            Key.page_down: "Page Down",

            # Editing
            Key.enter: "Enter",
            Key.backspace: "Backspace",
            Key.delete: "Delete",
            Key.insert: "Insert",
            Key.tab: "Tab",
            Key.space: "Space",
            Key.esc: "Esc",
            Key.caps_lock: "Caps Lock",

            # Function keys
            Key.f1: "F1", Key.f2: "F2",
            Key.f3: "F3", Key.f4: "F4",
            Key.f5: "F5", Key.f6: "F6",
            Key.f7: "F7", Key.f8: "F8",
            Key.f9: "F9", Key.f10: "F10",
            Key.f11: "F11", Key.f12: "F12",
            Key.f13: "F13", Key.f14: "F14",
            Key.f15: "F15", Key.f16: "F16",
            Key.f17: "F17", Key.f18: "F18",
            Key.f19: "F19", Key.f20: "F20",

            # System
            Key.print_screen: "Print Screen",
            Key.scroll_lock: "Scroll Lock",
            Key.pause: "Pause",
            Key.num_lock: "Num Lock",

            # Media
            Key.media_play_pause: "⏯",
            Key.media_next: "⏭",
            Key.media_previous: "⏮",
            Key.media_volume_mute: "🔇",
            Key.media_volume_up: "🔊",
            Key.media_volume_down: "🔉",
        }

        self.key_set = set()
        self.notifier_callback = notifier_callback

    def _format_and_notify(self):
        """Format the keyboard inputs and notify callback."""
        modifier = []
        characters = []

        try:
            for key in self.key_set:
                print(f"key: {key}, type: {type(key)}")  # ← add this
                if key in self.key_map:
                    print(f"→ modifier")
                    modifier.append(self.key_map[key])
                elif hasattr(key, 'char') and key.char is not None:
                    print(f"→ char: {key.char}")
                    characters.append(key.char)
                else:
                    print(f"→ fell through {key}")  # ← what's landing here?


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