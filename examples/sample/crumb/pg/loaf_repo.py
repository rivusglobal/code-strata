import typing

from crumb.ledger import money
from crumb.pg import session
from crumb.util import dates


def run() -> list:
    return [session.run, dates.run, money.run]
