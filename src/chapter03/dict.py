
# case 1: basic
movie = {'name': 'Burning', 'type': 'movie', 'year': 2018}
print(movie['year'])

movie['rating'] = 10
print(movie)

movie['rating'] = 9
print(movie)

# case 2: traverse
for key in movie:
    print(key, movie[key])

for key, value in movie.items():
    print(key, value)

try:
    rating = movie['rating']
except KeyError:
    rating = 0

print(movie.get('rating', 0))
print(movie.get('hello', 0))

# case 3: setdefault
d = {'title': 'foobar'}
d.setdefault('items', []).append('foo')
print(d)

d.setdefault('items', []).append('bar')
print(d)

d.pop('hello', None)
print(d)

# case 4: dictionary comprehension
d1 = {'foo': 3, 'bar': 4}
d2 = {key: value * 10 for key, value in d1.items() if key == 'foo'}
print (d2)

# case 5: ordered dict
from collections import OrderedDict

d = OrderedDict()
d['FIRST_KEY'] = 1
d['SECOND_KEY'] = 2
for key in d:
    print(key)

d1 = {'name': 'piglei', 'fruit': 'apple'}
d2 = {'fruit': 'apple', 'name': 'piglei'}
print(d1 == d2)   # True

d1 = OrderedDict(name='piglei', fruit='apple')
d2 = OrderedDict(fruit='apple', name='piglei')
print(d1 == d2)   # False