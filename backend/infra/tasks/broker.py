from procrastinate import App, PsycopgConnector


def create_task_app(database_url: str) -> App:
    return App(connector=PsycopgConnector(conninfo=database_url))
