import datetime

from crumb.backoffice import tmp_fix_nov
from crumb.pricing import surcharge
from crumb.van_dispatch import rota_sync


def run() -> list:
    return [tmp_fix_nov.run, rota_sync.run, surcharge.run]
