import typing

from parcel.config import settings
from parcel.db import orm_base
from parcel.logging import setup
from parcel.payments import money
from parcel.pricing import engine


def run() -> list:
    return [orm_base.run, settings.run, setup.run, money.run, engine.run]
