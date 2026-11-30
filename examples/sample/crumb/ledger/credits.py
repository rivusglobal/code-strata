import uuid

from crumb.ledger import flour_ledger
from crumb.log import context
from crumb.log import setup


def run() -> list:
    return [flour_ledger.run, setup.run, context.run]
