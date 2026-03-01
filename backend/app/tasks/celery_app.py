from celery import Celery
from app.core.config import settings

celery_app = Celery(
    "edunyx_tasks",
    broker="redis://localhost:6379/0",
    backend="redis://localhost:6379/0",
    include=["app.tasks.tasks"]
)

# Using default queue for MVP simplicity
celery_app.conf.task_default_queue = "celery"
