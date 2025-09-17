from django.db import models
from django.utils import timezone
from django.contrib.postgres.indexes import GinIndex
from django.contrib.postgres.fields import ArrayField

class SensorTypeChoices(models.TextChoices):
    SENSOR = "sensor", "sensor"
    ALARM = "alarm", "alarm"

class ActionGuide(models.Model):
    alarm_code = models.CharField(verbose_name="알람코드", max_length=255, db_index=True)
    description = models.TextField(verbose_name="설명", db_index=True)
    machine = models.CharField(verbose_name="기계", max_length=255)
    from_time = models.DateTimeField(verbose_name="시작 시간")
    to_time = models.DateTimeField(verbose_name="종료 시간")
    tags_to_check = models.JSONField(verbose_name="확인해야 하는 태그")
    guide = models.JSONField(verbose_name="가이드")
    is_resolved = models.BooleanField(verbose_name="해결 여부", default=False)
    created_at = models.DateTimeField(verbose_name="날짜", default=timezone.now)
    conditions = ArrayField(
        models.CharField(max_length=255),
        blank=True,
        null=True,
        verbose_name="조건 목록",
        db_index=True,
    )

    class Meta:
        db_table = "action_guide"
        verbose_name = "ActionGuide"
        verbose_name_plural = verbose_name
        ordering = ["-created_at"]


class ActionGuideComment(models.Model):
    action_guide = models.ForeignKey(ActionGuide, on_delete=models.CASCADE, related_name="comments")
    comment = models.TextField(verbose_name="댓글")
    created_at = models.DateTimeField(verbose_name="날짜", db_index=True, default=timezone.now)

    class Meta:
        db_table = "action_guide_comment"
        verbose_name = "ActionGuideComment"
        verbose_name_plural = verbose_name
        ordering = ["-created_at"]
