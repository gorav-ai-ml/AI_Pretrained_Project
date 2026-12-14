
import os
import asyncio
import tempfile
import threading

import pyttsx3
import edge_tts
import pygame

from config import VOICE_RATE, VOICE_VOLUME, VOICE_NAME


class Speaker:

    def __init__(self):
        self.lock = threading.RLock()
        self.voice = "hi-IN-SwaraNeural"
        self.engine = None
        self.use_fallback = False

        try:
            pygame.mixer.init()
        except Exception as error:
            print("Audio initialization error:", error)

        try:
            self.engine = pyttsx3.init()
            voices = self.engine.getProperty("voices")

            for voice in voices:
                if VOICE_NAME.lower() in voice.name.lower():
                    self.engine.setProperty("voice", voice.id)
                    break

            self.engine.setProperty("rate", VOICE_RATE)
            self.engine.setProperty("volume", VOICE_VOLUME)

        except Exception as error:
            print("Fallback voice initialization error:", error)
            self.engine = None

    async def generate_audio(self, text, filename):
        communicate = edge_tts.Communicate(
            text,
            self.voice,
            rate="+0%",
            volume="+0%"
        )

        await communicate.save(filename)

    def speak(self, text):
        if not text:
            return

        text = str(text).strip()

        if not text:
            return

        print("\nAURA:", text)

        with self.lock:
            filename = None

            try:
                with tempfile.NamedTemporaryFile(
                    suffix=".mp3",
                    delete=False
                ) as audio_file:
                    filename = audio_file.name

                asyncio.run(
                    self.generate_audio(text, filename)
                )

                pygame.mixer.music.load(filename)
                pygame.mixer.music.play()

                while pygame.mixer.music.get_busy():
                    pygame.time.wait(50)

            except Exception as error:
                print("Edge TTS Error:", error)
                print("Using Zira fallback...")

                try:
                    pygame.mixer.music.stop()

                    if self.engine:
                        self.engine.say(text)
                        self.engine.runAndWait()

                except Exception as fallback_error:
                    print("Fallback Error:", fallback_error)

            finally:
                try:
                    pygame.mixer.music.stop()
                    pygame.mixer.music.unload()
                except Exception:
                    pass

                if filename and os.path.exists(filename):
                    try:
                        os.remove(filename)
                    except Exception:
                        pass

    def stop(self):
        try:
            pygame.mixer.music.stop()
        except Exception:
            pass

        try:
            if self.engine:
                self.engine.stop()
        except Exception:
            pass
