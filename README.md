<div align="center">
  <h1>🤖 Yaisy 3: Advanced AI Desktop Assistant</h1>
  <p>A hybrid cloud/local voice-activated assistant featuring face-recognition security, multimodal computer vision, and real-time screen automation.</p>
</div>

---

## 🎥 Demonstration Video
*(Upload a 60-second video of Yaisy unlocking via face, looking at your screen, and opening an app to YouTube or GitHub, and link it here!)*
[![Watch the demo](https://img.youtube.com/vi/YOUR_YOUTUBE_VIDEO_ID/maxresdefault.jpg)](https://youtu.be/YOUR_YOUTUBE_VIDEO_ID)

---

## 🚀 Features

The **"JARVIS Protocol" Architecture** makes Yaisy an indestructible desktop companion:

* **Biometric Face Lock:** Enforces local computer security using an offline OpenCV Haar Cascade & LBPH Face Recognizer. The assistant remains locked until the primary user's face is verified.
* **Multimodal Computer Vision:** Can take a real-time screenshot of the user's desktop, send it to the **Google Gemini 2.5 Vision** model, and answer context-aware questions about what is on the screen.
* **The Limitless Brain (API Fallback Engine):** Employs a robust Cloud/Local fallback architecture. If the primary Gemini model hits API rate limits (HTTP 429), the assistant instantly reroutes the conversation to the ultra-fast **Groq Llama-3 8B** API.
* **Offline Graceful Degradation:** Uses Google Speech Recognition for high-accuracy online transcription. If the Wi-Fi connection drops, Yaisy intercepts the network error and gracefully degrades to **PocketSphinx** for complete offline STT capability.
* **Desktop Automation Engine:** Uses `pyautogui` and `Selenium` to natively control the mouse, keyboard, and browser dynamically based on AI intents.

---

## 🛠️ Tech Stack

* **Language:** Python 3.11
* **AI & LLMs:** Google GenAI SDK (`gemini-2.5-flash`), Groq SDK (`llama3-8b-8192`)
* **Computer Vision:** OpenCV (`cv2`), MediaPipe
* **Speech-to-Text (STT):** SpeechRecognition, PocketSphinx (Offline)
* **Text-to-Speech (TTS):** Pyttsx3
* **Desktop Automation:** PyAutoGUI, Selenium WebDriver

---

## ⚙️ Local Installation

### 1. Clone the Repository
```bash
git clone https://github.com/YOUR_USERNAME/yaisy-assistant.git
cd yaisy-assistant
```

### 2. Install Dependencies
```bash
pip install -r requirements.txt
pip install pocketsphinx  # Required for offline voice fallback
```

### 3. Configure API Keys
Create a `.env` file in the root directory and add your free-tier API keys:
```env
GEMINI_API_KEY="your_google_gemini_key_here"
GROQ_API_KEY="your_groq_llama3_key_here"
```

### 4. Train the Security Camera (Optional)
To lock the assistant to your face:
1. Run `python SECURITY/FACE_lock/sample_gen.py` to capture 10 photos of your face.
2. Run `python SECURITY/FACE_lock/model_trainer.py` to train the LBPH model.

### 5. Launch Yaisy
```bash
python main1.py
```
*Note: Ensure your webcam is unplugged from other apps, as Yaisy requires direct access for Face Lock upon boot.*
