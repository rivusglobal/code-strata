import uuid

from parcel.carriers import carrier
from parcel.logging import setup
from parcel.util import ids


def run() -> list:
    return [carrier.run, setup.run, ids.run]
