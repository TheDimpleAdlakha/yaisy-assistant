import random
import time
import pyautogui as ui #Imports the pyautogui module, which allows for programmatic control of the mouse and keyboard, and aliases it as u
import webbrowser #Imports the webbrowser module, which allows for the opening of URLs in web browsers.
from yaisy_data.yaisy_dlg_data.dlg import yt_search, s1, s2
from YAISY_FUNCTIONS.SPEAK.speak import speak

def youtube_search(text):
   dlg = random.choice(yt_search) #Selects a random string from the yt_search list and assigns it to dlg.
   speak(dlg) #: Calls the speak function to say the randomly chosen dialogue from yt_search.
   webbrowser.open("https://www.youtube.com/") #Opens the YouTube homepage in the default web browser.
   time.sleep(2) #Pauses the execution of the script for 2 seconds to allow the web page to load.
   ui.press("/") #: Simulates pressing the / key, which typically focuses the search bar on YouTube.
   ui.write(text) #Simulates typing the text argument into the search bar.
   s12 = random.choice(s1) # Selects a random string from the s1 list and assigns it to s12.
   speak( s12 )#Calls the speak function to say the randomly chosen dialogue from s1.
   time.sleep(0.5) #Pauses the execution of the script for 0.5 seconds.
   ui.press("enter") #Simulates pressing the enter key to initiate the search.
   s12 = random.choice(s2) #Selects a random string from the s2 list and assigns it to s12.
   speak(s12) # Calls the speak function to say the randomly chosen dialogue from s2.
# youtube_search("ben 10")




