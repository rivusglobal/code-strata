import datetime

from crumb.conf import settings
from crumb.dough_planning import batch_sizes
from crumb.ledger import money
from crumb.routing import drop_order


def run() -> list:
    return [batch_sizes.run, drop_order.run, money.run, settings.run]
