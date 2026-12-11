import time

from celery_app import celery_app


@celery_app.task
def generate_report(user_id: int):

    time.sleep(10)

    return {
        "user_id": user_id,
        "report": "Report generated successfully"
    }