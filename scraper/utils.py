import os
from datetime import datetime
import re

def ensure_dir(directory):
    """Ensure the directory exists; create it if not."""
    try:
        os.makedirs(directory, exist_ok=True)
    except Exception as e:
        print(f"⚠️ Failed to create directory {directory}: {e}")

def clean_filename(name):
    """Clean invalid filename characters (Windows-safe)."""
    name = name.strip() or "untitled"
    # Replace invalid characters for Windows/Linux
    name = re.sub(r'[\\/*?:"<>|]', "_", name)
    # Limit filename length (optional)
    return name[:150]

def format_date(date_str=None):
    """Return a formatted date string (YYYY-MM-DD)."""
    if date_str:
        try:
            date = datetime.strptime(date_str, "%Y-%m-%d")
        except ValueError:
            raise ValueError("❌ Invalid date format. Use YYYY-MM-DD (e.g., 2025-10-19).")
    else:
        date = datetime.today()
    return date.strftime("%Y-%m-%d")
