import logging

from asgiref.sync import async_to_sync
from channels.layers import get_channel_layer
from django.db.models.signals import post_save
from django.dispatch import receiver

from app.action_guide.models import ActionGuide
from app.action_guide.v1.serializers import ActionGuideReadSerializer

logger = logging.getLogger()


@receiver(post_save, sender=ActionGuide)
def created_action_guide(sender, instance, created, **kwargs):
    if created:
        channel_layer = get_channel_layer()
        serializer = ActionGuideReadSerializer(instance)
        async_to_sync(channel_layer.group_send)(
            "action_guide",
            {
                "type": "send_json",
                **serializer.data
            },
        )