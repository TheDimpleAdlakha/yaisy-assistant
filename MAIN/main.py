import threading
from random import random
from YAISY_FUNCTIONS.SPEAK.speak import speak
from YAISY_FUNCTIONS.LISTENING.hear import listen,hearing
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

# Flag to manage the state of the system
# Flag to manage the state of the system
system_active = False

def comain():
    global system_active
    previous_command_was_generate_image = False
    while True:
        text = listen().lower()
        if text:
            # Check for pause/stop command
            if any(phrase in text for phrase in pause_keywords):
                continue

            # Check for image generation request
            img_prompt = check_for_image_gen(text)
            if img_prompt:
                image_gen(img_prompt, "output_image.png")
                previous_command_was_generate_image = True
                continue

            automation(text)
            Function_cmd(text)
            greetings(text)
            if text in bye_key_word:
                x = random.choice(res_bye)
                speak(x)
                system_active = False  # Set system to inactive
                return  # Exit comain and go back to main loop
            response = brain_cmd(text)
            speak(response)

def main():
    global system_active
    recognized = False
    first_run = True
    while True:
        if first_run or not system_active:  # Check if it's the first run or system is inactive
            recognized = run_face_recognition(timeout=10)
            first_run = False

        if recognized:
            welcome()
            system_active = True  # Set system to active
            comain()
        else:
            speak("Access denied!")

        # Wait for wake command or activation command
        while True:
            wake_cmd = hearing().lower()
            if wake_cmd in wake_key_word:
                system_active = True  # Reactivate system
                break
            elif any(phrase in wake_cmd for phrase in face_recg_cmd):
                recognized = run_face_recognition(timeout=10)
                if recognized:
                    welcome()
                    system_active = True  # Set system to active
                    comain()
                    break
            else:
                # Handle other commands or continue waiting
                pass

def yaisy():
    t1 = threading.Thread(target=main)
    t2 = threading.Thread(target=battery_alert)
    t3 = threading.Thread(target=check_pluggin_status())
    t4 = threading.Thread(target=advice)
    t5 = threading.Thread(target=joke)
    t1.start()
    t2.start()
    t3.start()
    t4.start()
    t5.start()
    t1.join()
    t2.join()
    t3.join()
    t4.join()
    t5.join()

if __name__ == "__main__":
    yaisy()