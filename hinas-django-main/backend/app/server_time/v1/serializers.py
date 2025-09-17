from rest_framework import serializers


class ServerTimeSerializer(serializers.Serializer):
    current = serializers.DateTimeField()
