import asyncio

import backend.worker.task_definitions  # noqa: F401
from backend.config import config_logger, get_settings
from backend.infra.db import create_pool
from backend.infra.model import embed_text_batch, get_model
from backend.infra.tasks import TASK_QUEUE, app

# do not remove, supplies the task definations


async def main():
    config_logger()
    settings = get_settings()
    pool = create_pool(settings.database_url)
    tokenizer = get_model().tokenizer
    try:
        async with app.open_async():
            await app.run_worker_async(
                queues=[TASK_QUEUE],
                additional_context={
                    "pool": pool,
                    "tokenizer": tokenizer,
                    "embed_text_batch": embed_text_batch
                    }
            )
    finally:
        pool.close()

if __name__ == "__main__":
    asyncio.run(main())