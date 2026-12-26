import asyncio
from functools import partial

from backend.config.logger import config_logger
from backend.config.settings import get_settings
from backend.infra.db.postgres.connection import create_pool
from backend.infra.model.embedding import embed_text_batch, get_model
from backend.infra.tasks.broker import create_task_app
from backend.infra.tasks.constants import TASK_QUEUE
from backend.worker.task_definitions import register_tasks


async def main():
    config_logger()
    settings = get_settings()
    pool = create_pool(settings.database_url)
    model = get_model()
    app = create_task_app(settings.database_url)
    register_tasks(app)
    try:
        async with app.open_async():
            await app.run_worker_async(
                queues=[TASK_QUEUE],
                additional_context={
                    "pool": pool,
                    "tokenizer": model.tokenizer,
                    "embed_text_batch": partial(embed_text_batch, model)
                    }
            )
    finally:
        pool.close()

if __name__ == "__main__":
    asyncio.run(main())