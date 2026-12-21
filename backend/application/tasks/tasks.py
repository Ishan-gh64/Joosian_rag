from backend.infra.tasks import app as task_app


async def defer_task(task_name: str, task_queue: str, **kwargs) -> int:
    job_id = await task_app.configure_task(
        name= task_name,
        queue=task_queue
    ).defer_async(**kwargs)

    return job_id