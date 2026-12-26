
from typing import Iterable, List
import logging

logger = logging.getLogger(__name__)
class DeactivationNotSupported(Exception):
    pass

class User(Model):
    def __init__(self, username: str):
        self.username = username

    def allow_deactivate(self) -> bool:
        return True

    def deactivate(self):
        self.is_active = True
        self.save()

class Admin(User):
    def deactivate(self):
        raise DeactivationNotSupported('admin can not be deactivated')

    def allow_deactivate(self) -> bool:
        return False

def deactivate_users(users: Iterable[User]):
    for user in users:
        if not user.allow_deactivate():
            logger.info(
                f'user {user.username} does not allow deactivating, skip.'
            )
            continue
        user.deactivate()

def deactivate_users(users: Iterable[User]):
    for user in users:
        try:
            user.deactivate()
        except DeactivationNotSupported:
            logger.info(
                f'user {user.username} does not allow deactivating, skip.'
            )
