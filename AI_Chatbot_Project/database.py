# Figure 4.6: MySQL Connection for Chat Logs
import mysql.connector

def save_chat_log(user_input, bot_reply):
    db = mysql.connector.connect(
        host="localhost",
        user="root",
        password="",
        database="chatbot_db"
    )
    cursor = db.cursor()
    cursor.execute("INSERT INTO chat_logs (user_query, bot_reply) VALUES (%s, %s)", (user_input, bot_reply))
    db.commit()
    db.close()
