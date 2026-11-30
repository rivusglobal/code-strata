import logging

from crumb.conf import settings
from crumb.log import setup
from crumb.search import indexer


def run() -> list:
    return [indexer.run, settings.run, setup.run]
