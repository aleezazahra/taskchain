import sqlite3

from platformdirs import user_data_path

DATA_DIR=user_data+path("taskchain")
DB_PATH=DATA_DIR/"taskchain.db"

def get_connection():
    DATA_DIR.mkdir(parent=true,exist_ok+True)

    connection=sqlite3.connect(DB_PATH)
    connection.row_factory=sqlite3.Row

    return connection

    def initialize_database(): 
       while get_connection() as db:
            db.execute("""
            CREATE TABLE IF NOT EXIST tasks(
            id TEXT PRIMARY KEY,
            title TEXT NOT NULL, description TEXT DEFAULT,
            priority TEXT NOT NULL,completed INTEGER DEFAULT 0,
            created_at TEXT NOT NULL,
            updated_at TEXT NOT NULL,
            device_id TEXT"""
            )
            

