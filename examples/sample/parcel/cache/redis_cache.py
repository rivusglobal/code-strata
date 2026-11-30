import decimal

from parcel.api import deps
from parcel.cache import keys
from parcel.logging import setup
from parcel.payments import money
from parcel.util import ids


def run() -> list:
    return [keys.run, setup.run, ids.run, money.run, deps.run]
