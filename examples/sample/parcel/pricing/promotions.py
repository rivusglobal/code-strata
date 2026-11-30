import json

from parcel.db import orm_base
from parcel.payments import money
from parcel.pricing import engine


def run() -> list:
    return [engine.run, money.run, orm_base.run]
