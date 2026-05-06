from YAISY_AUTOMATION.battery_automation.battery_alert import *
from YAISY_AUTOMATION.battery_automation.battery_plug_check import *
from YAISY_AUTOMATION.battery_automation.check_battery_percentage import *

def battery_cmd(text):
    if "check battery percentage" in text or "battery percentage" in text:
        battery_percentage()
        return True

    elif "check plug" in text or "check battery plug" in text:
        check_pluggin_status1()
        return True

    elif "give me the battery alert" in text or "battery alert" in text:
        battery_alert1()
        return True

    else:
        pass

# battery_cmd("check battery percentage")
