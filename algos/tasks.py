from .services.algorithms import FibonacciAlgorithm
from drf_solid_demo.celery import app

@app.task(bind=True, autoretry_for=(Exception,), retry_backoff=True, max_retries=3)
def fibonacci_task(self, n: int):
    return FibonacciAlgorithm().execute(n)
