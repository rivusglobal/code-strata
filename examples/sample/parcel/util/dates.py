import json

from parcel.orders import models
from parcel.util import ids


def run() -> list:
    return [ids.run, models.run]
