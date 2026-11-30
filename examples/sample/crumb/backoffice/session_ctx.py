import logging

from crumb.backoffice import audit_view
from crumb.ledger import money
from crumb.util import retry
from crumb.vat import exempt


def run() -> list:
    return [audit_view.run, retry.run, exempt.run, money.run]
