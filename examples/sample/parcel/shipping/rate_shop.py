import uuid

from parcel.payments import money
from parcel.shipping import tracking_sync


def run() -> list:
    return [tracking_sync.run, money.run]
