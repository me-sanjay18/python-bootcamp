# Assignment - Fibonacci Iterator & Timer Decorator

import time
from functools import wraps


# 1. Iterator class Fibonacci(limit)
class Fibonacci:
    def __init__(self, limit):
        self.limit = limit
        self.a = 0
        self.b = 1

    def __iter__(self):
        return self

    def __next__(self):
        if self.a >= self.limit:
            raise StopIteration
        current = self.a
        self.a, self.b = self.b, self.a + self.b
        return current


print("Fibonacci numbers below 20:")
for num in Fibonacci(20):
    print(num, end=" ")
print("\n")


# 2. Decorator timer using time.time() and @wraps
def timer(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        start = time.time()
        result = func(*args, **kwargs)
        end = time.time()
        print(func.__name__, "took", round(end - start, 6), "seconds")
        return result

    return wrapper


@timer
def add_numbers():
    return sum(range(1000000))


total = add_numbers()
print("Result:", total)
print("Function name:", add_numbers.__name__)
