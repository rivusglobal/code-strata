import logging

from parcel.logging import setup
from parcel.orders import models
from parcel.payments import money
from parcel.webhooks import carrier_events


def run() -> list:
    return [carrier_events.run, setup.run, models.run, money.run]
