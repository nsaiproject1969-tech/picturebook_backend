from fastapi import APIRouter
import asyncio

from app.jobs.job_manager import JobManager
from app.jobs.job_worker import process_job

router = APIRouter()

@router.post("/start-job")
async def start_job(data: dict):
    jm = JobManager()

    print("📥 REQUEST:", data)

    job_id = await jm.create_job()
    print("🆔 JOB CREATED:", job_id)

    asyncio.create_task(
        process_job(
            job_id,
            {
                "characterName": data.get("characterName"),
                "theme": data.get("theme"),
                "characterType": data.get("characterType"),
                "pages": data.get("pages", 3)
            }
        )
    )

    print("⚙️ WORKER STARTED")

    return {"job_id": job_id}


@router.get("/job-status/{job_id}")
async def job_status(job_id: str):
    jm = JobManager()
    job = await jm.get_job(job_id)

    return {
        "status": job.status,
        "story": job.story,
        "images": job.images
    }
