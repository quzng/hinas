from app.common.consumers import BaseConsumer

class ActionGuideConsumer(BaseConsumer):
    group_name = "action_guide"

    async def connect_message(self):
        pass