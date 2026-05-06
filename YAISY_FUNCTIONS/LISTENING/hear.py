import speech_recognition as sr
import os
from mtranslate import translate
from colorama import Fore, Style, init

init(autoreset=True)


def Trans_hindi_to_english(txt):
    """Translate any detected text to English."""
    try:
        english_txt = translate(txt, "en-us")
        return english_txt
    except Exception:
        return txt  # If translation fails, return original text


def listen():
    """
    Listen for a voice command using Google Speech Recognition.
    - Auto-adjusts for ambient noise once.
    - Keeps listening until it successfully recognizes something.
    - Returns the recognized English text (lowercase).
    """
    recognizer = sr.Recognizer()
    recognizer.dynamic_energy_threshold = True   # Auto-adjusts based on ambient noise
    recognizer.energy_threshold = 300            # Sensitive baseline (auto-adjusts from here)
    recognizer.pause_threshold = 0.8            # Seconds of silence to mark end of phrase
    recognizer.non_speaking_duration = 0.5      # Silence gap allowed within speech
    recognizer.operation_timeout = None

    with sr.Microphone() as source:
        # Adjust for ambient noise ONCE before entering the loop
        print(Fore.CYAN + "Adjusting for ambient noise...", end="\r", flush=True)
        recognizer.adjust_for_ambient_noise(source, duration=0.5)

        while True:
            try:
                print(Fore.LIGHTGREEN_EX + "Yaisy is listening...       ", end="\r", flush=True)
                audio = recognizer.listen(source, timeout=None, phrase_time_limit=10)

                print(Fore.LIGHTYELLOW_EX + "Processing...               ", end="\r", flush=True)
                
                try:
                    recognized_txt = recognizer.recognize_google(audio).lower()
                except sr.RequestError:
                    print(Fore.RED + "Internet dropped. Switching to Offline Engine...", end="\r", flush=True)
                    try:
                        recognized_txt = recognizer.recognize_sphinx(audio).lower()
                        print(Fore.YELLOW + "[OFFLINE MODE] " + recognized_txt)
                    except Exception:
                        print(Fore.RED + "Offline engine missing. Please install pocketsphinx.")
                        continue

                if recognized_txt.strip():
                    translated_txt = Trans_hindi_to_english(recognized_txt)
                    print(Fore.BLUE + f"Dimple: {translated_txt}" + " " * 20)
                    return translated_txt

            except sr.UnknownValueError:
                # Could not understand audio — keep listening silently
                print(Fore.YELLOW + "Didn't catch that, listening again...", end="\r", flush=True)
                continue

            except Exception as e:
                print(Fore.RED + f"Unexpected listen error: {e}")
                continue


def hearing():
    """
    Passive hearing loop — used for detecting wake words.
    More sensitive and faster than listen().
    Returns recognized text or empty string.
    """
    recognizer = sr.Recognizer()
    recognizer.dynamic_energy_threshold = True
    recognizer.energy_threshold = 250
    recognizer.pause_threshold = 0.5
    recognizer.non_speaking_duration = 0.3
    recognizer.operation_timeout = None

    with sr.Microphone() as source:
        recognizer.adjust_for_ambient_noise(source, duration=0.3)
        while True:
            try:
                audio = recognizer.listen(source, timeout=None, phrase_time_limit=5)
                
                try:
                    recognized_txt = recognizer.recognize_google(audio).lower()
                except sr.RequestError:
                    try:
                        recognized_txt = recognizer.recognize_sphinx(audio).lower()
                    except Exception:
                        continue

                if recognized_txt.strip():
                    translated_txt = Trans_hindi_to_english(recognized_txt)
                    return translated_txt
                else:
                    return ""
            except sr.UnknownValueError:
                continue
            except Exception:
                continue