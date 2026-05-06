import datetime
from YAISY_FUNCTIONS.SPEAK.speak import speak

def what_is_time():
    try:
        current_time = datetime.datetime.now().strftime("%I:%M %p")
        speak(f"The time is {current_time}")

    except Exception as e:
        error_msg = f"an error occured: {e}"
        print(error_msg)
        speak(error_msg)

# what_is_time()