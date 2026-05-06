import random
import time
import psutil
from YAISY_FUNCTIONS.SPEAK.speak import speak
from yaisy_data.yaisy_dlg_data.dlg import plug_in, plug_out

def check_pluggin_status():
    battery=psutil.sensors_battery()
    previous_state=battery.power_plugged

    while True:
        time.sleep(5)  # Check every 5 seconds, not a CPU-hogging busy loop
        battery=psutil.sensors_battery()

        if battery.power_plugged != previous_state:
            if battery.power_plugged:
                random_low=random.choice(plug_in)
                speak(random_low)

            else:
                random_low=random.choice(plug_out)
                speak(random_low)
            previous_state = battery.power_plugged


previous_state=None
plug_in1 = ["charger is plugged check confirm", "battery is charging that means charger is plugged check completed"]
plug_out1 = ["charger status unplugged", "battery is not charging that means charger is not plugged check completed"]


def check_pluggin_status1():
    global previous_state
    battery = psutil.sensors_battery()
    if battery.power_plugged != previous_state:
        if battery.power_plugged:
            random_low=random.choice(plug_in1)
            speak(random_low)

        else:
            random_low = random.choice(plug_out1)
            speak(random_low)
        previous_state = battery.power_plugged



#The program is designed to speak a message only when there is a change in the power plug status   .
#Initial Status Check: The program retrieves the initial power plug status when it starts.
#Continuous Monitoring (with check_plugin_status): In the check_plugin_status function, the program continuously checks the current power plug status in an infinite loop.
#State Change Detection: Each time it checks the power plug status, it compares it to the previous status stored in previous_state.
#Speak on Change: If the current status is different from the previous status, it selects a random phrase from the appropriate list (plug_in if plugged in, plug_out if unplugged) and uses the speak function to say it.
#Update Previous State: The previous_state variable is updated to the current status after speaking, so the next check can detect a new change if it occurs.
#Key Differences Between check_plugin_status and check_plugin_status1
# Global Variable Usage: check_plugin_status1 uses a global variable (previous_state) to keep track of the previous power plug status, while check_plugin_status initializes previous_state within the function.
# Phrases Lists: check_plugin_status1 uses different lists (plug_in1, plug_out1) for the phrases compared to check_plugin_status (plug_in, plug_out).
# Loop Structure: check_plugin_status runs in an infinite loop, constantly checking the battery status, whereas check_plugin_status1 is designed to be called once and checks the battery status without a loop.
#Global Variable
# A global variable is a variable that is defined outside of any function and is accessible from any function within the same module. In the context of the second function (check_plugin_status1), the global variable previous_state is used to maintain the state between calls to the function.
#"Alright, listen up. This is tech wizardry in action. It keeps a keen eye on your device's power status, alerting you every time you plug in or unplug. Think of it as having Iron Man's intelligence embedded in your system, delivering updates with precision and style. Because why settle for less when you can have the best?"


# check_plugin_status()




