from collections.abc import Iterator

from fastapi import Request
from psycopg import Connection


def get_connection(
        request: Request
) -> Iterator[Connection]:

    with request.app.state.pool.connection() as conn:
        yield conn