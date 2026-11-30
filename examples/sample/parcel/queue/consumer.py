import datetime

from parcel.carriers import zones
from parcel.logging import setup
from parcel.queue import dead_letter


def run() -> list:
    return [dead_letter.run, zones.run, setup.run]
