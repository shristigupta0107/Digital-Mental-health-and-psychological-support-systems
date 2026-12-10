# backend/utils.py
# This module mirrors the TF.js sentiment on frontend.
# For demonstration we provide a very simple keyword-based emotion detector server-side.
# You may replace with a Python ML model later.

def detect_emotion_text(text):
    t = text.lower()
    if any(word in t for word in ["suicide","kill myself","end my life","want to die"]):
        return "self_harm"
    if any(word in t for word in ["stressed","overwhelmed","overwhelming","panic","panic attack"]):
        return "severe_stress"
    if any(word in t for word in ["sad","depressed","unhappy","down"]):
        return "sadness"
    if any(word in t for word in ["happy","good","great","fine","okay"]):
        return "positive"
    return "neutral"
