import os
from celery import Celery

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "drf_solid.settings")
app = Celery("drf_solid")
app.conf.broker_url = "amqp://guest:guest@localhost:5672//"
app.conf.result_backend = "redis://localhost:6379/1"
app.autodiscover_tasks()

