import requests # Used to make HTTP requests.
import json # Used to parse JSON responses.
import re #Regular expressions for string matching and substitution.
import os # module provides a way to interact with the operating system. It offers functions to work with the file system, handle environment variables, execute system commands, and more
from typing import Optional # A type hinting utility.
from dotenv import load_dotenv; load_dotenv() #Loads environment variables from a .env file into the program's environment.enhancing security and flexibility

class DeepSeekAPI: # A class that provides methods to interact with the DeepSeek API.
    """
    A class to interact with the DeepSeek API for initiating chat sessions.
    """

    def __init__(self, api_token: Optional[str] = os.environ.get("DEEPSEEK")):
        """
        Initializes the DeepSeekAPI with necessary authorization headers.

        Args:
            api_token (str): The Bearer token for API authorization.
        """
        self.auth_headers = {
            'Authorization': f'Bearer {api_token}'
        }
        #Stores the authorization headers for API requests.

        self.api_base_url = 'https://chat.deepseek.com/api/v0/chat'
        # Base URL for the DeepSeek API.

        self.api_session = requests.session()
        #A requests.Session object for persistent HTTP connections with the headers updated to include authorization.

        self.api_session.headers.update(self.auth_headers)

    def clear_chat(self) -> None:
        """
        Clears the chat context by making a POST request to the clear_context endpoint.
        """
        clear_payload = {"model_class": "deepseek_chat", "append_welcome_message": False}
        #Payload to send in the request.

        clear_response = self.api_session.post(f'{self.api_base_url}/clear_context', json=clear_payload)
        #Response from the API.

        clear_response.raise_for_status()  # Raises an HTTPError if the HTTP request returned an unsuccessful status code

    def generate(self, user_message: str, response_temperature: float = 1.0, model_type: Optional[str] = "deepseek_chat", verbose: bool = False) -> str:
        """
        Generates a response from the DeepSeek API based on the provided message.

        Args:
            user_message (str): The message to send to the chat API.
            response_temperature (float, optional): The creativity level of the response. Defaults to 1.0.
            model_type (str, optional): The model class to be used for the chat session.
            verbose (bool, optional): Whether to print the response content. Defaults to False.

        Returns:
            str: The concatenated response content received from the API.

        Available models:
            - deepseek_chat
            - deepseek_code
        """
        request_payload = {
            "message": user_message,
            "stream": True,
            "model_preference": None,
            "model_class": model_type,
            "temperature": response_temperature
        }
        api_response = self.api_session.post(f'{self.api_base_url}/completions', json=request_payload, stream=True)
        api_response.raise_for_status()

        combined_response = "" #A string to accumulate the response content.
        for response_line in api_response.iter_lines(decode_unicode=True, chunk_size=1):
            if response_line:
                cleaned_line = re.sub("data:", "", response_line)
                response_json = json.loads(cleaned_line)
                response_content = response_json['choices'][0]['delta']['content']
                if response_content and not re.match(r'^\s{5,}$', response_content):
                    if verbose: print(response_content, end="", flush=True)
                    combined_response += response_content

        return combined_response

# Example usage
if __name__ == "__main__":

    api = DeepSeekAPI()
    while True:
        print("\nYou: ", end="", flush=True)
        user_query = input()

        if user_query == "/bye":
            api.clear_chat()
            break

        print("Yaisy: ", end="", flush=True)
        api_response_content = api.generate(user_message=user_query, model_type='deepseek_chat', verbose=True)
        print("\n\n" + api_response_content)