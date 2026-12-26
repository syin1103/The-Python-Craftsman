# case 1
import random

class Duck:
    def __init__(self, color):
        self.color = color

    def quack(self):
        print(f"Hi, I'm a {self.color} duck!" )

    @classmethod
    def create_random(cls):
        color = random.choice(['yellow', 'white', 'gray'])
        return cls(color = color)

d = Duck('yellow')
d.quack()

d = Duck.create_random()
d.quack()

# case 2
class Cat:
    def __init__(self, name):
        self.name = name

    def say(self):
        sound = self.get_sound()
        print(f'{self.name}: {sound}...')

    @staticmethod
    def get_sound():
        repeats = random.randrange(1, 10)
        return ' '.join(['Meow'] * repeats)

c = Cat('Jack')
c.say()

# case 3
import os

class FilePath:
    def __init__(self, path):
        self.path = path

    def get_basename(self):
        return self.path.split(os.sep)[-1]

    @property
    def basename(self):
        return self.path.rsplit(os.sep, 1)[-1]

    @basename.setter
    def basename(self, name):
        new_path = self.path.rsplit(os.sep, 1)[:-1] + [name]
        self.path = new_path

    @basename.deleter
    def basename(self):
        raise RuntimeError('Can not delete basename')

p = FilePath('/tmp/foo.py')
p.basename = 'bar.txt'
print(p.path)
del p.basename

# case 4
def count_vowels(fp):
    VOWELS_LETTERS = {'a', 'e', 'i', 'o', 'u'}
    count = 0
    for line in fp:
        for char in line:
            if char.lower() in VOWELS_LETTERS:
                count += 1
    return count
