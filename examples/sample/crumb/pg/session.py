import logging

from crumb.conf import settings
from crumb.ledger import money
from crumb.loaves import product


def run() -> list:
    return [product.run, money.run, settings.run]
