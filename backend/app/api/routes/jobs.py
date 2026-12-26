from typing import Annotated

from fastapi import APIRouter, Depends, HTTPException
from procrastinate import App

from backend.app.dependencies.tasks import get_task_app
from backend.infra.tasks.client import get_job

router = APIRouter(prefix="/jobs", tags=["Jobs"])

@router.get("/{job_id}")
async def job_status(
    job_id: int,
    task_app: Annotated[App, Depends(get_task_app)]
):
    job = await get_job(task_app, job_id)

    if job is None:
        raise HTTPException(status_code=404, detail="Job not found")

    return {
        "job_id": job.id,
        "status": job.status,          # todo | doing | succeeded | failed | cancelled | aborted
        "attempts": job.attempts,
        "task": job.task_name,
        "queue": job.queue,
        "args": job.task_kwargs,
    }
