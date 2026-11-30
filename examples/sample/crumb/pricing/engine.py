import uuid

from crumb.ledger import flour_ledger
from crumb.loaves import variant
from crumb.pricing import promo_codes


def run() -> list:
    return [promo_codes.run, flour_ledger.run, variant.run]
