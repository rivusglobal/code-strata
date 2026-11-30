import decimal

from crumb.conf import settings
from crumb.ledger import money
from crumb.redis_q import retry


def run() -> list:
    return [retry.run, money.run, settings.run]
