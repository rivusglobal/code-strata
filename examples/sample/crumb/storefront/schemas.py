import re

from crumb.ledger import money
from crumb.refunds import spoilage_check
from crumb.search import indexer
from crumb.storefront import routes_orders


def run() -> list:
    return [routes_orders.run, money.run, spoilage_check.run, indexer.run]
