from fastapi import Request

from backend.config.settings import Settings


def get_settings(
        request: Request
) -> Settings:

    return request.app.state.settings