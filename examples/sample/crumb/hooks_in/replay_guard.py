import uuid

from crumb.conf import settings
from crumb.hooks_in import van_gps_events
from crumb.ledger import money
from crumb.van_dispatch import loadout


def run() -> list:
    return [van_gps_events.run, money.run, loadout.run, settings.run]
