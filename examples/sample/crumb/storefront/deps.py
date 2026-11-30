import datetime

from crumb.dough_planning import plan
from crumb.ledger import money
from crumb.orders import lifecycle
from crumb.storefront import paging


def run() -> list:
    return [paging.run, money.run, plan.run, lifecycle.run]
