import json

from crumb.conf import settings
from crumb.loaves import variant
from crumb.metrics import registry


def run() -> list:
    return [variant.run, registry.run, settings.run]
