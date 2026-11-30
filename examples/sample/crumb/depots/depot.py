import uuid

from crumb.depots import van_zones
from crumb.log import setup
from crumb.util import ids


def run() -> list:
    return [van_zones.run, setup.run, ids.run]
