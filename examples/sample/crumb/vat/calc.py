import logging

from crumb.cache import keys
from crumb.conf import settings
from crumb.vat import exempt


def run() -> list:
    return [exempt.run, settings.run, keys.run]
