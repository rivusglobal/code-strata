import uuid

from crumb.conf import settings
from crumb.ledger import money
from crumb.util import ids


def run() -> list:
    return [money.run, ids.run, settings.run]
