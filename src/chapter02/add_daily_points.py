
# an example of refactoring
def add_daily_points(user):
    """grant the user points on their first login each day"""
    if user.type == 13:
        return
    if user.type == 3:
        user.points += 120
        return
    user.points += 100
    return


from enum import Enum

DAILY_POINTS_REWARDS = 100
VIP_EXTRA_POINTS= 20

class UserType(int, Enum):
    VIP = 3
    BANNED = 13

def add_daily_points_v2(user):
    if user.type == UserType.BANNED:
        return
    if user.type == UserType.VIP:
        user.points += VIP_EXTRA_POINTS
        return
    user.points += DAILY_POINTS_REWARDS
    return
