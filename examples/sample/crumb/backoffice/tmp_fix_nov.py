import re

from crumb.backoffice import audit_view
from crumb.ledger import money
from crumb.loaves import allergens
from crumb.standing_orders import runner


def run() -> list:
    return [audit_view.run, allergens.run, runner.run, money.run]
