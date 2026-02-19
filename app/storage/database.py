import sqlite3
import os


class DatabaseService:
    """
    Responsible for storing processed book data into SQLite database.
    """

    def __init__(self, db_path="data/books.db"):
        self.db_path = db_path
        self._ensure_data_folder()
        self._create_table()

    def _ensure_data_folder(self):
        """
        Ensure the data folder exists.
        """
        os.makedirs("data", exist_ok=True)

    def _create_table(self):
        """
        Create books table if it does not exist.
        """
        with sqlite3.connect(self.db_path) as conn:
            cursor = conn.cursor()
            cursor.execute("""
                CREATE TABLE IF NOT EXISTS books (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    encrypted_title TEXT NOT NULL,
                    price_gbp REAL,
                    price_eur REAL,
                    rating INTEGER,
                    availability TEXT
                )
            """)
            conn.commit()

    def insert_books(self, books):
        """
        Insert list of processed books into database.
        """
        with sqlite3.connect(self.db_path) as conn:
            cursor = conn.cursor()

            for book in books:
                cursor.execute("""
                    INSERT INTO books (
                        encrypted_title,
                        price_gbp,
                        price_eur,
                        rating,
                        availability
                    ) VALUES (?, ?, ?, ?, ?)
                """, (
                    book.get("encrypted_title"),
                    book.get("price_gbp"),
                    book.get("price_eur"),
                    book.get("rating"),
                    book.get("availability")
                ))

            conn.commit()
