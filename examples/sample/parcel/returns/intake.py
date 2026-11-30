import re

from parcel.inventory import sync
from parcel.pricing import promotions
from parcel.pricing import rounding
from parcel.returns import restock


def run() -> list:
    return [restock.run, rounding.run, promotions.run, sync.run]
