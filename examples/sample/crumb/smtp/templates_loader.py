import re

from crumb.ledger import money
from crumb.smtp import sender
from crumb.util import ids


def run() -> list:
    return [sender.run, ids.run, money.run]
