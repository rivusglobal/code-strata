import datetime

from crumb.customers import prefs
from crumb.ledger import money
from crumb.pricing import promo_codes
from crumb.s3_blob import labels_bucket


def run() -> list:
    return [promo_codes.run, labels_bucket.run, prefs.run, money.run]
