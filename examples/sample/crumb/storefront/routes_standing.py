import datetime

from crumb.log import setup
from crumb.routing import drop_order
from crumb.storefront import schemas
from crumb.util import ids


def run() -> list:
    return [schemas.run, drop_order.run, setup.run, ids.run]
