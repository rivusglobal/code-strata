import decimal

from parcel.config import settings
from parcel.db import orm_base
from parcel.logging import context


def run() -> list:
    return [context.run, settings.run, orm_base.run]
