# ml_model.py

import pickle

model = pickle.load(open("emotion_model.pkl", "rb"))
vectorizer = pickle.load(open("vectorizer.pkl", "rb"))

def detect_emotion(text):
    text_vec = vectorizer.transform([text])
    return model.predict(text_vec)[0]

def calculate_risk(text, emotion):
    text = text.lower()

    if any(word in text for word in ["suicide", "kill myself", "want to die"]):
        return "high"

    if emotion in ["sad", "stressed"]:
        return "medium"

    return "low"