import pyautogui as ui #Imports the pyautogui module and aliases it as ui.  used for programmatically controlling the mouse and keyboard.
import random
import time
from yaisy_data.yaisy_dlg_data.dlg import s1, s2
from YAISY_FUNCTIONS.SPEAK.speak import speak

def search_manual(text):
   text = text .replace("search","")#Removes the word "search" from the text argument to ensure it doesn't get included in the search query.
   ui.press("/")#Simulates pressing the / key to focus the search bar.
   ui.write(text) #Simulates typing the text argument into the search bar.
   s12 = random.choice(s1) # Selects a random string from the s1 list and assigns it to s12.
   speak( s12 ) # Calls the speak function to say the randomly chosen dialogue from s1
   time.sleep(0.5) #Pauses the execution of the script for 0.5 seconds.
   ui.press("enter") # Simulates pressing the enter key to initiate the search.
   s12 = random.choice(s2) #Selects a random string from the s2 list and assigns it to s12.
   speak(s12) #Calls the speak function to say the randomly chosen dialogue from s2.




