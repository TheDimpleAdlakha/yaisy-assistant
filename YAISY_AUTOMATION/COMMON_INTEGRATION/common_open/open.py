import time
import pyautogui as ui
from yaisy_data.yaisy_dlg_data.dlg import open_dlg
import random
from YAISY_FUNCTIONS.SPEAK.speak import speak

def open(text):
    x = random.choice(open_dlg)
    speak(x+""+text)
    time.sleep(0.5)
    ui.hotkey("win")
    time.sleep(0.2)
    ui.write(text)
    time.sleep(0.5)
    ui.press("enter")

# open("open youtube")