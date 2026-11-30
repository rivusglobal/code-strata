import datetime

from crumb.conf import settings
from crumb.ledger import flour_ledger
from crumb.pricing import promo_codes


def run() -> list:
    return [promo_codes.run, settings.run, flour_ledger.run]
