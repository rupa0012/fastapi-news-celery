from celery import Celery

celery_app = Celery(
    "news_tasks",
    broker= "redis://localhost:6379/0",
    backend = "redis://localhost:6379/0"
)

celery_app.conf.beat_schedule ={
    "fetch-news-every-minute": {
        "task": "app.tasks.fetch_news_task",
        "schedule": 60.0,
    },
}

celery_app.conf.timezone = "UTC"

# tell celery where tasks exist
celery_app.autodiscover_tasks(["app"])