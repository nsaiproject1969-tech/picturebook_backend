from dotenv import load_dotenv
import os

# ✅ LOAD ENV FIRST
load_dotenv()

print("OPENAI:", os.getenv("OPENAI_API_KEY"))
print("LEONARDO:", os.getenv("LEONARDO_API_KEY"))

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from app.routes.job_routes import router as job_router
from app.db.init_db import init
from app.orchestrator.job_orchestrator import JobOrchestrator

app = FastAPI(
    title="Picture Book Generator API",
    version="1.0.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(job_router)

@app.get("/")
async def root():
    return {"message": "API running"}

@app.get("/health")
async def health():
    return {"status": "ok"}

@app.on_event("startup")
async def startup():
    await init()

class StoryRequest(BaseModel):
    characterName: str
    characterType: str
    theme: str
    pages: int


# ✅ STEP 1: GENERATE STORY ONLY
@app.post("/generate-story")
async def generate_story(req: StoryRequest):
    orchestrator = JobOrchestrator()

    result = await orchestrator.generate_story(req.dict())

    return result


# ✅ STEP 2: GENERATE IMAGES (AFTER CONFIRM)
@app.post("/generate-images")
async def generate_images(req: dict):
    orchestrator = JobOrchestrator()

    story = req["story"]
    data = req["data"]

    result = await orchestrator.generate_images(data, story)

    return result
