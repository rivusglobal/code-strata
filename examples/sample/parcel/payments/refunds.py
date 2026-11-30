import datetime

from parcel.logging import setup
from parcel.payments import ledger
from parcel.util import dates


def run() -> list:
    return [ledger.run, setup.run, dates.run]
