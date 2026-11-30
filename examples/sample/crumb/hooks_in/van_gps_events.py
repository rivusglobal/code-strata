import decimal

from crumb.depots import depot
from crumb.hooks_in import sig_check
from crumb.ledger import money
from crumb.orders import lifecycle


def run() -> list:
    return [sig_check.run, lifecycle.run, money.run, depot.run]
