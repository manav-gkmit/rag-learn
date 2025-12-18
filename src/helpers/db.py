import psycopg2
import os
from src.helpers.config import settings


def get_db_connection():
    db = settings.PG_DB
    user = settings.PG_USER
    pass_ = settings.PG_PASSWORD
    conn = psycopg2.connect(dbname=db, user=user, password=pass_, host="localhost")
    return conn


def create_table_if_not_exists():
    conn = get_db_connection()
    with conn.cursor() as cur:
        cur.execute(
            """
            CREATE TABLE IF NOT EXISTS documents (
                id serial PRIMARY KEY,
                chunk text,
                chunk_id int,
                embedding vector(768)
            );
        """
        )
        conn.commit()
    conn.close()
