
import pyautogui
import os
from datetime import datetime


class Screenshot:

    def __init__(self):

        self.save_folder = os.path.join(
            "core",
            "voice",
            "features",
            "data",
            "screenshots"
        )

        os.makedirs(
            self.save_folder,
            exist_ok=True
        )

    def capture(self):

        try:

            filename = (
                "AURA_Screenshot_"
                + datetime.now().strftime("%Y%m%d_%H%M%S")
                + ".png"
            )

            file_path = os.path.join(
                self.save_folder,
                filename
            )

            screenshot = pyautogui.screenshot()
            screenshot.save(file_path)

            return (
                "Screenshot successfully save ho gaya.\n"
                f"Location: {file_path}"
            )

        except Exception as error:

            return f"Screenshot Error: {error}"
