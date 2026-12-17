
# case 1
t = tuple('foo')
print(t)

# case 2: return tuple
def get_rectangle():
    width = 100
    height = 20
    return width, height

result = get_rectangle()
print(result, type(result))

width, height = get_rectangle()
print(width, height)

# case 3: generator comprehension
results = tuple((n * 100 for n in range(10) if n % 2 == 0))
print(results)

# case 4
user_info = ('piglei', 'MALE', 30, True)
print(user_info[2])

# case 5: named tuple
from collections import namedtuple
Rectangle = namedtuple('Rectangle', 'width, height')
rect = Rectangle(100, 20)
rect = Rectangle(width = 100, height = 20)
print(rect[0])
print(rect.width)

# rect.width += 1