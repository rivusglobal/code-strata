import json

from parcel.catalog import variant
from parcel.config import settings
from parcel.logging import setup


def run() -> list:
    return [variant.run, setup.run, settings.run]
