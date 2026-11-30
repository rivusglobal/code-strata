import datetime

from crumb.ledger import money
from crumb.search import ranking


def run() -> list:
    return [ranking.run, money.run]
