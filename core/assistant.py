
import threading
import re

from core.brain import AURABrain
from core.memory import Memory
from core.voice.listen import Listener
from core.voice.speak import Speaker
from core.voice.features.commands import Commands
from core.voice.features.productivity import Productivity
from core.voice.features.calculator import Calculator
from core.voice.features.pdf_reader import PDFReader
from core.voice.features.face_auth import FaceDetection
from core.voice.features.weather import Weather
from core.voice.features.internet_status import InternetStatus
from core.voice.features.battery import Battery
from core.voice.features.system_info import SystemInfo
from core.voice.features.screenshot import Screenshot
from core.voice.features.volume_control import VolumeControl
from core.voice.features.web_search import WebSearch
from core.logger import logger


class AURA:

    def __init__(self, on_message=None):

        self.brain = AURABrain()
        self.memory = Memory()
        self.listener = Listener()
        self.speaker = Speaker()

        self.commands = Commands()
        self.productivity = Productivity(notify=self.say)
        self.calculator = Calculator()
        self.pdf_reader = PDFReader()
        self.face_detection = FaceDetection()

        self.weather = Weather()
        self.internet = InternetStatus()
        self.battery = Battery()
        self.system_info = SystemInfo()
        self.screenshot = Screenshot()
        self.volume = VolumeControl()
        self.web_search = WebSearch()

        self.current_pdf_text = ""

        self.stop_event = threading.Event()
        self.on_message = on_message
        self.speech_lock = threading.RLock()

        logger.info("AURA initialized successfully.")

    def show_message(self, sender, message):

        if self.on_message:

            try:
                self.on_message(sender, str(message))

            except Exception:
                logger.exception("GUI message error")

    def say(self, message):

        self.show_message("AURA", message)

        try:

            with self.speech_lock:
                self.speaker.speak(message)

        except Exception:
            logger.exception("Speech output error")

    def stop(self):

        self.stop_event.set()
        logger.info("AURA stop requested.")

    def handle_pdf(self, user_input):

        self.say("PDF ka file path type kijiye.")

        file_path = input("PDF File Path: ").strip().strip('"')

        pdf_text = self.pdf_reader.read_pdf(file_path)

        if pdf_text.startswith((
            "PDF error",
            "PDF file nahi",
            "Invalid page range",
            "PDF khali hai",
            "Ye PDF file nahi"
        )):
            self.say(pdf_text)
            return

        self.current_pdf_text = pdf_text

        summary = self.brain.summarize_pdf(pdf_text)
        self.say(summary)

    def handle_pdf_question(self, question):

        if not self.current_pdf_text:
            self.say("Pehle PDF load kijiye.")
            return

        relevant_text = self.pdf_reader.get_relevant_chunks(
            self.current_pdf_text,
            question
        )

        answer = self.brain.answer_pdf_question(
            question,
            relevant_text
        )

        self.say(answer)

    def handle_image(self, question="Describe this image."):

        self.say("Image ka file path type kijiye.")

        image_path = input("Image File Path: ").strip().strip('"')

        result = self.brain.understand_image(
            image_path,
            question
        )

        self.say(result)

    def handle_web_search(self, query):

        if not query.strip():
            self.say("Kya search karna hai?")
            return

        self.say("Online information search kar rahi hoon.")

        results = self.web_search.search(query)

        if results.startswith("Online search error"):
            self.say(results)
            return

        summary = self.brain.summarize_web_results(
            query,
            results
        )

        self.say(summary)

    def process_command(self, user_input):
        print("DEBUG INPUT:", repr(user_input))
        command = user_input.lower().strip()

        # PDF Question
        if command.startswith("ask pdf "):
            self.handle_pdf_question(user_input[8:].strip())
            return

        # PDF Load
        if command in ["read pdf", "open pdf", "pdf summary", "pdf padho"]:
            self.handle_pdf(user_input)
            return

        # Image Understanding
        if command in [
            "describe image",
            "understand image",
            "image samjhao",
            "image describe karo"
        ]:
            self.handle_image()
            return

        # Online Search
        search_prefixes = [
            "search web for ",
            "online search ",
            "internet par search ",
            "web search "
        ]

        for prefix in search_prefixes:

            if command.startswith(prefix):

                query = user_input[len(prefix):].strip()
                self.handle_web_search(query)
                return

        # Weather
        if any(word in command for word in [
            "weather", "mausam", "मौसम"
        ]):

            city_match = re.search(
                r"(?:weather|mausam|मौसम)\s+(?:in|mein|में)?\s*(.+)",
                command
            )

            if city_match:
                self.say(
                    self.weather.get_weather(
                        city_match.group(1).strip()
                    )
                )
            else:
                self.say("City ka naam bhi boliye.")

            return

        # Internet
        if any(word in command for word in [
            "internet status",
            "check internet",
            "internet connection",
            "net chal raha",
            "internet check"
        ]):

            self.say(self.internet.check_connection())
            return

        # Battery
        if any(word in command for word in [
            "battery",
            "battery status",
            "battery percentage",
            "charge kitna"
        ]):

            self.say(self.battery.get_status())
            return

        # System Information
        if any(word in command for word in [
            "system information",
            "system info",
            "laptop information",
            "computer information",
            "ram kitni",
            "processor"
        ]):

            self.say(self.system_info.get_system_info())
            return

        # Screenshot
        if any(word in command for word in [
            "take screenshot",
            "capture screenshot",
            "screenshot lo",
            "screenshot"
        ]):

            self.say("Screenshot capture kar rahi hoon.")
            self.say(self.screenshot.capture())
            return

        # Volume
        if command in ["increase volume", "volume badhao", "volume up"]:
            self.say(self.volume.increase_volume())
            return

        if command in ["decrease volume", "volume kam karo", "volume down"]:
            self.say(self.volume.decrease_volume())
            return

        if command in ["mute volume", "volume mute", "mute"]:
            self.say(self.volume.mute_volume())
            return

        # Face Detection
        if any(word in command for word in [
            "camera", "face detection", "face dikhao"
        ]):

            self.say(
                "Camera start kar rahi hoon. Q dabakar band karein."
            )

            self.say(self.face_detection.detect_face())
            return

        # Memory
        if command in [
            "show memory",
            "memory dikhao",
            "meri memory dikhao",
            "memory"
        ]:

            self.say(self.memory.show_all())
            return

        if command.startswith("remember "):

            data = user_input[9:].strip()

            if "=" in data:

                key, value = data.split("=", 1)

                if self.memory.remember(key, value):
                    self.say("Maine ye information yaad rakh li.")
                else:
                    self.say("Information save nahi ho payi.")

            else:
                self.say("Key equals value format mein boliye.")

            return

        if command.startswith("recall "):
            self.say(self.memory.recall(user_input[7:].strip()))
            return

        if command.startswith("forget "):

            if self.memory.forget(user_input[7:].strip()):
                self.say("Information delete kar di.")
            else:
                self.say("Information nahi mili.")

            return

        # Calculator
        math_keywords = [
            "calculate", "गणना", "plus", "minus",
            "multiplied", "multiply", "times",
            "divided", "divide", "what is",
            "kitna hota hai"
        ]

        if any(word in command for word in math_keywords):

            expression = self.calculator.convert_voice_input(
                user_input
            )

            if not expression:
                self.say("Calculation samajh nahi aayi.")
                return

            result = self.calculator.calculate(expression)
            self.say(f"Answer hai {result}")
            return

        # Productivity
        result = self.productivity.execute(user_input)
        print("DEBUG PRODUCTIVITY:", repr(result))

        if result:
            self.say(result)
            return

        # Existing commands
        result = self.commands.execute(user_input)

        if result:
            self.say(result)
            return

        # Gemini with relevant saved memory
        reply = self.brain.ask(
            user_input,
            self.memory.get_context()
        )

        self.say(reply)

    def start(self):

        if self.stop_event.is_set():
            self.stop_event.clear()

        logger.info("AURA started.")

        try:

            self.say(
                "Namaste! Main AURA hoon. "
                "Bataiye, main aapki kya madad kar sakti hoon?"
            )

            while not self.stop_event.is_set():

                try:

                    user_input = self.listener.listen()

                    if self.stop_event.is_set():
                        break

                    if not user_input:
                        continue

                    self.show_message("You", user_input)
                    logger.info("User input received.")

                    command = user_input.lower().strip()

                    if command in [
                        "exit", "quit", "stop",
                        "band", "बंद", "रुको", "अलविदा"
                    ]:

                        self.say("Theek hai. AURA ab band ho rahi hai.")
                        self.stop_event.set()
                        break

                    self.process_command(user_input)

                except KeyboardInterrupt:
                    self.stop_event.set()
                    break

                except Exception:

                    logger.exception("Unexpected assistant error")
                    self.say("Kuch technical problem aa gayi hai.")

        finally:

            self.stop_event.set()
            logger.info("AURA stopped.")
            self.say("AURA band ho gayi hai.")
