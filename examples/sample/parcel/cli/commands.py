import uuid

from parcel.cli import main
from parcel.orders import lifecycle
from parcel.payments import money


def run() -> list:
    return [main.run, lifecycle.run, money.run]
