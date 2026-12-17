import psycopg
from psycopg_pool import ConnectionPool
from pgvector.psycopg import register_vector

def _configure_connection(conn: psycopg.Connection) -> None:
    register_vector(conn)

def create_pool(database_url: str) -> ConnectionPool:
    return ConnectionPool(
        conninfo=database_url,
        min_size=1,
        max_size=10,
        configure=_configure_connection,
        open=True
    )