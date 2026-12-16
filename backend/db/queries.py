from backend.config import EMBED_DIM
from backend.db.connection import get_conn


def to_vector_literal(vec):
    return "[" + ",".join(str(x) for x in vec) + "]"


def init_db():
    with get_conn() as conn:
        conn.execute("CREATE EXTENSION IF NOT EXISTS vector")
        conn.execute(
            f"""
            CREATE TABLE IF NOT EXISTS chunks (
                id SERIAL PRIMARY KEY,
                article_slug TEXT NOT NULL,
                title TEXT NOT NULL,
                category TEXT NOT NULL,
                chunk_index INT NOT NULL,
                content TEXT NOT NULL,
                embedding vector({EMBED_DIM}) NOT NULL
            )
            """
        )


def replace_all_chunks(rows):
    """rows: (slug, title, category, chunk_index, content, vector)"""
    prepared = [
        (slug, title, category, idx, content, to_vector_literal(vec))
        for slug, title, category, idx, content, vec in rows
    ]
    with get_conn() as conn:
        conn.execute("TRUNCATE chunks RESTART IDENTITY")
        with conn.cursor() as cur:
            cur.executemany(
                """
                INSERT INTO chunks
                    (article_slug, title, category, chunk_index, content, embedding)
                VALUES (%s, %s, %s, %s, %s, %s::vector)
                """,
                prepared,
            )
    return len(prepared)


def search_chunks(query_vec, top_k=3):
    vec = to_vector_literal(query_vec)
    with get_conn() as conn:
        return conn.execute(
            """
            SELECT article_slug, title, category, content,
                   1 - (embedding <=> %s::vector) AS score
            FROM chunks
            ORDER BY embedding <=> %s::vector
            LIMIT %s
            """,
            (vec, vec, top_k),
        ).fetchall()