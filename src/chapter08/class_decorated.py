# case 1
import time
import random
from functools import wraps

class timer:
    def __init__(self, print_args):
        self.print_args = print_args

    def __call__(self, func):
        @wraps(func)
        def decorated(*args, **kwargs):
            st = time.perf_counter()
            ret = func(*args, **kwargs)
            if self.print_args:
                print(f'"{func.__name__}", args: {args}, kwargs: {kwargs}')
            print('time cost: {} seconds'.format(time.perf_counter() - st))
            return ret
        return decorated

@timer(print_args=True)
def random_sleep():
    time.sleep(random.random())

random_sleep()

# case 2
from functools import update_wrapper

class DelayedStart:
    def __init__(self, func):
        update_wrapper(self, func)
        self.func = func

    def __call__(self, *args, **kwargs):
        print(f'Wait for 1 second before starting')
        time.sleep(1)
        return self.func(*args, **kwargs)

    def eager_call(self, *args, **kwargs):
        print('Call without delay')
        return self.func(*args, **kwargs)

@DelayedStart
def hello():
    print('Hello World')

print(hello)
print(type(hello))
print(hello.__name__)

hello()
hello.eager_call()

# case 3
from functools import wraps
from functools import partial
from functools import update_wrapper

class DelayedStart:
    def __init__(self, func, *, duration = 1):
        update_wrapper(self, func)
        self.func = func
        self.duration = duration

    def __call__(self, *args, **kwargs):
        print(f'Wait for {self.duration} second before starting')
        time.sleep(self.duration)
        return self.func(*args, **kwargs)
    
    def eager_call(self, *args, **kwargs):
        print('Call without delay')
        return self.func(*args, **kwargs)

def delayed_start(**kwargs):
    return partial(DelayedStart, **kwargs)

@delayed_start(duration = 2)
def hello():
    print("Hello World")

hello()
