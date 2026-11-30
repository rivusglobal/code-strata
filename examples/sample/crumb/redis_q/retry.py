import json

from crumb.ledger import money
from crumb.redis_q import producer


def run() -> list:
    return [producer.run, money.run]
