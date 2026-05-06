import time # Imports the time module, which provides time-related functions.
import pywhatkit as kt # Imports the pywhatkit module, which provides various functions including the ability to play YouTube videos, and aliases it as kt
import random # Imports the random module, which provides functions to generate random numbers and make random choices.
import pyautogui as ui #Imports the pyautogui module, which allows for programmatic control of the mouse and keyboard, and aliases it as u
from yaisy_data.yaisy_dlg_data.dlg import playsong, playing_dlg
from YAISY_FUNCTIONS.SPEAK.speak import speak

def play_music_on_youtube(text):
   playdlg = random.choice(playsong) # Selects a random string from the playsong list and assigns it to playdlg.
   speak(playdlg) # Calls the speak function to say the randomly chosen dialogue from playsong.
   kt.playonyt(text) # Uses the playonyt function from the pywhatkit module to play a YouTube video based on the text argument.
   time.sleep(5) # Pauses the execution of the script for 5 seconds to allow the page to load.
   # Simulate a click on the play button
   # ui.press('space') # Simulates pressing the space bar, which can start the video if it’s not already playing.
   time.sleep(3) # Pauses the execution of the script for 3 seconds.
   playdlg = random.choice(playing_dlg) # Selects a random string from the playing_dlg list and assigns it to playdlg.
   speak(playdlg + text) # Calls the speak function to say the concatenated string of the randomly chosen dialogue from playing_dlg and the text argument.


# Call the function with the desired text
# play_music_on_youtube("stay by ghostly kisses")




