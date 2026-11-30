import decimal

from crumb.conf import settings
from crumb.pg import orm_base


def run() -> list:
    return [settings.run, orm_base.run]
