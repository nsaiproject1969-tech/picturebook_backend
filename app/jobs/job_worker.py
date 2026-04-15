from app.jobs.job_manager import JobManager
from app.orchestrator.job_orchestrator import JobOrchestrator

async def process_job(job_id, data):
    jm = JobManager()
    orchestrator = JobOrchestrator()

    try:
        print("🚀 WORKER RUNNING")

        story, images = await orchestrator.run(data)

        print("✅ STORY:", story)

        await jm.update_job(
            job_id,
            status="completed",
            story=story,
            images=images
        )

        print("✅ JOB COMPLETED")

    except Exception as e:
        print("❌ ERROR:", str(e))

        await jm.update_job(
            job_id,
            status="failed",
            story=[],
            images=[]
        )
