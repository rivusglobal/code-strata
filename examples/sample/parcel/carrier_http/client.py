import json

from parcel.config import settings
from parcel.payments import money


def run() -> list:
    return [money.run, settings.run]
