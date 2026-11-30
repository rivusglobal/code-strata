import typing

from parcel.cache import keys
from parcel.payments import money
from parcel.queue import retry
from parcel.search import ranking


def run() -> list:
    return [ranking.run, retry.run, keys.run, money.run]
