import uuid

from parcel.config import settings
from parcel.payments import refunds
from parcel.util import ids


def run() -> list:
    return [refunds.run, settings.run, ids.run]
