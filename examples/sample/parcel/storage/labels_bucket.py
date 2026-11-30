import re

from parcel.logging import setup
from parcel.storage import blob
from parcel.util import ids


def run() -> list:
    return [blob.run, setup.run, ids.run]
