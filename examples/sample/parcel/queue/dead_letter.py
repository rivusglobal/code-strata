import uuid

from parcel.logging import setup
from parcel.queue import consumer
from parcel.util import ids


def run() -> list:
    return [consumer.run, setup.run, ids.run]
