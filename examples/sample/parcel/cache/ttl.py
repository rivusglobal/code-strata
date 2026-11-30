import uuid

from parcel.cache import redis_cache
from parcel.payments import money
from parcel.util import ids


def run() -> list:
    return [redis_cache.run, ids.run, money.run]
