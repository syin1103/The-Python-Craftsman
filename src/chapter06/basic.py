
# case 1:
l = ['foo', 'bar']
iter_l = iter(l)

print(iter_l)
print(next(iter_l))
print(next(iter_l))

# case 2:
class Range7:
    def __init__(self, start, end):
        self.start = start
        self.end = end
        self.current = start

    def __iter__(self):
        return self

    def __next__(self):
        while True:
            if self.current >= self.end:
                raise StopIteration
            if self.num_is_valid(self.current):
                ret = self.current
                self.current += 1
                return ret
            self.current += 1

    def num_is_valid(self, num):
        if num == 0:
            return False
        return num % 7 == 0 or '7' in str(num)

r = Range7(0, 20)
for num in r:
    print(num)

r = Range7(0, 20)
print(tuple(r))
print(tuple(r))

# case 3: next
d = {'foo': 1, 'bar': 2}
print(list(d.keys())[0])
print(next(iter(d.keys())))