
# case 1: getting the index while iterating over a list
names = ['foo', 'bar']
for index, s in enumerate(names):
    print(index, s)

for index, s in enumerate(names, start = 10):
    print(index, s)

# case 2: list comprehensi
def remove_odd_mul_100(numbers):
    results= []
    for number in numbers:
        if number % 2 == 1:
          continue
        results.append(number * 100)
    return results

numbers = [1, 2, 3, 4, 5, 6]
print(remove_odd_mul_100(numbers))

results = [number * 100 for number in numbers if number % 2 == 0]
print(results)

# case 3: understanding list mutability
def add_str(in_func_obj):
    print(f'In add [before]: in_func_obj="{in_func_obj}"')
    in_func_obj += ' suffix'
    print(f'In add [after]: in_func_obj="{in_func_obj}"')

orig_obj = 'foo'
print(f'Outside [before]: orig_obj="{orig_obj}"')
add_str(orig_obj)
print(f'Outside [after]: orig_obj="{orig_obj}"')


def add_list(in_func_obj):
    print(f'In add [before]: in_func_obj="{in_func_obj}"')
    in_func_obj += ['baz']
    print(f'In add [after]: in_func_obj="{in_func_obj}"')

orig_obj = ['foo', 'bar']
print(f'Outside [before]: orig_obj="{orig_obj}"')
add_list(orig_obj)
print(f'Outside [after]: orig_obj="{orig_obj}"')