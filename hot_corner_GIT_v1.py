import pyautogui
import keyboard
import time
import math
import threading
import sys
import os
from PIL import Image, ImageDraw
import pystray

# --- CONFIGURATION ---
THRESHOLD = 50
COOLDOWN = 1.5
SCALING_FACTOR = 5000
# Get the path to the icon, whether running as script or bundled .exe
if getattr(sys, 'frozen', False):
    base_path = sys._MEIPASS
else:
    base_path = os.path.abspath(".")

ICON_PATH = os.path.join(base_path, "cursor.ico")

running = True

def run_kinetic_hot_corner():
    global running
    last_x, last_y = pyautogui.position()
    last_time = time.time()
    last_trigger_time = 0

    while running:
        curr_x, curr_y = pyautogui.position()
        curr_time = time.time()
        dt = curr_time - last_time
        if dt <= 0: continue

        dx, dy = curr_x - last_x, curr_y - last_y
        distance = math.sqrt(dx**2 + dy**2)
        velocity = distance / dt
        normalized_pressure = min(100, int((velocity / SCALING_FACTOR) * 100))

        if curr_x == 0 and curr_y == 0:
            if normalized_pressure >= THRESHOLD:
                if curr_time - last_trigger_time > COOLDOWN:
                    keyboard.press_and_release('windows+tab')
                    last_trigger_time = curr_time

        last_x, last_y = curr_x, curr_y
        last_time = curr_time
        time.sleep(0.01)

def on_quit(icon, item):
    global running
    running = False
    icon.stop()

def create_fallback_icon():
    # Generate a simple 64x64 cursor-like icon if the .ico is missing
    img = Image.new('RGBA', (64, 64), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)
    draw.polygon([(10, 10), (10, 50), (40, 40)], fill="white", outline="black")
    return img

def setup_tray():
    if os.path.exists(ICON_PATH):
        image = Image.open(ICON_PATH)
    else:
        image = create_fallback_icon()

    menu = pystray.Menu(pystray.MenuItem("Exit", on_quit))
    icon = pystray.Icon("KineticHotCorners", image, "Kinetic Hot Corners", menu)
    
    threading.Thread(target=run_kinetic_hot_corner, daemon=True).start()
    icon.run()

if __name__ == "__main__":
    setup_tray()