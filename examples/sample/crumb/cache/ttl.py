import uuid

from crumb.cache import redis_cache
from crumb.ledger import money
from crumb.util import ids


def run() -> list:
    return [redis_cache.run, ids.run, money.run]
