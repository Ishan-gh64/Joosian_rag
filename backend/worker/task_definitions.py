from pathlib import Path
from uuid import UUID

from procrastinate import JobContext

from backend.application.ingest import ingest_document
from backend.infra.tasks import TASK_NAME, TASK_QUEUE, app

RETRIES_COUNT = 3

@app.task(
        name=TASK_NAME,
        queue=TASK_QUEUE,
        retry=RETRIES_COUNT,
        pass_context=True
    )
def process_document(context: JobContext, document_id: str, file_path: str):
    pool = context.additional_context["pool"]
    tokenizer = context.additional_context["tokenizer"]
    embed_text_batch = context.additional_context["embed_text_batch"]
    with pool.connection() as conn:
        ingest_document(conn, tokenizer, embed_text_batch, UUID(document_id), Path(file_path))