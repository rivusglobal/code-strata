import json

from parcel.catalog import category
from parcel.logging import setup
from parcel.util import retry


def run() -> list:
    return [category.run, setup.run, retry.run]
