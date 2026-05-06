import random
from yaisy_data.yaisy_dlg_data.dlg import welcomedlg
from YAISY_FUNCTIONS.SPEAK.speak import speak

def welcome():
    welcome=random.choice(welcomedlg)
    speak(welcome)

# welcome()