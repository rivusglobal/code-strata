import datetime

from parcel.carriers import service_level
from parcel.db import orm_base
from parcel.payments import money
from parcel.pricing import currency


def run() -> list:
    return [currency.run, orm_base.run, service_level.run, money.run]
