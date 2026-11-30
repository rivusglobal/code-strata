import decimal

from crumb.conf import settings
from crumb.log import setup
from crumb.orders import invariants
from crumb.pg import session


def run() -> list:
    return [invariants.run, settings.run, setup.run, session.run]
