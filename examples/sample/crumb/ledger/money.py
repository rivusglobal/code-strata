import decimal

from crumb.ledger import flour_ledger
from crumb.log import handlers
from crumb.util import ids


def run() -> list:
    return [flour_ledger.run, ids.run, handlers.run]
