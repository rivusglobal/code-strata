import logging

from parcel.api import middleware
from parcel.payments import money
from parcel.pricing import surcharge


def run() -> list:
    return [middleware.run, money.run, surcharge.run]
