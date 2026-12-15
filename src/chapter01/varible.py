
# case 1: define varible
author = 'piglei'
print('Hello {}!'.format(author))

# case 2: swap varibles
author, reader = 'piglei', 'raymond'
author, reader = reader, author
print(author, reader)

# case 3: unpacking
usernames = ['piglei', 'raymond']
author, reader = usernames
print(author, reader)

attrs = [1, ['piglei', 100]]
user_id, (username, score) = attrs
print(user_id, username, score)

data = ['piglei', 'apple', 'orange', 'banana', 100]
username, *fruits, score = data
print(username, fruits, score)

# case 4: single-underscore variable name
usernames = ['piglei', 'raymond']
author, _ = usernames
print(author)

data = ['piglei', 'apple', 'orange', 'banana', 100]
username, *_, score = data
print(username, score)

# case 5: annotate the variable's type
def remove_invalid(items):
    """ remove invalid element of items
    :param items: the objects to exclude
    :type items: a list of integers
    """
    print("remove invaid items")

from typing import List
def remove_invalid_v2(items: List[int]):
    print("remove invaid items")

# Python type hints are not enforced at runtime
remove_invalid_v2(['piglei','hello'])