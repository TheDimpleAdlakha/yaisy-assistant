import pyttsx3
import threading

# Lock to ensure only one thread speaks at a time
_speak_lock = threading.Lock()


def speak(text):
    """
    Thread-safe Text-to-Speech using pyttsx3.
    Initializes a fresh engine per call so it works correctly
    from any thread (required on Windows due to COM threading).
    """
    if not text:
        return
    text = str(text)
    print(text)  # Always print so user can see the response

    with _speak_lock:
        try:
            engine = pyttsx3.init()
            voices = engine.getProperty('voices')
            # Use female voice (index 1) if available
            if len(voices) > 1:
                engine.setProperty('voice', voices[1].id)
            engine.setProperty('rate', 170)
            engine.setProperty('volume', 1.0)
            engine.say(text)
            engine.runAndWait()
            engine.stop()
        except Exception as e:
            print(f"[TTS Error] {e}")


# speak("Hello mam! Yaisy is ready.")