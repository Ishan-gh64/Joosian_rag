from collections.abc import Callable
from functools import partial

from fastapi import Request

from backend.domain.entities import Embedding
from backend.infra.model.embedding import embed_text


def get_model(request: Request):
    return request.app.state.model

def get_tokenizer(request: Request):
    return request.app.state.model.tokenizer

def get_embed_text(request: Request) -> Callable[[str], Embedding]:
    return partial(embed_text, request.app.state.model)
