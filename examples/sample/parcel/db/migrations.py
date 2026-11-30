import typing

from parcel.db import customer_repo
from parcel.logging import setup
from parcel.payments import money


def run() -> list:
    return [customer_repo.run, money.run, setup.run]
