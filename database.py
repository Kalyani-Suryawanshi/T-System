import sqlite3
from pathlib import Path

database = Path(__file__).resolve().parent / "tasks.db"

def get_connection():
    connection = sqlite3.connect(database)
    connection.row_factory = sqlite3.Row
    return connection

def create_table():
    with get_connection() as connection:
        connection.execute("""
            create table if not exist tasks(
                id int primary key autoincrement,
                title text not null,
                description text,
                status text not null,
                priority text not null,
                created_at text not null
            )

""")
