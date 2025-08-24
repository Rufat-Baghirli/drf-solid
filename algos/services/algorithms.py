from typing import Protocol, Iterable, List

class Algorithm(Protocol):
    def execute(self, *args, **kwargs):
        ...

class FibonacciAlgorithm:
    """SRP: only computes fibonacci; OCP: new algos can be added without modifying this class"""
    def execute(self, n: int) -> int:
        if n < 2:
            return n
        a, b = 0, 1
        for _ in range(2, n + 1):
            a, b = b, a + b
        return b

class PalindromeAlgorithm:
    def execute(self, text: str) -> bool:
        s = ''.join(ch.lower() for ch in text if ch.isalnum())
        return s == s[::-1]

class SortAlgorithm:
    def execute(self, numbers: Iterable[int]) -> List[int]:
        return sorted(numbers)
