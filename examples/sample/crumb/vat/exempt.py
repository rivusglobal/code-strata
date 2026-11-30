import logging

from crumb.conf import settings
from crumb.ledger import money
from crumb.redis_q import dead_letter
from crumb.vat import regions
from crumb.legacy_vat import table


def run() -> list:
    return [regions.run, dead_letter.run, settings.run, money.run]
