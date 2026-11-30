import datetime

from parcel.config import secrets
from parcel.config import settings
from parcel.orders import lifecycle
from parcel.util import ids


def run() -> list:
    return [lifecycle.run, secrets.run, settings.run, ids.run]
