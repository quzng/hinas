from urllib import parse

from channels.generic.websocket import AsyncJsonWebsocketConsumer
from djangorestframework_camel_case.util import camelize


class BaseConsumer(AsyncJsonWebsocketConsumer):
    group_name = ""
    queryset = None
    serializer_class = None
    authentication = False

    def get_queryset(self):
        return self.queryset

    def get_serializer(self, *args, **kwargs):
        return self.serializer_class(*args, **kwargs)

    async def connect(self):
        if self.authentication and not self.scope["user"].is_authenticated:
            return await self.close()
        name = self.scope["url_route"]["kwargs"].get("name")
        query_string = self.scope["query_string"].decode("utf-8")
        query_string = parse.parse_qs((parse.urlsplit(query_string).path.encode("ascii")).decode("ascii"))
        time = query_string.get("time")
        group_name = self.group_name
        if name:
            group_name += f"_{name}"
        if not time:
            await self.channel_layer.group_add(
                group_name,
                self.channel_name,
            )

        await self.accept()
        await self.connect_message()

    async def connect_message(self):
        pass

    async def disconnect(self, close_code):
        query_string = self.scope["query_string"].decode("utf-8")
        query_string = parse.parse_qs((parse.urlsplit(query_string).path.encode("ascii")).decode("ascii"))
        time = query_string.get("time")
        if not time:
            await self.channel_layer.group_discard(
                self.group_name,
                self.channel_name,
            )

    async def send_json(self, content, close=False):
        message = content.copy()
        del message["type"]
        await super().send_json(message, close)
