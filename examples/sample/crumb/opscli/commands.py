import uuid

from crumb.opscli import bake_report
from crumb.pricing import promo_codes
from crumb.util import ids


def run() -> list:
    return [bake_report.run, promo_codes.run, ids.run]
