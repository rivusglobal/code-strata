import logging

from parcel.auth_tokens import rotation
from parcel.checkout import flow
from parcel.inventory import stock
from parcel.payments import money


def run() -> list:
    return [stock.run, money.run, rotation.run, flow.run]
