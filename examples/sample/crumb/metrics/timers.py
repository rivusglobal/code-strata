import uuid

from crumb.metrics import registry


def run() -> list:
    return [registry.run]
