import uuid

from parcel.inventory import sync
from parcel.logging import setup
from parcel.payments import money


def run() -> list:
    return [sync.run, setup.run, money.run]
