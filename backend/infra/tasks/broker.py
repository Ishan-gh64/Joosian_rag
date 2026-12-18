from procrastinate import App, PsycopgConnector

from backend.config.settings import get_settings

settings = get_settings()
app = App(
    connector=PsycopgConnector(
        conninfo=settings.database_url
    ),
    import_paths=["backend.worker.tasks"]
)

