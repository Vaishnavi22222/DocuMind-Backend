
import json
from database import get_connection


def save_document_with_chunks(filename, file_hash, chunks):
    connection = get_connection()

    try:
        cursor = connection.cursor()

        cursor.execute(
            """
            INSERT INTO documents (filename, file_hash)
            VALUES (%s, %s)
            RETURNING id
            """,
            (filename, file_hash)
        )

        document_id = cursor.fetchone()["id"]

        for chunk in chunks:
            cursor.execute(
                """
                INSERT INTO document_chunks
                (document_id, text, embedding, page)
                VALUES (%s, %s, %s, %s)
                """,
                (
                    document_id,
                    chunk["text"],
                    json.dumps(chunk["embedding"]),
                    chunk["page"]
                )
            )

        connection.commit()
        return document_id

    except Exception:
        connection.rollback()
        raise

    finally:
        connection.close()


def get_document_by_hash(file_hash):
    connection = get_connection()

    try:
        cursor = connection.cursor()

        cursor.execute(
            "SELECT id FROM documents WHERE file_hash = %s",
            (file_hash,)
        )

        return cursor.fetchone()

    finally:
        connection.close()


def add_chunk(document_id, text, embedding, page):
    connection = get_connection()

    try:
        cursor = connection.cursor()

        cursor.execute(
            """
            INSERT INTO document_chunks
            (document_id, text, embedding, page)
            VALUES (%s, %s, %s, %s)
            """,
            (
                document_id,
                text,
                json.dumps(embedding),
                page
            )
        )

        connection.commit()

    except Exception:
        connection.rollback()
        raise

    finally:
        connection.close()


def get_all_documents():
    connection = get_connection()

    try:
        cursor = connection.cursor()

        cursor.execute("""
            SELECT document_chunks.text,
                   document_chunks.embedding,
                   document_chunks.page,
                   documents.filename
            FROM document_chunks
            JOIN documents
            ON document_chunks.document_id = documents.id
        """)

        rows = cursor.fetchall()

        documents = []

        for row in rows:
            documents.append({
                "text": row["text"],
                "embedding": json.loads(row["embedding"]),
                "page": row["page"],
                "filename": row["filename"]
            })

        return documents

    finally:
        connection.close()
