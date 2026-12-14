
import json
import os

from config import MEMORY_FILE


class Memory:

    def __init__(self):
        self.file_path = MEMORY_FILE
        self.data = self.load_memory()

    def load_memory(self):

        if os.path.exists(self.file_path):
            try:
                with open(self.file_path, "r", encoding="utf-8") as file:
                    data = json.load(file)

                return data if isinstance(data, dict) else {}

            except (json.JSONDecodeError, OSError):
                return {}

        return {}

    def save_memory(self):

        folder = os.path.dirname(self.file_path)

        if folder:
            os.makedirs(folder, exist_ok=True)

        with open(self.file_path, "w", encoding="utf-8") as file:
            json.dump(
                self.data,
                file,
                ensure_ascii=False,
                indent=4
            )

    def remember(self, key, value):

        key = str(key).strip().lower()
        value = str(value).strip()

        if not key or not value:
            return False

        self.data[key] = value
        self.save_memory()
        return True

    def recall(self, key):

        key = key.strip().lower()

        return self.data.get(
            key,
            "Mujhe ye information yaad nahi hai."
        )

    def forget(self, key):

        key = key.strip().lower()

        if key in self.data:
            del self.data[key]
            self.save_memory()
            return True

        return False

    def show_all(self):

        if not self.data:
            return "Abhi meri memory khali hai."

        return "Mujhe ye information yaad hai:\n" + "\n".join(
            f"{key}: {value}"
            for key, value in self.data.items()
        )

    def get_context(self):

        if not self.data:
            return ""

        return "\n".join(
            f"{key}: {value}"
            for key, value in self.data.items()
        )[:3000]
