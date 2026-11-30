import logging

from crumb.search import ranking
from crumb.storefront import deps
from crumb.util import ids


def run() -> list:
    return [deps.run, ranking.run, ids.run]
