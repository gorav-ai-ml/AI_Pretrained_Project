
import os
import re
import threading
from pathlib import Path
from datetime import datetime, timedelta


class Productivity:

    def __init__(self, notify=None):
        self.notify = notify
        self.timers = []

        self.data_folder = Path("core/voice/features/data")
        self.notes_folder = self.data_folder / "notes"

        self.notes_folder.mkdir(parents=True, exist_ok=True)

    def execute(self, command):

        text = command.strip()
        lower = text.lower()

        # Current date
        date_commands = [
            "today date", "current date", "date today",
            "aaj ki date", "aaj ki tarikh",
            "date batao", "tarikh batao"
        ]

        if any(x in lower for x in date_commands):
            return datetime.now().strftime("Aaj ki date %d %B %Y hai.")

        # Current time
        time_commands = [
            "time", "current time", "what time is it",
            "tell me the time", "time batao",
            "abhi kitne baje hain", "kitne baje hain",
            "samay batao", "ghadi batao"
        ]

        if any(x in lower for x in time_commands):
            return datetime.now().strftime("Abhi time %I:%M %p hai.")

        # Save note
        if lower.startswith(("note this:", "save note:", "remember this:")):
            note = text.split(":", 1)[1].strip()
            return self.create_note(note)

        # Search files
        if "search file" in lower or "find file" in lower:
            filename = re.sub(
                r"^(search|find) file(s)?( named)?\s*",
                "",
                text,
                flags=re.IGNORECASE
            ).strip()
            return self.search_files(filename)

        # Open file
        if lower.startswith("open file "):
            filename = text[10:].strip()
            return self.search_files(filename, open_first=True)

        # Reminder
        match = re.search(
            r"remind me in (\d+) (seconds?|minutes?|hours?) to (.+)",
            lower
        )

        if match:
            amount = int(match.group(1))
            unit = match.group(2)
            message = text.split(" to ", 1)[-1]

            seconds = amount
            if unit.startswith("minute"):
                seconds *= 60
            elif unit.startswith("hour"):
                seconds *= 3600

            return self.set_reminder(seconds, message)

        # Read clipboard
        if "read clipboard" in lower:
            return self.read_clipboard()

        # Copy to clipboard
        if lower.startswith("copy to clipboard "):
            return self.copy_clipboard(text[18:])

        return None

    def create_note(self, note):

        if not note:
            return "Note khali hai."

        filename = datetime.now().strftime("note_%Y%m%d_%H%M%S.txt")
        path = self.notes_folder / filename

        try:
            path.write_text(note, encoding="utf-8")
            return f"Note save ho gaya: {path}"

        except Exception as e:
            return f"Note save nahi hua: {e}"

    def search_files(self, filename, open_first=False):

        if not filename:
            return "File ka naam batao."

        home = Path.home()

        folders = [
            home / "Desktop",
            home / "Documents",
            home / "Downloads"
        ]

        matches = []
        filename = filename.lower().strip()

        for folder in folders:
            if not folder.exists():
                continue

            try:
                for path in folder.rglob("*"):
                    if path.is_file() and filename in path.name.lower():
                        matches.append(path)

            except (PermissionError, OSError):
                continue

        if not matches:
            return f"Mujhe {filename} file nahi mili."

        matches.sort(key=lambda p: p.name.lower())

        if open_first:
            try:
                os.startfile(str(matches[0]))
                return f"File open ho gayi: {matches[0]}"
            except Exception as e:
                return f"File open nahi hui: {e}"

        result = "Mujhe ye files mili hain:\n"

        for path in matches[:10]:
            result += f"\n{path}"

        return result

    def set_reminder(self, seconds, message):

        def reminder_callback():
            notification = f"Reminder: {message}"

            if self.notify:
                self.notify(notification)

        try:
            timer = threading.Timer(seconds, reminder_callback)
            timer.daemon = True
            timer.start()

            self.timers.append(timer)

            return f"Reminder set ho gaya. {seconds} seconds baad yaad dilaungi."

        except Exception as e:
            return f"Reminder set nahi hua: {e}"

    def send_notification(self, message):

        if self.notify:
            self.notify(message)

    def read_clipboard(self):

        try:
            import tkinter as tk

            root = tk.Tk()
            root.withdraw()
            content = root.clipboard_get()
            root.destroy()

            return content if content else "Clipboard khali hai."

        except Exception as e:
            return f"Clipboard read nahi hua: {e}"

    def copy_clipboard(self, text):

        try:
            import tkinter as tk

            root = tk.Tk()
            root.withdraw()
            root.clipboard_clear()
            root.clipboard_append(text)
            root.update()
            root.destroy()

            return "Text clipboard mein copy ho gaya."

        except Exception as e:
            return f"Copy nahi hua: {e}"
