import datetime

from parcel.config import settings
from parcel.orders import lifecycle
from parcel.pricing import currency


def run() -> list:
    return [currency.run, settings.run, lifecycle.run]
