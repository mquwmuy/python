
from fastapi import APIRouter
from celery.result import AsyncResult

from celery_app import celery_app

router = APIRouter(
    prefix="/tasks",
    tags=["background tasks"]
)


@router.get("/{task_id}")
def get_task_status(task_id: str):
    task = AsyncResult(task_id, app=celery_app)

    response = {
        "task_id": task_id,
        "status": task.status,
    }

    if task.ready():
        response["result"] = task.result

    return response
