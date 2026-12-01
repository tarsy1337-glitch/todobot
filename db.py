import sqlite3
import os
from dotenv import load_dotenv
load_dotenv()

db_name = os.environ.get("DB_NAME") or "default.db"

class Db:
    def __init__(self):
        self.conn = sqlite3.connect(db_name)
        self.conn.row_factory = sqlite3.Row 
        self.cursor = self.conn.cursor()

    def add(self, user_id, text):
        self.cursor.execute(
            "INSERT INTO todo (user_id, text, is_done) VALUES (?, ?, false)",
            (user_id, text,)
        )
        self.commit()
        self.close()

    def list_items(self, user_id):
        result = self.cursor.execute(
            "SELECT id, text, is_done FROM todo WHERE user_id = ?",
            (user_id,)
        ).fetchall()

        self.close()

        return result
        

    def set_done(self, item_id):
        self.cursor.execute(
            "UPDATE todo SET is_done = true WHERE id = ?",
            (item_id,)
        )
        self.commit()
        self.close()

    def close(self):
        self.conn.close()

    def commit(self):
        self.conn.commit()
