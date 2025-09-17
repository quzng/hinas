from channels.routing import ProtocolTypeRouter, URLRouter
from django.core.asgi import get_asgi_application

import app.action_guide.v1.routings
from config.ws_middleware import TokenAuthMiddlewareStack

application = ProtocolTypeRouter(
    {
        "http": get_asgi_application(),
        "websocket": TokenAuthMiddlewareStack(
            URLRouter(
                [
                    *app.action_guide.v1.routings.websocket_urlpatterns,
                ]
            ),
        ),
    }
)
