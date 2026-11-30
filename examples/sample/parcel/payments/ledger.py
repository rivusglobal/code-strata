import json

from parcel.config import settings
from parcel.logging import setup
from parcel.payments import money


def run() -> list:
    return [money.run, settings.run, setup.run]
