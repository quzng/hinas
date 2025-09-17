import os

import requests


class Client:
    def __init__(self):
        host = os.getenv("WEB_BACKEND_HOST", "api.hinas.doobuc.com")
        port = os.getenv("WEB_BACKEND_PORT", None)
        self._url = f"http://{host}:{port}/v1" if port else f"https://{host}/v1"

    def _request(self, method, path, params=None, data=None):
        return requests.request(method=method, url=f"{self._url}{path}", params=params, json=data)

    def _response(self, response):
        print(response.json())
        return response.json()

    def create_action_guide(self, data):
        """
        Create action guide.
        
        :param data:
        alarm_code: string
        description: string
        machine: string
        from_time: datetime
        to_time: datetime
        tags_to_check: list
            condition: string
            type: string
            sensor_tag: string
            sensor_condition: string
            sensor_threshold: float
        guide: list
            condition: list
                item: string
                action: string
                description: string
        """
        
        return self._request(
            method="post",
            path="/action_guide/",
            data=data
        )
