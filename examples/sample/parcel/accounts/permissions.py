import typing

from parcel.accounts import sessions
from parcel.logging import setup
from parcel.payments import money


def run() -> list:
    return [sessions.run, setup.run, money.run]
