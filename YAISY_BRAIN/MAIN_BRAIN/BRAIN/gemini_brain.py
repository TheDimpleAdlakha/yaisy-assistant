from YAISY_BRAIN.MAIN_BRAIN.GOOGLE_BIG_DATA.google_big_data import deep_search
# from YAISY_BRAIN.MAIN_BRAIN.GOOGLE_SMALL_DATA.google_small_data import search_brain
from yaisy_data.yaisy_dlg_data.dlg import img_trigger_phrases
import requests
import os
from dotenv import load_dotenv

load_dotenv()

# Set the API key directly in the script or from .env
API_KEY = os.getenv("GEMINI_API_KEY", "AIzaSyAEru0Imw-MwCaFVYs6bSBqkqrfhxsP-w0")
API_URL = f'https://generativelanguage.googleapis.com/v1beta/models/gemini-1.5-pro-latest:generateContent?key={API_KEY}'



def load_qa_data(file_path):
    qa_dict = {}
    with open(file_path, "r", encoding="utf-8", errors="replace") as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            parts = line.split(":")
            if len(parts) != 2:
                continue
            q, a = parts
            qa_dict[q] = a
    return qa_dict


base_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", ".."))
qa_file_path = os.path.join(base_dir, "yaisy_data", "brain_data", "PROMPTS", "queries.txt")
qa_dict = load_qa_data(qa_file_path)


def search_gemini(history):
    headers = {
        'Content-Type': 'application/json',
    }
    data = {
        'contents': [{'parts': [{'text': '\n'.join(history)}]}]
    }
    response = requests.post(API_URL, headers=headers, json=data)

    if response.status_code == 200:
        result = response.json()
        if 'candidates' in result and len(result['candidates']) > 0:
            return result['candidates'][0]['content']['parts'][0]['text']
        else:
            return "No valid response received from Gemini API."
    else:
        return f"An error occurred: {response.status_code} - {response.text}"


def brain_cmd(text, history):
    text = text.strip()
    # Add user message to history
    history.append(f'User: {text}')

    # Check if the query exists in the local data (qa_dict)
    if text in qa_dict:
        response_text = qa_dict[text]
        history.append(f'Yaisy: {response_text}')
        return response_text, history
    else:
        # Try to get an answer from Gemini
        ans = search_gemini(history)
        if ans.startswith("No valid response received from Gemini API.") or ans.startswith("An error occurred:"):
            # If Gemini doesn't provide an answer, perform a Google search
            ans = deep_search(text)
            # if not ans:
            #     ans = search_brain(text)
        else:
            history.append(f'Yaisy: {ans}')
        return ans, history


def check_for_image_generation(text):
    for phrase in img_trigger_phrases:
        if phrase in text:
            prompt = text.split(phrase, 1)[1].strip()
            return prompt
    return None


if __name__ == "__main__":
    # Initialize conversation history
    conversation_history = []

    # Example usage
    while True:
        user_input = input("You: ")
        if user_input.lower() in ["exit", "quit"]:
            break
        response, conversation_history = brain_cmd(user_input, conversation_history)
        print("Yaisy: ", response)