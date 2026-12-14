
import pyautogui


class VolumeControl:

    def increase_volume(self):

        try:
            pyautogui.press("volumeup", presses=3)
            return "Volume increase kar diya."

        except Exception as error:
            return f"Volume Error: {error}"

    def decrease_volume(self):

        try:
            pyautogui.press("volumedown", presses=3)
            return "Volume decrease kar diya."

        except Exception as error:
            return f"Volume Error: {error}"

    def mute_volume(self):

        try:
            pyautogui.press("volumemute")
            return "Volume mute ya unmute kar diya."

        except Exception as error:
            return f"Volume Error: {error}"
