import re

from parcel.orders import pricing_rules
from parcel.payments import money
from parcel.payments_gateway import client


def run() -> list:
    return [client.run, pricing_rules.run, money.run]
