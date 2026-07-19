import sqlite3
from datetime import datetime
import os

DB_NAME = 'conversations.db'


def create_database():
    
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS conversations (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        prompt TEXT,
        response TEXT,
        title TEXT,
        created_at TEXT,
        favorite INTEGER DEFAULT 0
        )
    """)
    conn.commit()
    conn.close()

def save_conversation(prompt, title, response, created_at, favorite=0):
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
     
    cursor.execute("""
        INSERT INTO conversations (prompt, title, response, created_at)
        VALUES (?, ?, ?, ?) 
        """, ( 
            prompt,
            title,
            response,
            created_at,
            
              
    ))
    conn.commit()
    conn.close()

def get_all_conversations():
    try:
        conn = sqlite3.connect(DB_NAME)
        cursor = conn.cursor()
        cursor.execute("""
            SELECT id, prompt, title, response, created_at, favorite
            FROM conversations
            ORDER BY id
        """)
        conversations = cursor.fetchall()
        conn.close()
        return conversations
    except sqlite3.Error as error:
        print(f"Database error: {error}")
        return []

def search_conversations(keyword):
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute("""
        SELECT id, prompt, title, response, created_at, favorite
        FROM conversations
        WHERE prompt LIKE ?
        ORDER BY id
     """, (f"%{keyword}%",))
    result = cursor.fetchall()
    conn.close()
    return result

def get_statistics():
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    today = datetime.now().strftime("%Y-%m-%d")

    cursor.execute("SELECT COUNT(*) FROM conversations")
    total = cursor.fetchone()[0]   

    cursor.execute("""SELECT COUNT(*) FROM conversations WHERE created_at LIKE ? """,
                  (f"{today}%",))
    today_count = cursor.fetchone()[0]

    cursor.execute("SELECT COUNT(DISTINCT DATE(created_at)) FROM conversations ")
    days = cursor.fetchone()[0]
    average_count = total / days if days > 0 else 0

    cursor.execute("SELECT AVG(LENGTH(response)) FROM conversations")
    average_length = cursor.fetchone()[0]

    conn.close()
    return total, today_count, average_count, average_length


def export_conversation(conversation_id):
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute("""
        SELECT id, prompt, title, response, created_at, favorite
        FROM conversations
        WHERE id = ?
        """, (conversation_id,)
    )
    conversation = cursor.fetchone()

    if conversation is None:
        conn.close() 
        return None
    
    id, prompt, title, response, created_at, favorite = conversation
    conn.close()

    os.makedirs("exports", exist_ok=True)
    filename = f"exports/{conversation_id}.txt"
    with open(filename, "w", encoding="utf-8") as file:
        file.write(f"Conversation #{id}\n\n")
        file.write(f"Title: {title}\n\n")
        file.write(f"Question: {prompt}\n\n")
        file.write(f"Answer: {response}\n\n")
        file.write(f"Created At: {created_at}\n")
    return filename

def delete_conversation(conversation_id):
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute("""
        DELETE FROM conversations
        WHERE id = ?
        """, (conversation_id,))
    conn.commit()
    delete = cursor.rowcount
    conn.close()
    return delete

def make_favorite(conversation_id):
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute("""
        UPDATE conversations
        SET favorite = 1
        WHERE id = ?
        """, (conversation_id,)
    )
    conn.commit()

    updated = cursor.rowcount
    conn.close()
    return updated

