import re

from parcel.api import routes_orders
from parcel.logging import setup
from parcel.util import ids


def run() -> list:
    return [routes_orders.run, ids.run, setup.run]
