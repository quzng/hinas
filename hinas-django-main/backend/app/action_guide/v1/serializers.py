from rest_framework import serializers

from app.action_guide.models import ActionGuide, ActionGuideComment, SensorTypeChoices
from app.common.serializers import ReadModelSerializer
from django.conf import settings
import redis
import json
from django.utils import timezone

class ActionGuideSerializer(serializers.ModelSerializer):
    class Meta:
        model = ActionGuide
        fields = "__all__"

    def create(self, validated_data):
        instance = super().create(validated_data)
        return instance

class ActionGuideReadSerializer(ReadModelSerializer):
    class Meta:
        model = ActionGuide
        fields = "__all__"
        
class ActionGuideCommentSerializer(serializers.ModelSerializer):
    class Meta:
        model = ActionGuideComment
        fields = "__all__"

class ActionGuideCommentReadSerializer(ReadModelSerializer):
    class Meta:
        model = ActionGuideComment
        fields = "__all__"

