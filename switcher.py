import time
from pynput import keyboard
from keymap import convert_text, needs_auto_fix

controller = keyboard.Controller()
typed_buffer = []
is_replacing = False


def replace_last_word(original_word: str):
    """Deletes the mistyped word and types the converted version."""
    global is_replacing
    is_replacing = True

    converted = convert_text(original_word, direction="auto")

    # Delete mistyped characters + trailing space
    for _ in range(len(original_word) + 1):
        controller.press(keyboard.Key.backspace)
        controller.release(keyboard.Key.backspace)
        time.sleep(0.005)

    # Type corrected word + space
    controller.type(converted + " ")
    is_replacing = False


def on_press(key):
    global typed_buffer

    if is_replacing:
        return

    try:
        # Record regular character keys
        if hasattr(key, "char") and key.char is not None:
            if key.char == " ":
                word = "".join(typed_buffer)
                typed_buffer.clear()
                if needs_auto_fix(word):
                    replace_last_word(word)
            else:
                typed_buffer.append(key.char)
        elif key == keyboard.Key.space:
            word = "".join(typed_buffer)
            typed_buffer.clear()
            if needs_auto_fix(word):
                replace_last_word(word)
        elif key == keyboard.Key.backspace:
            if typed_buffer:
                typed_buffer.pop()
        elif key in (keyboard.Key.enter, keyboard.Key.tab, keyboard.Key.esc):
            typed_buffer.clear()

    except Exception as e:
        print(f"[Error]: {e}")
        typed_buffer.clear()


if __name__ == "__main__":
    print("=== UA <-> EN Layout Switcher Running ===")
    print("Type in wrong layout (e.g. 'ghbdtn' or 'руддщ') + Space to auto-fix.")
    print("Press Ctrl+C in Terminal to stop.\n")

    with keyboard.Listener(on_press=on_press) as listener:
        listener.join()
