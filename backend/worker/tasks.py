import procrastinate
from pathlib import Path

from backend.infra.tasks.broker import app
from backend.application.ingest import ingest_document

RETRIES_COUNT = 3

@app.task(
        name="process_document",
        queue="ingest_documents",
        retry=RETRIES_COUNT,
        pass_context=True
    )
def process_document(context: procrastinate.JobContext, file_path: str):
    pool = context.additional_context["pool"]
    with pool.connection() as conn:
        ingest_document(conn, Path(file_path))