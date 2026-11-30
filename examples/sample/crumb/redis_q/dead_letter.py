import uuid

from crumb.ledger import money
from crumb.loaves import product
from crumb.redis_q import retry


def run() -> list:
    return [retry.run, money.run, product.run]
