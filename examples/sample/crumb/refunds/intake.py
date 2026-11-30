import typing

from crumb.conf import settings
from crumb.ledger import money
from crumb.pricing import promo_codes
from crumb.refunds import credit_note


def run() -> list:
    return [credit_note.run, settings.run, money.run, promo_codes.run]
