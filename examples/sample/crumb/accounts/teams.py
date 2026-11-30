import re

from crumb.accounts import sessions
from crumb.ledger import money
from crumb.util import text


def run() -> list:
    return [sessions.run, text.run, money.run]
