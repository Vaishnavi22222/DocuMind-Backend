
import os
import psycopg2
from psycopg2.extras import RealDictCursor


def get_connection():
    database_url = os.getenv("DATABASE_URL")

    if not database_url:
        raise ValueError("DATABASE_URL environment variable is not set")

    return psycopg2.connect(
        database_url,
        cursor_factory=RealDictCursor
    )


def create_tables():
    connection = get_connection()

    try:
        cursor = connection.cursor()

        cursor.execute("""
            CREATE TABLE IF NOT EXISTS documents (
                id SERIAL PRIMARY KEY,
                filename TEXT NOT NULL,
                file_hash TEXT NOT NULL UNIQUE
            )
        """)

        cursor.execute("""
            CREATE TABLE IF NOT EXISTS document_chunks (
                id SERIAL PRIMARY KEY,
                document_id INTEGER NOT NULL REFERENCES documents(id),
                text TEXT NOT NULL,
                embedding TEXT NOT NULL,
                page INTEGER NOT NULL
            )
        """)

        connection.commit()
        cursor.close()

    finally:
        connection.close()


if __name__ == "__main__":
    create_tables()
    print("PostgreSQL database and tables created successfully!")
