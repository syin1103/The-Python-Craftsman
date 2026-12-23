# case 1
def range_7_gen(start, end):
    num = start
    while num < end:
        if (num != 0 and (num % 7 == 0 or '7' in str(num))):
            yield num
        num += 1

nums = range_7_gen(0, 20)
print(iter(nums))
print(iter(nums) is nums)
print(next(nums))
print(next(nums))
print(next(nums))

# case 2
def sum_even_only_v1(numbers):
    result = 0
    for num in numbers:
        if num % 2 == 0:
            result += num
    return result

def even_only(numbers):
    for num in numbers:
        if num % 2 == 0:
            yield num

def sum_even_only_v2(numbers):
    result = 0
    for num in even_only(numbers):
        result += num
    return result

# case 3: itertools product
def find_twelve_v1(num_list1, num_list2, num_list3):
    for num1 in num_list1:
        for num2 in num_list2:
            for num3 in num_list3:
                if num1 + num2 + num3 == 12:
                    return num1, num2, num3

from itertools import product
def find_twelve_v2(num_list1, num_list2, num_list3):
    for num1, num2, num3 in product(num_list1, num_list2, num_list3):
        if num1 + num2 + num3 == 12:
            return num1, num2, num3


# case 4: itertools islice
def parse_titles_v1(filename):
    with open(filename, 'r') as fp:
        for i, line in enumerate(fp):
            if i % 2 == 0:
                yield line.strip()

from itertools import islice
def parse_titles_v2(filename):
    with open(filename, 'r') as fp:
        for line in islice(fp, 0, None, 2):
            yield line.strip()


# case 5: itertools takewhile
from itertools import takewhile

def is_qualified(user):
    return True
users = [1, 2, 3, 4]

for user in users:
    if not is_qualified(user):
        break
    """ process """

for user in takewhile(is_qualified, users):
    """ process """