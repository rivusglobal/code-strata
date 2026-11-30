import datetime

from parcel.payments import money
from parcel.search import ranking


def run() -> list:
    return [ranking.run, money.run]
