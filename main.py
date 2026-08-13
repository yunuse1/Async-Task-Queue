import uuid
import asyncio

from fastapi import FastAPI, BackgroundTasks, status, HTTPException
from typing import Dict, Any
from pydantic import BaseModel

app = FastAPI()

jobs_db: Dict[str, Dict[str, Any]] = {}

class JobRequest(BaseModel):
    text: str

async def process_slow_ai_task(job_id: str, text: str):

    jobs_db[job_id]["status"] = "processing"
    
    try:
        await asyncio.sleep(5)
        
        result = {
            "category": "technical",
            "summary": f"Processed text: '{text[:25]}...'",
            "confidence": 0.98
        }
        
        jobs_db[job_id]["status"] = "completed"
        jobs_db[job_id]["result"] = result

    except Exception as e:
        jobs_db[job_id]["status"] = "failed"
        jobs_db[job_id]["error"] = str(e)


@app.get("/")
def read_root():
    return {
        "name": "Async Task Queue API",
        "version": "1.0",
        "endpoints": ["/analyze", "/jobs/{job_id}"]
    }


@app.get("/health")
def health_check():
    return {"status": "ok"}


@app.post("/analyze", status_code=status.HTTP_202_ACCEPTED)
async def create_analysis_job(request: JobRequest, background_tasks: BackgroundTasks):
    if not request.text.strip():
        raise HTTPException(status_code=400, detail="Text cannot be empty")
        
    job_id = str(uuid.uuid4())
    
    jobs_db[job_id] = {
        "job_id": job_id,
        "status": "pending",
        "result": None,
        "error": None
    }
    
    background_tasks.add_task(process_slow_ai_task, job_id, request.text)
    
    return {
        "job_id": job_id,
        "status": "pending",
        "status_url": f"/jobs/{job_id}",
        "message": "Job accepted and is processing in the background."
    }


@app.get("/jobs/{job_id}")
async def get_job_status(job_id: str):
    job = jobs_db.get(job_id)
    if not job:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, 
            detail={"error": f"Job {job_id} not found"}
        )
    return job

    


