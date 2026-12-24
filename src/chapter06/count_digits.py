# case 1: count digit chars in file
def count_digits_v1(fname):
    count = 0
    with open(fname) as fp:
        for line in fp:
            for s in line:
                if s.isdigit():
                    count += 1
    return count

count = count_digits_v1('test.txt')
print(count)

# case 2: while + read
def count_digits_v2(fname):
    count = 0
    block_size = 1024 * 8
    with open(fname) as fp:
        while(True):
            chunk = fp.read(block_size)
            if not chunk:
                break
            for s in chunk:
                if s.isdigit():
                    count += 1
    return count

count = count_digits_v2('test.txt')
print(count)

# case 3: iter
from functools import partial
def count_digits_v3(fname):
    count = 0
    block_size = 1024 * 8
    with open(fname) as fp:
        _read = partial(fp.read, block_size)
        for chunk in iter(_read, ''):
            for s in chunk:
                if s.isdigit():
                    count += 1
    return count

count = count_digits_v3('test.txt')
print(count)

# case 4: decouple the loop body
from functools import partial
def read_file_digits(fp, block_size = 1024 * 8):
    _read = partial(fp.read, block_size)
    for chunk in iter(_read, ''):
        for s in chunk:
            if s.isdigit():
                yield s

def count_digits_v4(fname):
    count = 0
    with open(fname) as file:
        for _ in read_file_digits(file):
            count += 1
    return count

count = count_digits_v4('test.txt')
print(count)

from collections import defaultdict
def count_even_groups(fname):
    counter = defaultdict(int)
    with open(fname) as file:
        for num in read_file_digits(file):
                if int(num) % 2 == 0:
                    counter[int(num)] += 1
    return counter

counter = count_even_groups("test.txt")
print(counter)