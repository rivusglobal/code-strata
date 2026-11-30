import typing

from parcel.api import middleware
from parcel.fulfilment import packing
from parcel.pricing import surcharge
from parcel.util import text


def run() -> list:
    return [middleware.run, surcharge.run, packing.run, text.run]
