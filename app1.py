# app.py
import os

from ml_model import detect_emotion, calculate_risk
from face_emotion import detect_face_emotion

from flask import Flask, request, jsonify, Response
from flask_cors import CORS
from dotenv import load_dotenv
from werkzeug.security import generate_password_hash, check_password_hash

from db import get_conn, init_db
from ai_chat import generate_bot_reply
from face_detect import generate_frames

load_dotenv()

app = Flask(__name__)
CORS(app)



init_db()



def save_chat_to_db(username, user_message, bot_reply, emotion):

    conn = get_conn()
    cursor = conn.cursor()

    sql = """
    INSERT INTO chat_history 
    (username, user_message, bot_reply, emotion)
    VALUES (%s,%s,%s,%s)
    """

    cursor.execute(sql, (
        username,
        user_message,
        bot_reply,
        emotion
    ))

    cursor.close()
    conn.close()


def save_mood_to_db(username, mood):

    conn = get_conn()
    cursor = conn.cursor()

    sql = """
    INSERT INTO mood_logs (username, mood)
    VALUES (%s,%s)
    """

    cursor.execute(sql, (username, mood))

    cursor.close()
    conn.close()


def get_chat_history(username, limit=100):

    conn = get_conn()
    cursor = conn.cursor(dictionary=True)

    sql = """
    SELECT user_message, bot_reply, emotion, chat_time
    FROM chat_history
    WHERE username=%s
    ORDER BY chat_time DESC
    LIMIT %s
    """

    cursor.execute(sql, (username, limit))

    rows = cursor.fetchall()

    cursor.close()
    conn.close()

    return rows




def combine_emotions(text_emotion, face_emotion):

    if text_emotion == "sad" and face_emotion == "sad":
        return "sad"

    elif text_emotion == "stress" or face_emotion == "stress":
        return "stress"

    elif text_emotion == "happy" and face_emotion == "happy":
        return "happy"

    return text_emotion




@app.route("/register", methods=["POST"])
def register():

    data = request.json or {}

    username = data.get("username")
    email = data.get("email")
    password = data.get("password")

    if not username or not password:
        return jsonify({
            "error": "username and password required"
        }), 400

    password_hash = generate_password_hash(password)

    conn = get_conn()
    cursor = conn.cursor()

    try:

        sql = """
        INSERT INTO users
        (username, email, password_hash)
        VALUES (%s,%s,%s)
        """

        cursor.execute(sql, (
            username,
            email,
            password_hash
        ))

    except Exception:

        conn.rollback()

        cursor.close()
        conn.close()

        return jsonify({
            "error": "username may already exist"
        }), 400

    cursor.close()
    conn.close()

    return jsonify({"status": "ok"})


@app.route("/login", methods=["POST"])
def login():

    data = request.json or {}

    username = data.get("username")
    password = data.get("password")

    conn = get_conn()
    cursor = conn.cursor(dictionary=True)

    sql = "SELECT * FROM users WHERE username=%s"

    cursor.execute(sql, (username,))

    user = cursor.fetchone()

    cursor.close()
    conn.close()

    if not user or not check_password_hash(
        user["password_hash"],
        password
    ):

        return jsonify({
            "error": "Invalid credentials"
        }), 401

    return jsonify({"status": "ok"})




@app.route("/save-mood", methods=["POST"])
def save_mood():

    data = request.json or {}

    username = data.get("username", "guest")
    mood = data.get("mood")

    if not mood:

        return jsonify({
            "error": "mood required"
        }), 400

    save_mood_to_db(username, mood)

    return jsonify({"status": "ok"})


# ---------------- RESOURCES ---------------- #

@app.route("/resources", methods=["GET"])
def resources():

    base = [

        {
            "title": "Breathing Exercise",
            "content": "Try box breathing technique."
        },

        {
            "title": "Meditation",
            "content": "Practice 5-minute mindfulness meditation."
        },

        {
            "title": "Stay Active",
            "content": "Take a short walk daily."
        }

    ]

    return jsonify({"resources": base})




@app.route("/chat", methods=["POST"])
def chat():

    data = request.json or {}

    username = data.get("username", "guest")
    message = data.get("message", "")

    # TEXT EMOTION
    text_emotion = detect_emotion(message)

    # FACE EMOTION
    face_emotion = detect_face_emotion()

    # FINAL EMOTION
    final_emotion = combine_emotions(
        text_emotion,
        face_emotion
    )

    # RISK
    risk = calculate_risk(
        message,
        final_emotion
    )

    # SUGGESTIONS
    if final_emotion == "sad":

        suggestion = (
            "Try meditation and talk to someone you trust."
        )

    elif final_emotion == "stress":

        suggestion = (
            "Practice breathing exercises and take proper rest."
        )

    elif final_emotion == "happy":

        suggestion = (
            "Keep maintaining a healthy routine."
        )

    else:

        suggestion = (
            "Take care of your mental well-being."
        )

    # HIGH RISK
    if risk == "high":

        bot_reply = (
            "I'm really sorry you're feeling this way. "
            "Please talk to someone you trust or seek professional help."
        )

        save_chat_to_db(
            username,
            message,
            bot_reply,
            "high_risk"
        )

        return jsonify({

            "reply": bot_reply,

            "text_emotion": text_emotion,

            "face_emotion": face_emotion,

            "final_emotion": final_emotion,

            "risk": "high",

            "suggestion": suggestion
        })

    # AI CHATBOT
    bot_reply = generate_bot_reply(
        message,
        detected_emotion=final_emotion
    )

    try:

        save_chat_to_db(
            username,
            message,
            bot_reply,
            final_emotion
        )

    except Exception as e:

        print("DB Error:", e)

    return jsonify({

        "reply": bot_reply,

        "text_emotion": text_emotion,

        "face_emotion": face_emotion,

        "final_emotion": final_emotion,

        "risk": risk,

        "suggestion": suggestion
    })




@app.route("/history", methods=["GET"])
def history():

    username = request.args.get(
        "username",
        "guest"
    )

    rows = get_chat_history(username)

    return jsonify({
        "history": list(reversed(rows))
    })




@app.route('/video_feed')
def video_feed():

    return Response(
        generate_frames(),
        mimetype='multipart/x-mixed-replace; boundary=frame'
    )




if __name__ == "__main__":

    app.run(debug=True)