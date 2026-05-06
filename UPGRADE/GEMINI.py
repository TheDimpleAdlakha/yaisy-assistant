import os
import requests


# Set the API key directly in the script
API_KEY = "AIzaSyAEru0Imw-MwCaFVYs6bSBqkqrfhxsP-w0"
API_URL = f'https://generativelanguage.googleapis.com/v1beta/models/gemini-1.5-flash-latest:generateContent?key={API_KEY}'

def search_gemini(question):
    headers = {
        'Content-Type': 'application/json',
    }
    data = {
        'contents': [
            {
                'parts': [
                    {
                        'text': question
                    }
                ]
            }
        ]
    }
    response = requests.post(API_URL, headers=headers, json=data)

    if response.status_code == 200:
        result = response.json()
        # print("Full response from Gemini API:", result)  # Debugging: Comment out this line
        if 'candidates' in result and len(result['candidates']) > 0:
            return result['candidates'][0]['content']['parts'][0]['text']
        else:
            return "No valid response received from Gemini API."
    else:
        return f"An error occurred: {response.status_code} - {response.text}"


# Example usage
question = "how to make 2 min maggie"
answer = search_gemini(question)
print(answer)