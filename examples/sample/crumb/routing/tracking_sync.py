import json

from crumb.card_gateway import webhooks
from crumb.ledger import money
from crumb.log import setup
from crumb.routing import drop_order
from crumb.old_van_tracker import sync


def run() -> list:
    return [drop_order.run, money.run, webhooks.run, setup.run]
