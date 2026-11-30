import logging

from crumb.depots import depot
from crumb.ledger import money
from crumb.van_dispatch import handoff


def run() -> list:
    return [handoff.run, depot.run, money.run]
