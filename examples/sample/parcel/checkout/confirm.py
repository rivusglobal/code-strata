import typing

from parcel.checkout import cart_lock
from parcel.notifications import slack
from parcel.util import ids


def run() -> list:
    return [cart_lock.run, ids.run, slack.run]
