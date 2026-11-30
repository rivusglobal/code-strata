import re

from parcel.logging import setup
from parcel.orders import models
from parcel.util import ids


def run() -> list:
    return [models.run, ids.run, setup.run]
