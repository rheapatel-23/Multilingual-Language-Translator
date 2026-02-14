import sqlite3
import os
from datetime import datetime

class TranslationHistory:
    def __init__(self, db_path="translations.db"):
        self.db_path = db_path
        self._init_db()

    def _init_db(self):
        with sqlite3.connect(self.db_path) as conn:
            conn.execute("""
                CREATE TABLE IF NOT EXISTS history (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    source_text TEXT NOT NULL,
                    translated_text TEXT NOT NULL,
                    source_lang TEXT NOT NULL,
                    target_lang TEXT NOT NULL,
                    timestamp DATETIME DEFAULT CURRENT_TIMESTAMP
                )
            """)
            conn.commit()

    def add_entry(self, source_text, translated_text, source_lang, target_lang):
        with sqlite3.connect(self.db_path) as conn:
            conn.execute("""
                INSERT INTO history (source_text, translated_text, source_lang, target_lang)
                VALUES (?, ?, ?, ?)
            """, (source_text, translated_text, source_lang, target_lang))
            conn.commit()

    def get_recent(self, limit=10):
        with sqlite3.connect(self.db_path) as conn:
            conn.row_factory = sqlite3.Row
            cursor = conn.execute("""
                SELECT source_text, translated_text, source_lang, target_lang, timestamp 
                FROM history 
                ORDER BY timestamp DESC 
                LIMIT ?
            """, (limit,))
            return [dict(row) for row in cursor.fetchall()]

history_db = TranslationHistory()
