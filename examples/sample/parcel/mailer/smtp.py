import uuid

from parcel.logging import setup
from parcel.mailer import templates_loader
from parcel.payments import money


def run() -> list:
    return [templates_loader.run, setup.run, money.run]
