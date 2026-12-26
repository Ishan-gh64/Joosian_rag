from collections import defaultdict
from collections.abc import Callable, Iterable
from uuid import UUID

from psycopg import Connection

from backend.domain.entities import Embedding
from backend.infra.db.postgres.search_vectors import dense_search, sparse_search

RRF_CONST = 60

def _rrf(ranks_dicts: Iterable[dict[UUID, int]]) -> dict[UUID, float]:

    scores: dict[UUID, float] = defaultdict(float)

    for ranks_dict in ranks_dicts:
        for chunk_id, rank in ranks_dict.items():
            scores[chunk_id] += 1/(RRF_CONST+rank)

    return dict(
        sorted(scores.items(), key=lambda item: item[1], reverse=True)
    )

def retreive_chunk_ids(
        conn: Connection,
        embed_text: Callable[[str], Embedding],
        query: str,
        top_k: int
    ) -> list[UUID]:
    embedded_text = embed_text(query)

    dense_results: dict[UUID, int] = dense_search(conn, embedded_text.dense_embedding, top_k)
    sparse_results: dict[UUID, int] = sparse_search(conn, embedded_text.sparse_embedding, top_k)

    rrf_results: dict[UUID, float] = _rrf((dense_results, sparse_results,))

    return list(rrf_results)[:top_k]    