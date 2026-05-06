import random
import time
import requests
from YAISY_FUNCTIONS.LISTENING.hear import listen
from YAISY_FUNCTIONS.SPEAK.speak import speak

def get_random_advice():
    # we created a dictionary 'header' and The key in the dictionary 'accept' to tells the server that the client (your code) expects a JSON response.
    headers = {
        'Accept': 'application/json'
    }
    res = requests.get("https://api.adviceslip.com/advice", headers=headers).json()
    return res["slip"]["advice"]


def advice():
    while True:
        x = [600,550,580,400,3000,800,700,8200,8000,50,568]
        x = random.choice(x)
        time.sleep(x)
        speak("i have a suggestion for you , mam")
        text = listen().lower()
        if "yes tell me" in text or "yes" in text or "what" in text or "hmm" in text or "what suggestion" in text:
            advice = get_random_advice()
            speak(advice)
            pass

        else:
            speak("no problem mam, i thought you needed some advice !")
            pass

        # JSON is a lightweight data - interchange format that's easy for humans to read and write and easy for machines to parse and generate.
        # .json():- Converts the response from the server into a JSON object (a dictionary in Python).
        # the JSON response from the API should have a nested structure.
        # res["slip"]:- This accesses the value associated with the key "slip" in the dictionary
        # res["slip"]["advice"]:- This further accesses the value associated with the key "advice" in the nested dictionary

# advice()