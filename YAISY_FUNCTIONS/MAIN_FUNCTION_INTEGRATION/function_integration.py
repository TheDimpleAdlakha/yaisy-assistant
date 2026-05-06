from YAISY_FUNCTIONS.CHECK_INTERNET_SPEED.check_speed import *
from YAISY_FUNCTIONS.FIND_MY_IP.find_my_ip import *
from YAISY_FUNCTIONS.CLOCK.clock import what_is_time


def Function_cmd(text):
    if "check internet speed" in text or "check speed test" in text or "speed test" in text or "internet speed" in text or "what is my internet speed" in text:
        check_internet_speed()
        return True

    elif "find my ip" in text or "ip address" in text or "what is my IP address" in text or "tell me my IP address" in text:
        speak("your ip address is " + find_my_ip())
        return True

    elif "what is the time" in text or "what's the time" in text or "what time is" in text or "tell me the time" in text:
        what_is_time()
        return True

    else:
        return False