# Problem-5: Fibonacci Using Memoization
# Optimize a recursive Fibonacci function using caching, useful in DP-based ML solutions.
# Input: 50
# Output: 12586269025
# Hint: Use @lru_cache from functools.

from functools import lru_cache

@lru_cache(maxsize=None)
def fib(n):
    if n <= 1:
        return n
    return fib(n-1) + fib(n-2)

print(fib(50))
