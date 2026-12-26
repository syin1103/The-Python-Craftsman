
# case 1
from collections.abc import Iterable
class ThreeFactory:
    def __init__(self, repeat):
        self.repeat = repeat

    def __iter__(self):
          for _ in range(self.repeat):
               yield 3

obj = ThreeFactory(2)
for i in obj:
     print(i)

print(isinstance(ThreeFactory(2), Iterable))

# case 2
from abc import ABC, abstractmethod

class Validator(ABC):
     @abstractmethod
     def validate(self, value):
          raise NotImplementedError

class Invalidator(Validator):
     pass

# obj = Invalidator() # error