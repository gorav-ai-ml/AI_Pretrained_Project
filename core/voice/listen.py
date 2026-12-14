
import speech_recognition as sr


class Listener:

    def __init__(self):
        self.recognizer = sr.Recognizer()
        self.recognizer.energy_threshold = 300
        self.recognizer.dynamic_energy_threshold = True
        self.recognizer.pause_threshold = 0.7

    def listen(self):

        try:
            with sr.Microphone() as source:

                print("AURA: Main sun rahi hoon...")

                self.recognizer.adjust_for_ambient_noise(
                    source,
                    duration=0.3
                )

                audio = self.recognizer.listen(
                    source,
                    timeout=2,
                    phrase_time_limit=8
                )

                text = self.recognizer.recognize_google(
                    audio,
                    language="hi-IN"
                )

                print("You:", text)
                return text

        except sr.WaitTimeoutError:
            return ""

        except sr.UnknownValueError:
            print("AURA: Awaaz samajh nahi aayi.")
            return ""

        except sr.RequestError:
            print("AURA: Internet connection check karo.")
            return ""

        except OSError as error:
            print("Microphone Error:", error)
            return ""

        except Exception as error:
            print("Listening Error:", error)
            return ""
