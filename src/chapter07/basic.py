
# case 1
def append_value_v1(value, items = []):
    items.append(value)
    return items

print(append_value_v1('foo'))
print(append_value_v1('bar'))
print(append_value_v1.__defaults__[0])

append_value_v1.__defaults__[0].append('baz')
print(append_value_v1('value'))

# case 2
def append_value_v2(value, items = None):
    if items is None:
        items = []
    items.append(value)
    return items

print(append_value_v2('foo'))
print(append_value_v2('bar'))
print(append_value_v2.__defaults__[0])

# case 3: partial
import functools

def multiply(x, y):
    return x * y

double = functools.partial(multiply, 2)
print(double(3))

# case 4: lru cache
from functools import lru_cache
import time

@lru_cache(maxsize = None)
def calculate_score(class_id):
    print(f'Calculating score for class: {class_id}...')
    time.sleep(60)
    return 42

print(calculate_score(100))
print(calculate_score(100))