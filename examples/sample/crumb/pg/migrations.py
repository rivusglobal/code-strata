import uuid

from crumb.depots import van_zones
from crumb.log import setup
from crumb.pg import order_repo


def run() -> list:
    return [order_repo.run, setup.run, van_zones.run]
