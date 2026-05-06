from YAISY_BRAIN.MAIN_BRAIN.GOOGLE_BIG_DATA.google_big_data import deep_search
from yaisy_data.yaisy_dlg_data.dlg import img_trigger_phrases
import os
from dotenv import load_dotenv

# Use the correct new SDK package
from google import genai

load_dotenv()

# Load Q&A dictionary from prompts file
def load_qa_data(file_path):
    qa_dict = {}
    try:
        with open(file_path, "r", encoding="utf-8", errors="replace") as f:
            for line in f:
                line = line.strip()
                if not line:
                    continue
                parts = line.split(":")
                if len(parts) != 2:
                    continue
                q, a = parts
                qa_dict[q.strip()] = a.strip()
    except FileNotFoundError:
        pass
    return qa_dict

base_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", ".."))
qa_file_path = os.path.join(base_dir, "yaisy_data", "brain_data", "PROMPTS", "queries.txt")
qa_dict = load_qa_data(qa_file_path)

# Set up Gemini as the AI backend using the new google.genai client
_gemini_client_1 = None
_gemini_client_2 = None

def _get_gemini_client(key_index=1):
    global _gemini_client_1, _gemini_client_2
    
    # Priority swap: key_index=1 now fetches GEMINI_API_KEY_2 (New key with full limit)
    if key_index == 1:
        if _gemini_client_2 is None:
            api_key = os.environ.get("GEMINI_API_KEY_2")
            if api_key:
                _gemini_client_2 = genai.Client(api_key=api_key)
        return _gemini_client_2
    else:
        if _gemini_client_1 is None:
            api_key = os.environ.get("GEMINI_API_KEY")
            if api_key:
                _gemini_client_1 = genai.Client(api_key=api_key)
        return _gemini_client_1

def groq_fallback(system_prompt, text):
    """Fallback to Groq API using Llama 3 for fast, free-tier processing."""
    import requests
    api_key = os.environ.get("GROQ_API_KEY")
    if not api_key:
        return None
    url = "https://api.groq.com/openai/v1/chat/completions"
    headers = {
        "Authorization": f"Bearer {api_key}",
        "Content-Type": "application/json"
    }
    data = {
        "model": "llama3-8b-8192",
        "messages": [
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": text}
        ],
        "max_tokens": 150
    }
    try:
        response = requests.post(url, headers=headers, json=data, timeout=10)
        response.raise_for_status()
        ans = response.json()["choices"][0]["message"]["content"]
        return ans.strip()
    except Exception as e:
        print(f"[Groq fallback error] {e}")
        return None

def brain_cmd(text):
    """
    Main AI brain:
    1. Check local Q&A dictionary first (instant).
    2. Fall back to Gemini AI for general questions.
    3. Fall back to web search if Gemini fails.
    """
    text = text.strip()
    if not text:
        return "I didn't catch that, mam."

    # 1. Local Q&A lookup
    if text in qa_dict:
        return qa_dict[text]

    # 2. Gemini AI
    try:
        client = _get_gemini_client(1)
        if client:
            from yaisy_data.memory_manager import load_memories
            memories = load_memories()
            mem_prompt = f" Here are some things you should remember about the user: {memories}" if memories else ""
            
            system_prompt = (
                "You are Yaisy, a helpful, friendly AI voice assistant. "
                "Keep responses SHORT and natural — 1 to 2 sentences max. "
                "Always address the user as 'mam'." + mem_prompt
            )
            
            try:
                # Try primary model
                response = client.models.generate_content(
                    model='gemini-2.5-flash',
                    contents=f"{system_prompt}\n\nUser: {text}"
                )
                ans = response.text.strip()
                if ans:
                    return ans
            except Exception as e:
                if "503" in str(e) or "429" in str(e):
                    # Key Rotator: Try the second Gemini API key first!
                    client_2 = _get_gemini_client(2)
                    if client_2:
                        print(f"[Brain Key Rotator] Key 1 busy, swapping to Key 2...")
                        try:
                            response = client_2.models.generate_content(
                                model='gemini-2.5-flash',
                                contents=f"{system_prompt}\n\nUser: {text}"
                            )
                            ans = response.text.strip()
                            if ans:
                                return ans
                        except Exception:
                            pass # If key 2 also fails, fall through to Groq
                            
                    print(f"[Brain fallback] Gemini hit limit, switching to Groq API (Llama 3)...")
                    groq_ans = groq_fallback(system_prompt, text)
                    if groq_ans:
                        return groq_ans
                    
                    # If Groq also fails, try older Gemini
                    print(f"[Brain fallback] Groq failed, trying Gemini 2.0...")
                    response = client.models.generate_content(
                        model='gemini-2.0-flash',
                        contents=f"{system_prompt}\n\nUser: {text}"
                    )
                    ans = response.text.strip()
                    if ans:
                        return ans
                else:
                    raise e
    except Exception as e:
        print(f"[Gemini error] {e}")

    # 3. Web search fallback
    try:
        ans = deep_search(text)
        if ans:
            return ans
    except Exception as e:
        print(f"[Search error] {e}")

    return "I'm sorry mam, I couldn't find an answer to that."

def check_for_image_gen(text):
    """Check if the user is requesting image generation and extract the prompt."""
    for phrase in img_trigger_phrases:
        if phrase in text:
            prompt = text.split(phrase, 1)[1].strip()
            return prompt
    return None

def vision_brain_cmd(text, image_path):
    """Pass a screenshot and the user's prompt to Gemini for analysis."""
    from PIL import Image
    try:
        client = _get_gemini_client(1)
        if not client:
            return "I am unable to connect to my AI brain."
        
        img = Image.open(image_path)
        system_prompt = "You are Yaisy, a helpful AI assistant. You are looking at a screenshot of the user's computer screen. Answer their question concisely."
        
        # Try up to 3 times to bypass rate limits
        for attempt in range(3):
            try:
                # Try the primary model
                response = client.models.generate_content(
                    model='gemini-2.5-flash',
                    contents=[f"{system_prompt}\n\nUser: {text}", img]
                )
                return response.text.strip()
            except Exception as e:
                if "429" in str(e):
                    # Key Rotator: Try the second key before waiting
                    client_2 = _get_gemini_client(2)
                    if client_2:
                        print(f"[Vision Key Rotator] Key 1 busy, instantly swapping to Key 2...")
                        try:
                            response = client_2.models.generate_content(
                                model='gemini-2.5-flash',
                                contents=[f"{system_prompt}\n\nUser: {text}", img]
                            )
                            return response.text.strip()
                        except Exception:
                            pass # Fall through to wait loop if both keys fail
                            
                    import time
                    print(f"[Vision rate limit] Both API keys busy, waiting 15 seconds to retry (Attempt {attempt+1}/3)...")
                    time.sleep(15)
                    continue
                elif "503" in str(e):
                    # Server is temporarily down, fallback to another model
                    print(f"[Vision fallback] Gemini 2.5 is 503 busy, trying flash-latest...")
                    response = client.models.generate_content(
                        model='gemini-flash-latest',
                        contents=[f"{system_prompt}\n\nUser: {text}", img]
                    )
                    return response.text.strip()
                else:
                    raise e
                    
        return "Sorry mam, Google's Vision servers are completely overloaded right now. Please try again in a few minutes."

    except Exception as e:
        print(f"[Vision error] {e}")
        return "Sorry mam, I couldn't see the screen clearly because my AI servers are too busy right now."

if __name__ == "__main__":
    while True:
        user_input = input("You: ")
        if user_input.lower() in ["exit", "quit"]:
            break
        print("Yaisy:", brain_cmd(user_input))