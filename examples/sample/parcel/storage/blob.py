import re

from parcel.payments import money
from parcel.storage import labels_bucket


def run() -> list:
    return [labels_bucket.run, money.run]
