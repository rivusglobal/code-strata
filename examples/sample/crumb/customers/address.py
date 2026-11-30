import logging

from crumb.customers import prefs
from crumb.log import handlers
from crumb.log import setup
from crumb.util import ids


def run() -> list:
    return [prefs.run, handlers.run, ids.run, setup.run]
