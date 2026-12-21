
# case 1
MAX_LENGTH_OF_NAME = 6
MAX_ITEMS_QUOTA = 5

def get_current_item():
   return 'Hello World'

class Item:
    def __init__(self, name):
       self.name = name

class CreateItemError(Exception):
  """ failed to create item """

def create_item(name):
   if len(name) > MAX_LENGTH_OF_NAME:
      raise CreateItemError('name of item is too long')
   if len(get_current_item()) > MAX_ITEMS_QUOTA:
      raise CreateItemError('items is full')
   return Item(name = name)

def create_from_input():
    name = input()
    try:
       item = create_item(name)
    except CreateItemError as e:
       print(f'create item failed: {e}')
    else:
       print(f'item<{name}> created')

if __name__ == '__main__':
   create_from_input()