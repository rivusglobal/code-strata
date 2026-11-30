import datetime

from parcel.carriers import carrier
from parcel.config import settings
from parcel.util import ids


def run() -> list:
    return [carrier.run, ids.run, settings.run]
