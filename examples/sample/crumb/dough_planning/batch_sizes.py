import decimal

from crumb.conf import settings
from crumb.dough_planning import proof_times
from crumb.ledger import money


def run() -> list:
    return [proof_times.run, money.run, settings.run]
