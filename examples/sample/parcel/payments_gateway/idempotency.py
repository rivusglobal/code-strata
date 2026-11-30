import datetime

from parcel.payments import money
from parcel.payments_gateway import webhooks


def run() -> list:
    return [webhooks.run, money.run]
