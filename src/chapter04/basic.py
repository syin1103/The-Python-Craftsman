
# case 1
class Foo:
    pass

print(bool(Foo))
print(bool(Foo()))

# case 2
class UserCollection:
    def __init__(self, users):
        self.item = users

users = UserCollection(['piglei', 'raymond'])
if len(users.item) > 0:
    print("There's some users in collection")

# case 3
class UserCollection:
    def __init__(self, users):
        self.item = users

    def __len__(self):
        return len(self.item)

users = UserCollection(['piglei', 'raymond'])
if users:
    print("There's some users in collection")

# case 4
users = UserCollection([])
print(len(users))

users = UserCollection(['piglei', 'raymond'])
print(len(users))

# case 5
class ScoreJudger:
    def __init__(self, score):
        self.score = score

    def __bool__(self):
        return self.score >= 60

print(bool(ScoreJudger(60)))
print(bool(ScoreJudger(59)))

# case 6
class EqualWithAnything:
    def __eq__(self, other):
        return True

foo = EqualWithAnything()
print(foo == 'String')
print(foo == None)
print(foo is None)