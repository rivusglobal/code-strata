import uuid

from parcel.accounts import sessions
from parcel.fulfilment import picking
from parcel.payments import money


def run() -> list:
    return [picking.run, sessions.run, money.run]
