from fastapi import FastAPI
from tasks import generate_report
from celery_app import celery_app

app = FastAPI()


@app.post("/reports", status_code=202)
def create_report(user_id: int):

    job = generate_report.delay(user_id)

    return {
        "job_id": job.id,
        "message": "Report generation queued"
    }


@app.get("/jobs/{job_id}")
def get_job_status(job_id: str):

    job = celery_app.AsyncResult(job_id)

    return {
        "job_id": job_id,
        "status": job.state,
        "result": job.result if job.successful() else None
    }