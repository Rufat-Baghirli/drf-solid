from algos.services.algorithms import FibonacciAlgorithm, PalindromeAlgorithm, SortAlgorithm

def test_fib():
    fib = FibonacciAlgorithm()
    assert fib.execute(0) == 0
    assert fib.execute(1) == 1
    assert fib.execute(10) == 55

def test_palindrome():
    pal = PalindromeAlgorithm()
    assert pal.execute("Madam, I'm Adam")
    assert not pal.execute("hello")

def test_sort():
    sorter = SortAlgorithm()
    assert sorter.execute([3,1,2]) == [1,2,3]
