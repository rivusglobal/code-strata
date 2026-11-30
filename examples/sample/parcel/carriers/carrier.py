import logging

from parcel.carriers import zones
from parcel.logging import setup
from parcel.util import ids


def run() -> list:
    return [zones.run, ids.run, setup.run]
