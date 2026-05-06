import difflib
import random
import webbrowser
from yaisy_data.yaisy_dlg_data.dlg import websites,open_dlg, success_open,open_maybe,sorry_open
from YAISY_FUNCTIONS.SPEAK.speak import speak

def open_web(text):
    website_name_lower=text.lower()

    if website_name_lower in websites:
        random_dlg=random.choice(open_dlg)
        speak(random_dlg+text)
        url=websites[website_name_lower]
        webbrowser.open(url)
        random_success=random.choice(success_open)
        speak(random_success)

    else:
        matches=difflib.get_close_matches(website_name_lower,websites.keys(),n=1,cutoff=0.6)

        if matches:
            random_dlg=random.choice(open_dlg)
            random_open2=random.choice(open_maybe)
            closest_match=matches[0]
            speak(random_open2+random_dlg+text)
            url=websites[closest_match]
            webbrowser.open(url)
            random_success=random.choice(success_open)
            speak(random_success)

        else:
            random_sorry=random.choice(sorry_open)
            speak(random_sorry+"named"+text)

# open_web("open chrome")