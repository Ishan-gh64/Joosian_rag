import asyncio

from backend.config import config_logger, get_settings
from backend.infra.db import create_pool
from backend.infra.tasks import app


async def main():
    config_logger()
    settings = get_settings()
    pool = create_pool(settings.database_url)
    try:
        async with app.open_async():
            await app.run_worker_async(
                queues=["ingest_documents"],
                additional_context={"pool": pool}
            )
    finally:
        pool.close()

if __name__ == "__main__":
    asyncio.run(main())