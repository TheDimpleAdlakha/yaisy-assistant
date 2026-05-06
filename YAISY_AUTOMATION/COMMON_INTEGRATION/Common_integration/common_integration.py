from YAISY_AUTOMATION.COMMON_INTEGRATION.common_close.close import *
from  YAISY_AUTOMATION.COMMON_INTEGRATION.common_open.open import *

def common_cmd(text):
    if "open" in text or "kholo" in text:
        text = text.replace("open", "")
        text = text.replace("kholo", "")
        text = text.strip()
        # Don't trigger desktop open for website commands
        if "website" not in text and "site" not in text:
            open(text)


    if "close" in text or "band kr do" in text:
        close()


    else:
        pass

# common_cmd("open chrome")
