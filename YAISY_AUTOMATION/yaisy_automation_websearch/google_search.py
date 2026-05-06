import pywhatkit
import random
from yaisy_data.yaisy_dlg_data.dlg import search_result
from YAISY_FUNCTIONS.SPEAK.speak import speak

def search_google(text):
    dlg=random.choice(search_result)
    pywhatkit.search(text)
    speak(dlg)

# search_google("how to make maggie")
