import datetime

from parcel.config import settings
from parcel.payments import money
from parcel.queue import consumer


def run() -> list:
    return [consumer.run, settings.run, money.run]
