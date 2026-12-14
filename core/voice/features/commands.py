
import webbrowser
import subprocess
from datetime import datetime
from urllib.parse import quote_plus


class Commands:

    def execute(self, command):

        command = command.lower().strip()

        # Google Search
        search_words = [
            "search for ",
            "search ",
            "google par search karo ",
            "google par ",
            "ढूंढो ",
            "खोजो "
        ]

        for word in search_words:

            if command.startswith(word):

                query = command[len(word):].strip()

                if query:

                    url = (
                        "https://www.google.com/search?q="
                        + quote_plus(query)
                    )

                    webbrowser.open(url)

                    return f"Google par {query} search kar rahi hoon."

                return "Kya search karna hai?"

        # Websites
        websites = {
            "youtube": "https://www.youtube.com",
            "google": "https://www.google.com",
            "github": "https://github.com",
            "linkedin": "https://www.linkedin.com",
            "gmail": "https://mail.google.com",
            "chatgpt": "https://chatgpt.com",
            "stackoverflow": "https://stackoverflow.com",
            "instagram": "https://www.instagram.com"
        }

        for name, url in websites.items():

            if command in [
                name,
                "open " + name,
                name + " kholo",
                name + " open karo"
            ]:

                webbrowser.open(url)
                return f"{name} open kar diya."

        # Windows Applications
        apps = {
            "notepad": "notepad.exe",
            "calculator": "calc.exe",
            "paint": "mspaint.exe",
            "file explorer": "explorer.exe"
        }

        for name, app in apps.items():

            if command in [
                name,
                "open " + name,
                name + " kholo",
                name + " open karo"
            ]:

                try:
                    subprocess.Popen(app)
                    return f"{name} open kar diya."

                except Exception:
                    return f"{name} open nahi ho paya."

        # Time
        if command in [
            "time",
            "what time is it",
            "current time",
            "samay batao",
            "time batao"
        ]:

            return datetime.now().strftime(
                "Abhi time %I:%M %p hai."
            )

        # Date
        if command in [
            "date",
            "today date",
            "what is the date",
            "aaj ki date",
            "date batao"
        ]:

            return datetime.now().strftime(
                "Aaj %d %B %Y hai."
            )

        return None
