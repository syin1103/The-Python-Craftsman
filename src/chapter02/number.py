
# case 1: basic
score = 100
temp = 37.2
com = 1 + 2j

print(int(temp))
print(float(score))

i = 1_000_000
print(i + 10)

# case 2: float
print(0.1 + 0.2)

from decimal import Decimal
print(Decimal('0.1') + Decimal('0.2'))

# case 3: bool
numbers = [1, 2, 4, 5, 7]
count = 0
for i in numbers:
  if i % 2 == 0:
    count += 1
print(count)

count = sum(i % 2 == 0 for i in numbers)
print(count)