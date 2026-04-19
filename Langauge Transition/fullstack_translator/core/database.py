import sqlite3
import os

DB_PATH = 'translations.db'

def init_db():
    """Initializes the database and creates the translations table if it doesn't exist."""
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS translations (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            source_language TEXT NOT NULL,
            target_language TEXT NOT NULL,
            source_text TEXT NOT NULL,
            translated_text TEXT NOT NULL,
            timestamp DATETIME DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    conn.commit()
    conn.close()

def save_translation(src_lang, tgt_lang, src_text, tgt_text):
    """Saves a single translation record to the database."""
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute('''
        INSERT INTO translations (source_language, target_language, source_text, translated_text)
        VALUES (?, ?, ?, ?)
    ''', (src_lang, tgt_lang, src_text, tgt_text))
    conn.commit()
    conn.close()

def get_recent_translations(limit=10):
    """Retrieves the most recent translations from the database."""
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute('''
        SELECT source_language, target_language, source_text, translated_text, timestamp 
        FROM translations 
        ORDER BY timestamp DESC 
        LIMIT ?
    ''', (limit,))
    rows = cursor.fetchall()
    conn.close()
    
    # Format into a dictionary list for the JSON response
    history = []
    for row in rows:
        history.append({
            'source_language': row[0],
            'target_language': row[1],
            'source_text': row[2],
            'translated_text': row[3],
            'timestamp': row[4]
        })
    return history
