from db import init_db

from flask import Flask
app = Flask(__name__)
db = init_db()

@app.route("/")
def home():
    return "Hello from Flask!"

@app.route("/checkdb")
def checkdb():
    try:
        cursor = db.cursor()
        cursor.execute("SELECT 1")
        return "Database Connected Successfully!"
    except Exception as e:
        return str(e)

if __name__ == "__main__":
    print("Starting Flask...")
    app.run(debug=True)

app.py
