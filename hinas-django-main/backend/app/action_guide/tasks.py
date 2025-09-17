from celery import shared_task
from django.utils import timezone

from app.action_guide.models import ActionGuide


@shared_task
def task_delete_action_guide():
    ActionGuide.objects.filter(created_at__lt=timezone.now() - timezone.timedelta(years=1)).delete()
