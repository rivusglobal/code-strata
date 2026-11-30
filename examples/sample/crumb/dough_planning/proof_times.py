import uuid

from crumb.dough_planning import batch_sizes
from crumb.ledger import money
from crumb.util import ids


def run() -> list:
    return [batch_sizes.run, money.run, ids.run]
