import re

from crumb.customers import address
from crumb.storefront import routes_standing
from crumb.van_dispatch import handoff


def run() -> list:
    return [routes_standing.run, handoff.run, address.run]
