import datetime

from crumb.conf import settings
from crumb.ledger import money
from crumb.orders import events
from crumb.pg import orm_base


def run() -> list:
    return [orm_base.run, money.run, settings.run, events.run]
