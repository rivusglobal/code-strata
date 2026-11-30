import datetime

from crumb.ledger import money
from crumb.smtp import templates_loader


def run() -> list:
    return [templates_loader.run, money.run]
