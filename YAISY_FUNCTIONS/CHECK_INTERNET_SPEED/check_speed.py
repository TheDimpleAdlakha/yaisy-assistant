import time
from selenium import webdriver
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.common.by import By #By: A class that provides a set of predefined locator strategies to find elements on a web page.
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.chrome.service import Service as ChromeService #The class being imported from the service module. This class is used to manage the ChromeDriver service.
from selenium.webdriver.support.ui import WebDriverWait #The WebDriverWait class is used to define explicit waits in Selenium. Explicit waits are used to pause the execution of the script until a certain condition is met or until a specified timeout occurs.
from selenium.webdriver.support import expected_conditions as EC
from YAISY_FUNCTIONS.SPEAK.speak import speak

def get_internet_speed():
    try:
        chrome_option = Options()
        chrome_option.add_argument("--headless")
        # Set the path to your ChromeDriver executable using webdriver-manager
        service = ChromeService(ChromeDriverManager().install())
        driver = webdriver.Chrome(service = service, options = chrome_option)

        driver.get('https://fast.com/')
        speak("checking your internet speed.....")
        time.sleep(11)
        WebDriverWait(driver,60).until(EC.presence_of_element_located((By.ID,'speed-value')))
        # until(EC.presence_of_element_located((By.ID,'speed-value'))) :-- It waits until an element is present in the DOM (Document Object Model) of the web page,
        #(By.ID, 'speed-value'): This tuple specifies the strategy for locating the element:
        # By.ID: The locator strategy. It means the element will be located by its ID attribute.
        # 'speed-value': The actual ID value of the element you are waiting for.

        speed_element = driver.find_element(By.ID,'speed-value')
        speed_value = speed_element.text
        return speed_value
    except Exception as e:
        print(f"Error: {e}")
        return None
    finally:
        if driver:
            driver.quit()

def check_internet_speed():
    speed_result = get_internet_speed()
    if speed_result is not None:
        speak(f"mam, your internet speed is: {speed_result} Mbps")

    else:
        speak("Error: unabel to retrieve internet speed")

# check_internet_speed()








