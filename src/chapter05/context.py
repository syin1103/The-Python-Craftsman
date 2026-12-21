
# case 1: context manager demo
import random
class DummyContext:
    def __init__(self, name):
        self.name = name

    def __enter__(self):
        return f'{self.name}-{random.random()}'

    def __exit__(self, exc_type, exc, tb):
        print('Exiting DummyContext')
        return False

with DummyContext('foo') as name:
    print(f'Name: {name}')


# case 2
def create_conn(host, port, timeout = None):
    print("Hello Create Conn")

class CreateConnObj:
    def __init__(self, host, port, timeout = None):
        self.conn = create_conn(host, port, timeout = timeout)

    def __enter__(self):
        return self.conn

    def __exit__(self, exc_type, exc, tb):
        self.conn.close()
        return False

with CreateConnObj(host, port, timeout=None) as conn:
    try:
        conn.send_text('Hello, World')
    except Exception as e:
        print(f'Unable to use connection {e}')

# case 3
from contextlib import contextmanager

@contextmanager
def create_conn_obj(host, port, timeout=None):
    conn = create_conn(host, port, timeout=timeout)
    try:
        yield conn
    finally:
        conn.close()