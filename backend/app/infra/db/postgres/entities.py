from typing import NamedTuple

class RankedVecSearchResults(NamedTuple):
    rank: int
    chunk_id: str