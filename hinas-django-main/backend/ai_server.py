from datetime import timedelta
import os
import random
import time

import django
from apscheduler.schedulers.blocking import BlockingScheduler
from django.utils import timezone

from app.clients import Client

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "config.settings.local")
django.setup()


client = Client()

import random
import time

# def create_mem(name):
#     client.create_main_engine_minutes(
#         {
#             "name": name,
#             "time": timezone.now().replace(second=0, microsecond=0).isoformat(),
#             "overall_state": random.choice([2, 5]),
#             "diesel_mode_running_sec": a,
#             "gas_mode_running_sec": b,
#             "not_running_sec": c,
#             "load": random.randint(1, 100),
#         }
#     )

if __name__ == "__main__":
    scheduler = BlockingScheduler()
    # scheduler.add_job(lambda: create_mes("ME1"), trigger="interval", seconds=1, id="mes_1")
    scheduler.start()
