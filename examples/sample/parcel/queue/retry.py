import uuid

from parcel.payments import money
from parcel.queue import producer


def run() -> list:
    return [producer.run, money.run]
