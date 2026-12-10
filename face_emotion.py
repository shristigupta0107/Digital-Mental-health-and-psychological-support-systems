from deepface import DeepFace
import cv2

def detect_face_emotion():

    try:

        
        cap = cv2.VideoCapture(0)

        success, frame = cap.read()

        cap.release()

        if not success:
            return "neutral"

        # Analyze Emotion
        result = DeepFace.analyze(
            frame,
            actions=['emotion'],
            enforce_detection=False
        )

        emotion = result[0]['dominant_emotion']

        # Convert emotions
        if emotion in ["sad", "fear"]:
            return "sad"

        elif emotion in ["angry", "disgust"]:
            return "stress"

        elif emotion == "happy":
            return "happy"

        else:
            return "neutral"

    except Exception as e:

        print("Face Emotion Error:", e)

        return "neutral"