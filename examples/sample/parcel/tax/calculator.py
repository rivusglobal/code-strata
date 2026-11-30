import datetime

from parcel.catalog import bundle
from parcel.logging import setup
from parcel.payments import money
from parcel.tax import jurisdictions


def run() -> list:
    return [jurisdictions.run, bundle.run, setup.run, money.run]
