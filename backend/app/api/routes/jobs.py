from fastapi import APIRouter, HTTPException

from backend.infra.tasks import app as task_app

router = APIRouter(prefix="/jobs", tags=["Jobs"])

router.get("/{job_id}")
async def job_status(job_id: int):
    jobs = await task_app.job_manager.list_jobs_async(id=job_id)

    
    if not jobs:
        raise HTTPException(status_code=404, detail="Job not found")

    job = next(iter(jobs), None)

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