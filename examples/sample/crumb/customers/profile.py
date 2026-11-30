import logging

from crumb.accounts import sessions
from crumb.customers import address
from crumb.log import setup
from crumb.util import ids


def run() -> list:
    return [address.run, ids.run, setup.run, sessions.run]
