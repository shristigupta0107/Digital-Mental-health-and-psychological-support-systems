# ai_chat.py
import os
import requests
from dotenv import load_dotenv

load_dotenv()
OLLAMA_URL = os.getenv("OLLAMA_URL", "http://localhost:11434")

def call_ollama(prompt, model="llama2") -> str:
    """
    Call local Ollama server. Model name may differ depending on installation.
    Example assumes Ollama's /api/generate endpoint; adjust if your Ollama version differs.
    """
    try:
        url = OLLAMA_URL.rstrip("/") + "/api/generate"
        payload = {
            "model": model,
            "prompt": prompt,
            "max_tokens": 300,
            "stream": False
        }
        resp = requests.post(url, json=payload, timeout=60)
        resp.raise_for_status()
        data = resp.json()
        # The exact response shape depends on Ollama version; try common keys
        # Fallback: join text pieces if present
        if isinstance(data, dict):
            if "response" in data:
                return data["response"]
            if "text" in data:
                return data["text"]
            # sometimes returns a list of choices
            if "choices" in data and isinstance(data["choices"], list):
                texts = []
                for c in data["choices"]:
                    if isinstance(c, dict) and "content" in c:
                        texts.append(c["content"])
                if texts:
                    return "\n".join(texts)
        return str(data)
    except Exception as e:
        # fallback friendly message
        print("Ollama error:", e)
        return "Sorry — I'm having trouble generating a reply right now. Could you tell me more?"

def generate_bot_reply(user_message, detected_emotion=None):
    """
    Hybrid logic: for severe or negative emotions return supportive scripted messages,
    otherwise call LLM for empathetic replies.
    """
    # Basic high-risk keyword check (very conservative)
    low_safety_keywords = ["kill myself", "suicide", "hurt myself", "end my life", "want to die"]
    text_lower = (user_message or "").lower()
    for kw in low_safety_keywords:
        if kw in text_lower:
            # Safety response — do NOT provide methods or instructions.
            return ("I'm really sorry you're feeling this way. If you're in immediate danger, please contact "
                    "your local emergency services right away or reach out to a trusted adult or counselor. "
                    "If you can, please tell someone nearby that you need help. Would you like resources or a phone number to call?")

    # If frontend passed an emotion value, we respect it
    if detected_emotion:
        de = detected_emotion.lower()
        if de in ["sad", "depressed", "stressed", "anxious", "anxiety", "angry"]:
            # short empathetic reply and a suggested coping step, keep safe and general
            prompt = (f"You are a supportive non-clinical assistant for students. The user says: \"{user_message}\". "
                      f"Their detected emotion is: {detected_emotion}. Provide a short (2-3 sentence) empathetic reply, "
                      "one quick coping tip (breathing/grounding/exercise), and ask if they'd like to talk more. "
                      "Do not give medical advice, and include an encouragement to seek professional help if needed.")
            return call_ollama(prompt, model="llama2")
        # otherwise, neutral/positive - ask followup via LLM
    # default LLM flow
    prompt = (f"You are a gentle, empathetic assistant. Reply to the user message: \"{user_message}\". "
              "Keep it supportive, non-judgmental, and ask an open question to continue the conversation. "
              "Do not provide medical diagnoses.")
    return call_ollama(prompt, model="llama2")
