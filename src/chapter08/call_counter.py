# case 1
import time
import random
from functools import wraps

def timer(func):
    @wraps(func)
    def decorated(*args, **kwargs):
       st = time.perf_counter()
       ret = func(*args, **kwargs)
       print('time_cost: {} seconds'.format(time.perf_counter() - st))
       return
    return decorated

def calls_counter(func):
    counter = 0

    @wraps(func)
    def decorated(*args, **kwargs):
        nonlocal counter
        counter += 1
        return func(*args, **kwargs)

    def print_counter():
        print(f'Counter: {counter}')

    decorated.print_counter = print_counter
    return decorated

@timer
@calls_counter
def random_sleep():
    time.sleep(random.random())

random_sleep()
random_sleep()
random_sleep.print_counter()

# case 2
def delayed_start(func = None, *, duration = 1):
    def decorator(_func):
        def wrapper(*args, **kwargs):
            print(f'Wait for {duration} second before starting')
            time.sleep(duration)
            return func(args, **kwargs)
        return wrapper

    if func is None:
        return decorator
    else:
        return decorator(func)

@delayed_start
def hello1():
    print('hello1...')

@delayed_start(duration=2)
def hello2():
    print('hello2...')

@delayed_start()
def hello3():
    print('hello3...')