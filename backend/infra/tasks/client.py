from procrastinate.jobs import Job

from .broker import app


async def defer_task(task_name: str, task_queue: str, **kwargs) -> int:
    return await app.configure_task(name=task_name, queue=task_queue).defer_async(**kwargs)


async def get_job(job_id: int) -> Job | None:
    jobs = await app.job_manager.list_jobs_async(id=job_id)
    return next(iter(jobs), None)
