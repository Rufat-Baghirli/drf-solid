import os
from django.core.cache import cache
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from .serializers import FibonacciIn, PalindromeIn
from .services.algorithms import FibonacciAlgorithm, PalindromeAlgorithm, SortAlgorithm
from .tasks import fibonacci_task
from celery.result import AsyncResult

CACHE_TTL = 60 * 60

@api_view(["GET"])
def fibonacci_view(request):
    """GET /api/v1/algos/fibonacci?n=35&mode=sync|async
    - sync: compute immediately (<=35 recommended)
    - async: delegate to Celery (RabbitMQ/Redis broker) and return task id
    Cached by n for quick repeats.
    """
    serializer = FibonacciIn(data=request.query_params)
    serializer.is_valid(raise_exception=True)
    n = serializer.validated_data["n"]
    mode = request.query_params.get("mode", "sync")
    key = f"fib:{n}"

    if mode == "sync":
        cached = cache.get(key)
        if cached is not None:
            return Response({"n": n, "value": cached, "cached": True})

        value = FibonacciAlgorithm().execute(n)
        cache.set(key, value, CACHE_TTL)
        return Response({"n": n, "value": value, "cached": False})

    # async
    task = fibonacci_task.delay(n)
    return Response({"task_id": task.id, "status": "queued"}, status=status.HTTP_202_ACCEPTED)

@api_view(["GET"])
def fibonacci_async_status(request, task_id: str):
    res = AsyncResult(task_id)
    if res.state == "PENDING":
        return Response({"state": res.state})
    if res.state == "SUCCESS":
        return Response({"state": res.state, "result": res.result})
    return Response({"state": res.state, "info": str(res.info)})

@api_view(["POST"])
def palindrome_view(request):
    serializer = PalindromeIn(data=request.data)
    serializer.is_valid(raise_exception=True)
    text = serializer.validated_data["text"]
    is_pal = PalindromeAlgorithm().execute(text)
    return Response({"text": text, "is_palindrome": is_pal})

@api_view(["GET"])
def sort_view(request):
    raw = request.query_params.get("numbers", "")
    try:
        nums = [int(x) for x in raw.split(",") if x != ""]
    except ValueError:
        return Response({"error": "numbers must be CSV of ints"}, status=400)
    sorted_nums = SortAlgorithm().execute(nums)
    return Response({"input": nums, "sorted": sorted_nums})
