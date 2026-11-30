import json

from crumb.ledger import money
from crumb.routing import tracking_sync
from crumb.tokens import rotation


def run() -> list:
    return [tracking_sync.run, rotation.run, money.run]
