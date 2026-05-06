import random
import time
import requests
from YAISY_FUNCTIONS.LISTENING.hear import listen
from YAISY_FUNCTIONS.SPEAK.speak import speak
# from yaisy_data.yaisy_dlg_data.dlg import feel_sad, feel_sad_reply

def get_random_joke():
    headers = {
        'Accept' : 'application/json'
    }
    res = requests.get("https://icanhazdadjoke.com/", headers=headers).json()
    return res["joke"]

def joke():
    while True:
        x = [600,550,580,400,3000,800,700,8200,8000,50,568]
        x = random.choice(x)
        time.sleep(x)
        speak("i have a joke for you , mam")
        text = listen().lower()
        if "yes tell me" in text or "yes" in text:
            advice = get_random_joke()
            speak(advice)
            pass

        else:
            speak("no problem mam, I just want to include some entertainment in your day")
            pass

# joke()

# def joke1(text):
#     if text == feel_sad:
#         reply = random.choice(feel_sad_reply)
#         speak(reply)
#         time.sleep(3)
#         speak("well I have a joke to lift your mood a bit my dear")
#         advice = get_random_joke()
#         speak(advice)
#
#     else:
#         pass
#
#
# # joke1("I am not feeling well")