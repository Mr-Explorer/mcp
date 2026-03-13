import mysql.connector
import os
from dotenv import load_dotenv  

load_dotenv()

def conn():
    return mysql.connector.connect(
        host=os.getenv("DB_HOST"),
        user=os.getenv("DB_USER"),
        password=os.getenv("DB_PASSWORD"),
        database=os.getenv("DB_NAME")
    )

def read_users():
    c = conn()
    cur = c.cursor(dictionary=True)
    cur.execute("SELECT * FROM users")
    rows = cur.fetchall()
    cur.close()
    c.close()
    return rows

def insert_user(name, email, mobile):
    c = conn()
    cur = c.cursor()
    cur.execute("INSERT INTO users (name, email, mobile) VALUES (%s, %s, %s)", (name, email, mobile))
    c.commit()
    cur.close()
    c.close()
    return {"status":"success", "message": "Users inserted successfully"}

def update_user(id, name, email, mobile):
    c = conn()
    cur = c.cursor()
    cur.execute("UPDATE users SET name=%s, email=%s, mobile=%s WHERE id=%s", (name, email, mobile, id))
    c.commit()
    cur.close()
    c.close()
    return {"status":"success", "message": "Users updated successfully"}

def delete_user(id):
    c = conn()
    cur = c.cursor()
    cur.execute("DELETE FROM users WHERE id=%s", (id,))
    c.commit()
    cur.close()
    c.close()
    return {"status":"success", "message": "Users deleted successfully"}