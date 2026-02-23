import pyttsx3
import speech_recognition as sr
import threading
import pythoncom  # Required for pyttsx3 in threads on Windows

def speak_text(text):
    """Converts text to speech in a separate thread to avoid blocking UI."""
    def _speak():
        try:
            pythoncom.CoInitialize() # Initialize Windows COM library
            engine = pyttsx3.init()
            engine.setProperty('rate', 145)
            engine.say(text)
            engine.runAndWait()
        except Exception as e:
            print(f"TTS Error: {e}")
            
    thread = threading.Thread(target=_speak)
    thread.start()

def listen_audio():
    """Listens to the microphone and returns text."""
    r = sr.Recognizer()
    with sr.Microphone() as source:
        try:
            # Adjust for ambient noise
            r.adjust_for_ambient_noise(source, duration=0.5)
            audio = r.listen(source, timeout=5, phrase_time_limit=10)
            text = r.recognize_google(audio)
            return text
        except sr.WaitTimeoutError:
            return ""
        except sr.UnknownValueError:
            return ""
        except Exception as e:
            print(f"Mic Error: {e}")
            return ""