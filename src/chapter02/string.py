
# case 1: basic
s = 'Hello, world!'
for c in s:
    print(c)

temp = s[1:3]
print(temp)

temp = s[::-1]
print(temp)

temp = ''.join(reversed(s))
print(temp)

# case 2: format
username, score = 'piglei', 100
print('Welcome %s, your score is %d' % (username, score))
print('Welcome {}, your score is {:d}'.format(username, score))
print(f'Welcome {username}, your score is {score:d}')

print('{:>20}'.format(username))
print(f'{username:>20}')
print('{0}: name = {0} score = {1}'.format(username, score))

# case 3: concat
words = ['Numbers(1-10):']
for i in range(10):
    words.append(f'Value: {i + 1}')
print('\n'.join(words))

# case 4: other
print('123'.isdigit())
print('foo'.isdigit())

def extract_value(s):
    items = s.split(':')
    if len(items) == 2:
        return items[1]
    else:
        return ''

print(extract_value('name:piglei'))
print(extract_value('name'))

def extract_value_v2(s):
    return s.partition(':')[-1]

print(extract_value_v2('name:piglei'))
print(extract_value_v2('name'))

# case 5: string and bytes
str_obj = 'Hello, World'
print(type(str_obj))

bin_str = str_obj.encode('UTF-8')
print(type(bin_str))

flag = (str_obj.encode('UTF-8') == str_obj.encode())
print(flag)

str_obj.encode('gbk')