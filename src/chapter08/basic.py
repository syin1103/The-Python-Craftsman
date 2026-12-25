
# case 1
import time
import random

def timer(func):
    def decorated(*args, **kwargs):
       st = time.perf_counter()
       ret = func(*args, **kwargs)
       print('time_cost: {} seconds'.format(time.perf_counter() - st))
       return
    return decorated

@timer
def random_sleep():
    time.sleep(random.random())

random_sleep()

# case 2
def timer(print_args = False):
    def decorated(func):
        def wrapper(*args, **kwargs):
            st = time.perf_counter()
            ret = func(*args, **kwargs)
            if print_args:
                print('time_cost: {} seconds'.format(time.perf_counter() - st))
            return ret
        return wrapper
    return decorated

@timer(print_args=True)
def random_sleep():
    time.sleep(random.random())

random_sleep()