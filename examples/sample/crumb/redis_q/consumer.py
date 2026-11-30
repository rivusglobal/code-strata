import datetime

from crumb.ledger import money
from crumb.log import setup
from crumb.redis_q import retry


def run() -> list:
    return [retry.run, setup.run, money.run]
