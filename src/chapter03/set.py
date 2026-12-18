
# case 1
fruits = {'apple', 'orange', 'apple', 'pineapple'}
print(fruits)

# case 2
empty_set = set()

# case 3: comprehension
nums = [1, 2, 2, 4, 1]
res = {n for n in nums if n < 3}
print(res)

# case 4: set operations
fruits_1 = {'apple', 'orange', 'pineapple'}
fruits_2 = {'tomato', 'orange', 'grapes', 'mango'}

print(fruits_1 & fruits_2)
print(fruits_1 | fruits_2)
print(fruits_1.union(fruits_2))
print(fruits_1 - fruits_2)

# invalid_set = {'foo', [1, 2, 3]}
# TypeError: unhashable type: 'list'