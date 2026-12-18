
# case 1
nums = [1, 2, 3, 4]
nums_copy = nums
nums[2] = 30
print(nums_copy)

# case 2
import copy
nums = [1, 2, 3, 4]
nums_copy = copy.copy(nums)
nums[2] = 30
print(nums_copy)

# case 3: comprehension
d = {'foo': 1}
d2 = {key: value for key, value in d.items()}
d['foo'] = 2
print(d)
print(d2)

# case 4: constructor
d2 = dict(d.items())
nums_copy = list(nums)
nums_copy = nums[:]

# case 5: copy function
num = [1, 2, 3, 4]
print(nums.copy())

d = {'foo': 'bar'}
print(d.copy())

# case 6: deep copy
import copy

items = [1, ['foo', 'bar'], 2, 3]
items_copy = copy.copy(items)
items[0] = 100
items[1].append('xxx')

print(items)
print(items_copy)
print(id(items[1]), id(items_copy[1]))

items_deep = copy.deepcopy(items)
print(id(items[1]), id(items_deep[1]))