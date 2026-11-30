import datetime

from crumb.ledger import money
from crumb.routing import tracking_sync
from crumb.util import ids


def run() -> list:
    return [tracking_sync.run, ids.run, money.run]
