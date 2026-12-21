from pathlib import Path

from procrastinate import JobContext

from backend.application.ingest import ingest_document
from backend.infra.tasks import app, TASK_NAME, TASK_QUEUE

RETRIES_COUNT = 3

@app.task(
        name=TASK_NAME,
        queue=TASK_QUEUE,
        retry=RETRIES_COUNT,
        pass_context=True
    )
def process_document(context: JobContext, file_path: str):
    pool = context.additional_context["pool"]
    with pool.connection() as conn:
        ingest_document(conn, Path(file_path))