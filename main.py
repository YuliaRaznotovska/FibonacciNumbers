import redis
import time
import os

r = redis.Redis(host='redis', port=6379, decode_responses=True)

def check_cache(func):
    def wrapper(n):
        t1 = time.time()
        cache_number = r.get(str(n))
        if cache_number:
            result = int(cache_number)
            t2 = time.time()
            print(f"Time with cache: {t2 - t1:.6f} seconds")
            return result
        result = func(n)
        r.set(str(n), result)
        t2 = time.time()
        print(f"Time without cache: {t2 - t1:.6f} seconds")
        return result
    return wrapper


@check_cache
def count_fibonacci(n):
    a = 0
    b = 1
    fibonacci_number = 0
    if n == 0:
        fibonacci_number = a
    elif n == 1:
        fibonacci_number = b
    else:
        for i in range(2, n+1):
            fibonacci_number = a + b
            a = b
            b = fibonacci_number
    return fibonacci_number



print(count_fibonacci(100))

print(count_fibonacci(100))
