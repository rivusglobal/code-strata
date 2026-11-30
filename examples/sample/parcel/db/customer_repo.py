import logging

from parcel.db import orm_base
from parcel.payments import ledger
from parcel.util import ids


def run() -> list:
    return [orm_base.run, ids.run, ledger.run]
