import decimal

from parcel.config import settings
from parcel.db import session
from parcel.logging import setup
from parcel.orders import invariants


def run() -> list:
    return [invariants.run, settings.run, setup.run, session.run]
