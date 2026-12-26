from fastapi import Request
from procrastinate import App


def get_task_app(request: Request) -> App:
    return request.app.state.task_app
