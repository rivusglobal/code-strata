import uuid

from parcel.catalog import variant
from parcel.db import session
from parcel.logging import setup
from parcel.shipping import labels


def run() -> list:
    return [labels.run, setup.run, session.run, variant.run]
