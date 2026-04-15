import uuid
from app.db.database import AsyncSessionLocal
from app.db.models import Job

class JobManager:

    async def create_job(self):
        async with AsyncSessionLocal() as session:
            job = Job(
                id=str(uuid.uuid4()),
                status="pending",
                story=[],
                images=[]
            )
            session.add(job)
            await session.commit()
            return job.id

    async def update_job(self, job_id, status=None, story=None, images=None):
        async with AsyncSessionLocal() as session:
            job = await session.get(Job, job_id)

            if status:
                job.status = status
            if story is not None:
                job.story = story
            if images is not None:
                job.images = images

            await session.commit()

    async def get_job(self, job_id):
        async with AsyncSessionLocal() as session:
            return await session.get(Job, job_id)
