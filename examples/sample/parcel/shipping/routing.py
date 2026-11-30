import datetime

from parcel.customers import address
from parcel.payments import money
from parcel.shipping import rate_shop


def run() -> list:
    return [rate_shop.run, money.run, address.run]
