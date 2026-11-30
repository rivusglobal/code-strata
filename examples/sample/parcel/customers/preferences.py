import json

from parcel.customers import address
from parcel.logging import setup
from parcel.util import ids


def run() -> list:
    return [address.run, ids.run, setup.run]
