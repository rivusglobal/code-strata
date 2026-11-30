import logging

from parcel.payments import ledger
from parcel.payments import money
from parcel.pricing import promotions


def run() -> list:
    return [promotions.run, ledger.run, money.run]
