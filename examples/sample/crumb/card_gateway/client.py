import json

from crumb.log import handlers
from crumb.metrics import registry


def run() -> list:
    return [handlers.run, registry.run]
