from django.urls import path

from app.action_guide.v1.consumers import ActionGuideConsumer

websocket_urlpatterns = [
    path("ws/action_guide/", ActionGuideConsumer.as_asgi()),
]
