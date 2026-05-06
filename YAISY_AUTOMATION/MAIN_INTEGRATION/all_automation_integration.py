from YAISY_AUTOMATION.yaisy_automation_websearch.web_search_integration import *
from YAISY_AUTOMATION.YAISY_AUTOMATION_YT.yt_integration import *
from YAISY_AUTOMATION.battery_automation.battery_integration import *
from YAISY_AUTOMATION.COMMON_INTEGRATION.Common_integration.common_integration import common_cmd

def automation(text):

    if youtube_cmd(text):
        return
    google_cmd(text)
    battery_cmd(text)
    common_cmd(text)

# automation("open chrome website")
