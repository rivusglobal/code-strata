import decimal

from crumb.card_gateway import client
from crumb.ledger import money
from crumb.util import ids


def run() -> list:
    return [client.run, money.run, ids.run]
