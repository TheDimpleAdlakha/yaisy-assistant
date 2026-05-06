from selenium.webdriver.support import expected_conditions as EC  #  ensuring that certain elements or states are present before moving on.
from bs4 import BeautifulSoup
from selenium import webdriver #Provides the main interface for using WebDriver with different web browsers.
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.keys import Keys   # This import provides a way to send special keystrokes to elements, such as pressing the Enter key, arrow keys, etc.
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By   # we use By class to locate the elements within the web.
import re
from selenium.webdriver.support.wait import WebDriverWait
import nltk

def search_and_extract(text):
    try:
        chrome_options = Options()
        chrome_options.add_argument("--headless")

        # Set the path to your ChromeDriver executable using webdriver-manager
        chrome_service = Service(ChromeDriverManager().install())
        driver = webdriver.Chrome(service=chrome_service, options=chrome_options)
        # Open Google in the browser
        driver.get("https://www.google.com")
        # Find the search box using its name attribute value
        search_box = driver.find_element("name", "q")  # element should be located by its name attribute, and 'q' is the value of the name attribute.



        # Type the search query
        search_query = text
        search_box.send_keys(search_query)

        # Submit the form
        search_box.send_keys(Keys.RETURN)

        # Wait for the search box to be present (adjust the timeout as needed)
        WebDriverWait(driver, 10).until(EC.presence_of_element_located((By.NAME, 'q')))

        # Find the first search result element
        first_result = driver.find_element(By.CSS_SELECTOR, 'div.g')
        """
        find_element - This is a method provided by Selenium’s WebDriver class. It is used to find a single web element on the current page. If there are multiple elements matching the criteria, it returns the first one it encounters.
        By.CSS_SELECTOR - specifies that the method should use a CSS selector to find the element. A CSS selector is a string used to select elements on a web page based on their CSS attributes.  
        div.g': This is the CSS selector string used to find the element. In this case, div.g selects any <div> element with a class attribute of g. On a Google search results page, each search result is typically contained within a <div> element with the class g.      
              
        """

        # Extract the link of the first result
        first_result_link = first_result.find_element(By.CSS_SELECTOR, 'a').get_attribute('href')
        """ 
        'a' -- This CSS selector string targets all <a> elements within the first_result element. Since we are using find_element, it will return the first <a> element it finds.

        """
        # Visit the first result link
        driver.get(first_result_link)

        # Extract the webpage content
        webpage_content = driver.page_source

        # Parse the webpage content with BeautifulSoup
        soup = BeautifulSoup(webpage_content, 'html.parser')

        # Extract text from the webpage, excluding script and style tags
        webpage_text = ' '.join([p.get_text() for p in soup.find_all('p')])

        # Extract keywords or relevant information based on your specific requirements
        # For example, you can use a keyword extraction library or manually define keywords

        # Extract and print the first 8-9 sentences from the webpage text
        sentences = re.split(r'(?<=[.!?])\s', webpage_text)
        result_text = '. '.join(sentences[:9])
        return result_text


    except Exception as e:
        print("An error occurred:", e)
        return None
    finally:
        driver.quit()




#########################################
from sumy.parsers.plaintext import PlaintextParser
from sumy.nlp.tokenizers import Tokenizer
from sumy.summarizers.lsa import LsaSummarizer

def summarize_text(text, sentences_count=5):
    parser = PlaintextParser.from_string(text, Tokenizer("english"))
    summarizer = LsaSummarizer()
    summary = summarizer(parser.document, sentences_count)
    return ' '.join([str(sentence) for sentence in summary])

# Example usage
def summary(text):
    text_to_summarize = text
    summary_result = summarize_text(text_to_summarize)
    return summary_result

def deep_search(text):
    x = text
    y = search_and_extract(x)
    if not y:
        return None
    z = summary(y)
    return z

# deep_search("how to make maggie")
# deep_search("what is ai")
# deep_search("what is deep learning")