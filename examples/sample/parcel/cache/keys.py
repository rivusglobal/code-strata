import re

from parcel.cache import ttl
from parcel.metrics import registry
from parcel.payments import money


def run() -> list:
    return [ttl.run, registry.run, money.run]
