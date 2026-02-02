# 🚀 Kinetic Hot Corners for Windows

**Kinetic Hot Corners** brings the fluid *Task View* experience from Linux and macOS to Windows with a unique twist: **Velocity Sensitivity**.

Unlike standard hot corners that trigger instantly, this app measures the **"pressure" (speed)** of your cursor, ensuring that only intentional, fast *flicks* trigger the action.

---

## ✨ Features

- **Kinetic Triggering**  
  Uses a **1–100 scale** to measure mouse velocity.  
  Slow nudges do nothing; fast flicks trigger **Task View**.

- **System Tray Integration**  
  Runs quietly in the background with a custom cursor tray icon.

- **Lightweight**  
  Minimal CPU and RAM usage using efficient polling logic.

- **Professional Installer**  
  Clean installation with optional auto-start on Windows boot and proper uninstallation.

---

## 📂 Project Structure

Based on the current build directory:

```text
hot_corners.exe              # Standalone production executable
hot_corner_GIT_v1.py         # Python source with velocity detection
hot_corners_installer.iss    # Inno Setup installer script
cursor.ico                   # High‑resolution tray & app icon
HotCornersSetup.exe          # Final redistributable installer
```

---

## 🛠️ Technical Implementation

### Velocity Logic

The app samples mouse position every **10 ms** and computes cursor speed using Euclidean distance, normalized to a **1–100 pressure scale**.

```math
Velocity = √(Δx² + Δy²) / Δt
```

---

### Stack

- **Language:** Python 3.x  
- **Key Libraries:**
  - `pyautogui` — mouse tracking
  - `pystray` — system tray integration
  - `keyboard` — virtual shortcuts
  - `Pillow` — icon rendering
- **Packaging:**
  - PyInstaller — binary bundling
  - Inno Setup — installer generation

---

## 🚀 Installation & Usage

1. Download **HotCornersSetup.exe** from the latest release.
2. Run the installer and follow the prompts.
3. *(Optional)* Enable **Launch on Windows Startup**.
4. Flick your mouse **quickly** into the **Top‑Left corner** to trigger **Task View**.
5. To exit, right‑click the tray icon and select **Exit**.

---

## 👨‍💻 Development

### Modify the Source

Install dependencies:

```bash
pip install pyautogui keyboard pystray pillow
```

Tune sensitivity:

- Adjust `THRESHOLD` or `SCALING_FACTOR` in `hot_corner_GIT_v1.py`
- Useful for high‑DPI or multi‑monitor setups

### Rebuild the Executable

```bash
pyinstaller --noconsole --onefile --add-data "cursor.ico;." --icon=cursor.ico hot_corner_GIT_v1.py
```

---

## 📜 License

MIT License — free to modify, distribute, and improve.
