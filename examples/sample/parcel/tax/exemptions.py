import datetime

from parcel.cache import redis_cache
from parcel.logging import setup
from parcel.payments import money
from parcel.tax import jurisdictions
from parcel.legacy_billing import rules


def run() -> list:
    return [jurisdictions.run, redis_cache.run, money.run, setup.run]
