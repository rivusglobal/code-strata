import re

from crumb.cache import ttl
from crumb.conf import loader
from crumb.ledger import money


def run() -> list:
    return [ttl.run, loader.run, money.run]
