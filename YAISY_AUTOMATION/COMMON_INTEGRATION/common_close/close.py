import random
import pyautogui as ui
from yaisy_data.yaisy_dlg_data.dlg import closedlg
from YAISY_FUNCTIONS.SPEAK.speak import speak
closedlg_random = random.choice(closedlg)

def close():
    speak(closedlg_random)
    ui.hotkey("alt","f4")

# close()
