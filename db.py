# db.py
import os
import mysql.connector
from mysql.connector import errorcode
from dotenv import load_dotenv

load_dotenv()

DB_CONFIG = {

    'host': 'localhost',

    'user': 'root',

    'password': 'Mysql@123',

    'database': 'mental_health',

    'autocommit': True
}



def get_conn():

    return mysql.connector.connect(**DB_CONFIG)




def init_db():

    conn = get_conn()

    cursor = conn.cursor()

    

    cursor.execute("""

    CREATE TABLE IF NOT EXISTS users (

        id INT AUTO_INCREMENT PRIMARY KEY,

        username VARCHAR(100) UNIQUE,

        email VARCHAR(150),

        password_hash VARCHAR(255),

        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP

    ) ENGINE=InnoDB;

    """)

    

    cursor.execute("""

    CREATE TABLE IF NOT EXISTS mood_logs (

        id INT AUTO_INCREMENT PRIMARY KEY,

        username VARCHAR(100),

        mood VARCHAR(50),

        log_time TIMESTAMP DEFAULT CURRENT_TIMESTAMP

    ) ENGINE=InnoDB;

    """)

    

    cursor.execute("""

    CREATE TABLE IF NOT EXISTS chat_history (

        id INT AUTO_INCREMENT PRIMARY KEY,

        username VARCHAR(100),

        user_message TEXT,

        bot_reply TEXT,

        text_emotion VARCHAR(50),

        face_emotion VARCHAR(50),

        final_emotion VARCHAR(50),

        risk_level VARCHAR(50),

        suggestion TEXT,

        chat_time TIMESTAMP DEFAULT CURRENT_TIMESTAMP

    ) ENGINE=InnoDB;

    """)

    cursor.close()

    conn.close()