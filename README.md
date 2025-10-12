# Download Cleaner

A Python application that automatically deletes old files from your Downloads folder (or any folder you choose) based on a configurable number of days.  
Includes a **GUI for configuration** and runs in the background as a lightweight cleaner.

---

## Features

- Automatically deletes files older than a specified number of days.
- Configurable folder and threshold via a simple **Tkinter GUI**.
- Logs deleted files in `logs/deletion.log`.
- Runs in the background as a daemon thread.
- Easy to extend or schedule with system startup.

---

## Project Structure

.
├── main.py # Main script for the download cleaner
├── config.json # Configuration file storing folder path and days threshold
├── logs/ # Folder for deletion logs
│ └── deletion.log
├── requirements.txt # Dependencies
├── README.md

---

## Requirements

- Python 3.7+
- [Tkinter](https://docs.python.org/3/library/tkinter.html) (usually included with Python)

Install dependencies with:

```bash
pip install -r requirements.txt

Note: On some Linux distributions, you may need to install Tkinter separately:

sudo apt-get install python3-tk

Usage

Run the script:

python main.py

If no folder is set in config.json, a GUI will open to configure:
Downloads folder path
Number of days after which files should be deleted

Save the settings. The cleaner will run in the background and check the folder every hour (configurable via CHECK_INTERVAL in main.py).

Deleted files are logged in logs/deletion.log.

Configuration

The config.json file contains:
{
    "downloads_folder": "C:/Users/YourName/Downloads",
    "days_threshold": 30
}

downloads_folder: Path to the folder to clean.
days_threshold: Delete files older than this number of days.

How It Works

Loads configuration from config.json.
Scans the specified folder for files.
Deletes files older than the threshold.
Logs deletions to logs/deletion.log.

Runs continuously in a background thread, checking the folder every hour.

