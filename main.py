import threading
import time
import json
from pathlib import Path
from datetime import datetime, timedelta
import tkinter as tk
from tkinter import filedialog, messagebox

# -------------------
# Paths & Config
# -------------------
CONFIG_FILE = Path(__file__).parent / "config.json"
LOG_FOLDER = Path(__file__).parent / "logs"
LOG_FOLDER.mkdir(exist_ok=True)
LOG_FILE = LOG_FOLDER / "deletion.log"
CHECK_INTERVAL = 3600  # seconds (1 hour)

# -------------------
# Config Handling
# -------------------
def load_config():
    if CONFIG_FILE.exists():
        with open(CONFIG_FILE, "r") as f:
            return json.load(f)
    return {"downloads_folder": "", "days_threshold": 30}

def save_config(config):
    with open(CONFIG_FILE, "w") as f:
        json.dump(config, f, indent=4)

# -------------------
# Logging
# -------------------
def log_deletion(file_path):
    with open(LOG_FILE, "a") as log:
        log.write(f"{datetime.now()} - Deleted: {file_path}\n")

# -------------------
# Cleaner Logic
# -------------------
def delete_old_files():
    config = load_config()
    folder = Path(config["downloads_folder"])
    days_threshold = config.get("days_threshold", 30)

    if not folder.exists():
        print(f"Folder {folder} does not exist. Check your config.")
        return

    cutoff_date = datetime.now() - timedelta(days=days_threshold)

    for file in folder.iterdir():
        if file.is_file():
            file_modified = datetime.fromtimestamp(file.stat().st_mtime)
            if file_modified < cutoff_date:
                try:
                    file.unlink()
                    log_deletion(file)
                    print(f"Deleted: {file}")
                except Exception as e:
                    print(f"Error deleting {file}: {e}")

def run_cleaner_loop():
    while True:
        delete_old_files()
        time.sleep(CHECK_INTERVAL)

# -------------------
# GUI
# -------------------
def launch_gui():
    config = load_config()

    def browse_folder():
        folder = filedialog.askdirectory()
        if folder:
            folder_var.set(folder)

    def save_settings():
        new_config = {
            "downloads_folder": folder_var.get(),
            "days_threshold": int(days_var.get())
        }
        save_config(new_config)
        messagebox.showinfo("Settings Saved", "Settings saved successfully!")
        root.destroy()  # Close GUI after saving

    root = tk.Tk()
    root.title("Download Cleaner Settings")

    folder_var = tk.StringVar(value=config.get("downloads_folder", ""))
    days_var = tk.StringVar(value=str(config.get("days_threshold", 30)))

    tk.Label(root, text="Downloads Folder:").grid(row=0, column=0, padx=5, pady=5)
    tk.Entry(root, textvariable=folder_var, width=40).grid(row=0, column=1, padx=5, pady=5)
    tk.Button(root, text="Browse", command=browse_folder).grid(row=0, column=2, padx=5, pady=5)

    tk.Label(root, text="Delete files older than (days):").grid(row=1, column=0, padx=5, pady=5)
    tk.Entry(root, textvariable=days_var).grid(row=1, column=1, padx=5, pady=5)

    tk.Button(root, text="Save Settings", command=save_settings).grid(row=2, column=1, pady=10)

    root.mainloop()

# -------------------
# Main Entry Point
# -------------------
if __name__ == "__main__":
    config = load_config()

    # Launch GUI if folder not set
    if not config.get("downloads_folder"):
        launch_gui()

    print("Starting Download Cleaner in background...")
    cleaner_thread = threading.Thread(target=run_cleaner_loop, daemon=True)
    cleaner_thread.start()

    # Keep main thread alive
    try:
        while True:
            time.sleep(1)
    except KeyboardInterrupt:
        print("\nDownload Cleaner stopped by user.")
