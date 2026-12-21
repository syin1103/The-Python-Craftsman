
# case 1: LBYL, look before you leap
def incr_by_one(value):
    if isinstance(value, int):
        return value + 1
    elif isinstance(value, str) and value.isdigit():
        return int(value) + 1
    else:
        print(f'Unable to perform incr for value: "{value}"')

print(incr_by_one(5))
print(incr_by_one('73'))
print(incr_by_one('not_a_number'))

# case 2: EAFP
def incr_by_one(value):
    try:
        return int(value) + 1
    except(TypeError, ValueError) as e:
        print(f'Unable to perform incr for value: "{value}", error: {e}')

print(incr_by_one(5))
print(incr_by_one('73'))
print(incr_by_one('not_a_number'))