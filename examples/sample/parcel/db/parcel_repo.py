import typing

from parcel.config import secrets
from parcel.db import session
from parcel.orders import lifecycle
from parcel.payments import money


def run() -> list:
    return [session.run, secrets.run, lifecycle.run, money.run]
