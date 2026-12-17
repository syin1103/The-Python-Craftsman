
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