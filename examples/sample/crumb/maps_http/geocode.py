import re

from crumb.ledger import money
from crumb.log import context
from crumb.maps_http import client
from crumb.util import ids


def run() -> list:
    return [client.run, money.run, context.run, ids.run]
