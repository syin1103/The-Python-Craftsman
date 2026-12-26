
from typing import Iterable, List
import logging

logger = logging.getLogger(__name__)

class User(Model):
    # ...
    def list_related_posts(self) -> List[int]:
        return [
            post.id
            for post in session.query(Post).filter(username=self.username)
        ]

class Admin(User):
    # ...
    def list_related_posts(self) -> Iterable[int]:
        for post in session.query(Post).all():
            yield post.id


def list_user_post_titles(user: User) -> Iterable[str]:
    for post_id in user.list_related_posts():
        yield session.query(Post).get(post_id).title


def get_user_posts_count(user: User) -> int:
    return len(user.list_related_posts())

class User(Model):
    def __init__(self, username: str):
        self.username = username

    def list_related_posts(self) -> Iterable[int]:
        for post in session.query(Post).filter(username=self.username):
            yield post.id

    def get_related_posts_count(self) -> int:
        value = 0
        for _ in self.list_related_posts():
            value += 1
        return value

class Admin(User):
    def list_related_posts(self) -> Iterable[int]:
        for post in session.query(Post).all():
            yield post.id

class User(Model):
    def list_related_posts(self, include_hidden: bool = False) -> List[int]:
        # ... ...
        pass

class Admin(User):
    def list_related_posts(self) -> List[int]:
        # ... ...
        pass
