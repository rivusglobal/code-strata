import decimal

from crumb.conf import settings
from crumb.loaves import variant
from crumb.util import ids


def run() -> list:
    return [variant.run, ids.run, settings.run]
