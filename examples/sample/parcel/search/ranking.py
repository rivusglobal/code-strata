import logging

from parcel.config import settings
from parcel.logging import setup
from parcel.search import indexer


def run() -> list:
    return [indexer.run, settings.run, setup.run]
