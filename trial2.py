from selenium.webdriver.chrome import webdriver
from selenium.webdriver.chrome.service import Service
from YAISY_FUNCTIONS.SPEAK.speak import chrome_driver_path
from selenium.webdriver.chrome.options import Options

options = webdriver.ChromeOptions()
options.add_argument('--log-level=3')  # Set logging level (0 = ALL, 1 = DEBUG, 2 = INFO, 3 = WARNING)
service = Service(chrome_driver_path)
service.start()

driver = webdriver.Chrome(service=Service, options=Options)
driver.get("http://www.example.com")
print(driver.title)
driver.quit()
