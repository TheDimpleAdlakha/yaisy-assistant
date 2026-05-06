import threading
import random
from YAISY_FUNCTIONS.SPEAK.speak import speak
from YAISY_FUNCTIONS.LISTENING.hear import listen, hearing
from YAISY_BRAIN.MAIN_BRAIN.BRAIN.brain import brain_cmd, check_for_image_gen
from YAISY_AUTOMATION.MAIN_INTEGRATION.all_automation_integration import automation
from YAISY_FUNCTIONS.MAIN_FUNCTION_INTEGRATION.function_integration import Function_cmd
from yaisy_data.yaisy_dlg_data.dlg import bye_key_word, res_bye, wake_key_word, pause_keywords
from YAISY_BRAIN.ACTIVITY.GREETINGS.WELCOME_GREETINGS.welcome_greetings import welcome
from YAISY_BRAIN.ACTIVITY.GREETINGS.WISH_GREETINGS.wish_greetings import greetings
from YAISY_BRAIN.ACTIVITY.JOKES.joke import joke
from YAISY_BRAIN.ACTIVITY.ADVICE.advice import advice
from YAISY_AUTOMATION.battery_automation.battery_plug_check import check_pluggin_status
from YAISY_AUTOMATION.battery_automation.battery_alert import battery_alert
from YAISY_FUNCTIONS.IMAGE_GENERATION.image_generation import image_gen
from YAISY_AUTOMATION.YAISY_AUTOMATION_YT.yt_integration import *
from YAISY_AUTOMATION.COMMON_INTEGRATION.Common_integration.common_integration import *
from SECURITY.FACE_lock.face_recog import run_face_recognition

# List of wake phrases for face re-scan
face_recg_cmd = ["scan my face", "recognize my face", "face recognition"]

# Flag to manage the state of the system
system_active = False


def clean_text(text):
    """Remove wake keywords from text so they don't confuse the brain."""
    words = text.split()
    cleaned = [w for w in words if w not in wake_key_word]
    return " ".join(cleaned).strip()


def comain():
    """Main conversation loop — listens, understands, and responds."""
    global system_active
    while True:
        text = listen()
        if not text:
            continue
        text = text.lower().strip()

        # Pause / stop listening
        if any(phrase in text for phrase in pause_keywords):
            speak("Okay mam, pausing.")
            return

        # Bye / shutdown
        if any(phrase in text for phrase in bye_key_word):
            speak(random.choice(res_bye))
            import sys
            sys.exit(0)

        # Greet back if user says hi/hello etc.
        greetings(text)

        # Check for image generation
        img_prompt = check_for_image_gen(text)
        if img_prompt:
            speak("Generating image for you mam, please wait.")
            image_gen(img_prompt, "output_image.png")
            continue

        # Memory extraction
        if text.startswith("remember "):
            fact = text.replace("remember that ", "", 1).replace("remember ", "", 1).strip()
            if fact:
                from yaisy_data.memory_manager import save_memory
                save_memory(fact)
                speak(f"Got it mam, I will remember that {fact}.")
                continue

        # Vision feature
        vision_keywords = ["look at my screen", "what is on my screen", "see my screen", "read my screen", "what's on my screen", "on my screen", "screenshot", "take a screenshot"]
        if any(w in text for w in vision_keywords):
            speak("Taking a look at your screen, mam. Just a second.")
            import pyautogui
            import os
            screenshot_path = os.path.join(os.path.dirname(__file__), "temp_screen.png")
            pyautogui.screenshot(screenshot_path)
            
            from YAISY_BRAIN.MAIN_BRAIN.BRAIN.brain import vision_brain_cmd
            ans = vision_brain_cmd(text, screenshot_path)
            speak(ans)
            
            if os.path.exists(screenshot_path):
                os.remove(screenshot_path)
            continue

        # Device/app open/close/play/search automation
        automation_keywords = [
            "open ", "close ", "play ", "stop ", 
            "search in youtube", "search on youtube", 
            "search in google", "search on google",
            "search current youtube window",
            "increase ", "decrease ", "seek ", "move ", 
            "pan ", "zoom ", "toggle ", "scroll ", 
            "refresh ", "switch ", "go back", "go forward",
            "navigate ", "exit "
        ]
        if any(w in text for w in automation_keywords) or text in ["open", "close", "play", "stop"]:
            automation(text)
            continue

        # Functions: time, IP, speed test
        clean = clean_text(text)
        if Function_cmd(clean):
            continue

        # Fallback: AI brain
        response = brain_cmd(clean)
        if response:
            speak(response)


def main():
    """Entry point: face recognition, then conversation loop."""
    global system_active
    recognized = False
    first_run = True

    while True:
        if first_run or not system_active:
            recognized = run_face_recognition(timeout=10)
            first_run = False

        if recognized:
            welcome()
            system_active = True
            comain()
        else:
            speak("Access denied!")

        # After comain() exits, wait for wake word before reactivating
        while True:
            wake_cmd = hearing()
            if not wake_cmd:
                continue
            wake_cmd = wake_cmd.lower().strip()

            if wake_cmd in wake_key_word:
                system_active = True
                break
            elif any(phrase in wake_cmd for phrase in face_recg_cmd):
                recognized = run_face_recognition(timeout=10)
                if recognized:
                    welcome()
                    system_active = True
                    comain()
                    break
            else:
                pass  # Keep waiting for wake word


def yaisy():
    """Start all background threads and the main assistant thread."""
    t1 = threading.Thread(target=main, daemon=True)
    t2 = threading.Thread(target=battery_alert, daemon=True)
    t3 = threading.Thread(target=check_pluggin_status, daemon=True)  # Pass function, not call!
    t4 = threading.Thread(target=advice, daemon=True)
    t5 = threading.Thread(target=joke, daemon=True)

    t1.start()
    t2.start()
    t3.start()
    t4.start()
    t5.start()

    t1.join()  # Keep program alive while main thread runs


if __name__ == "__main__":
    yaisy()