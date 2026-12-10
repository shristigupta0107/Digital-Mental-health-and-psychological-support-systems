from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
import pickle

# Dataset
texts = [
    "I am very happy", "I feel great", "This is awesome",
    "I am sad", "I feel depressed", "I am crying",
    "I am stressed", "I have anxiety", "I am panicking"
]

labels = [
    "positive", "positive", "positive",
    "sad", "sad", "sad",
    "stressed", "stressed", "stressed"
]

# Vectorize
vectorizer = TfidfVectorizer()
X = vectorizer.fit_transform(texts)

# Train model
model = LogisticRegression()
model.fit(X, labels)

# Save files
pickle.dump(model, open("emotion_model.pkl", "wb"))
pickle.dump(vectorizer, open("vectorizer.pkl", "wb"))

print("Model trained successfully!")