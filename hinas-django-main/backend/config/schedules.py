from celery.schedules import crontab

CELERY_BEAT_SCHEDULE = dict(
    task_delete_action_guide={
        "task": "app.action_guide.tasks.task_delete_action_guide", 
        "schedule": crontab(minute=0, hour=0),
    },
)
