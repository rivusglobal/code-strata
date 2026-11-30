import logging

from crumb.log import setup
from crumb.pricing import old_pricing_v2
from crumb.standing_orders import cutoff_clock
from crumb.util import ids


def run() -> list:
    return [cutoff_clock.run, setup.run, old_pricing_v2.run, ids.run]
