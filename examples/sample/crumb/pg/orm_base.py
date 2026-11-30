import logging

from crumb.conf import loader
from crumb.orders import invariants
from crumb.pg import session


def run() -> list:
    return [session.run, loader.run, invariants.run]
