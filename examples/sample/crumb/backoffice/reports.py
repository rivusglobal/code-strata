import typing

from crumb.backoffice import dashboard
from crumb.ledger import money
from crumb.standing_orders import cutoff_clock


def run() -> list:
    return [dashboard.run, money.run, cutoff_clock.run]
