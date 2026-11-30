import uuid

from parcel.metrics import registry


def run() -> list:
    return [registry.run]
