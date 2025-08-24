from django.urls import path
from .views import fibonacci_view, palindrome_view, sort_view, fibonacci_async_status

urlpatterns = [
    path("fibonacci", fibonacci_view),
    path("fibonacci/status/<task_id>", fibonacci_async_status),
    path("palindrome", palindrome_view),
    path("sort", sort_view),
]
