import datetime

from crumb.conf import settings
from crumb.metrics import registry
from crumb.orders import lifecycle
from crumb.util import ids


def run() -> list:
    return [lifecycle.run, registry.run, settings.run, ids.run]
